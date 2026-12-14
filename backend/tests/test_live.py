"""Owned offline authority/ledger fixtures. No real keys, provider calls or QA claims."""
import asyncio
from dataclasses import replace
import json
from pathlib import Path
import time

import httpx2 as httpx
from fastapi.testclient import TestClient
import pytest

from backend.app import live, preflight as p
from backend.app.budget import Budget
from backend.app.contracts import GenerationIntent, PreparationRegistration
from backend.app.generation import HTTPXAdapter, Service
from backend.app.main import create_app, main
from backend.app.pdf_ipc import PdfResult, PhysicalPage
from backend.app.source_policy import assess_source
from backend.tests.test_generation import candidate, envelope, response, no_network, TEXT


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = p.canonical(value)
    path.write_bytes(raw)
    path.chmod(0o600)
    return {'path': str(path.relative_to(path.parents[1])), 'sha256': p.digest(raw)}


@pytest.fixture
def authority(tmp_path):
    root = tmp_path
    private = root / 'private'
    private.mkdir()
    fact_path = private / 'evidence.json'
    ref = write(fact_path, {'reviewed': 'owned synthetic fixture, never live evidence'})
    facts = {name: {'status': 'confirmed', 'reference': ref} for name in p.FACTS}
    facts_ref = write(private / 'facts.json', facts)
    permission = write(private / 'permission.json', {'scope': 'owner-browser-generations', 'require_upload_acknowledgement': True})
    env = root / '.env'
    env.write_text('OWNED-FIXTURE-NOT-A-REAL-CREDENTIAL')
    env.chmod(0o600)
    info = env.stat()
    ledger_dir = private / 'ledger'
    ledger_dir.mkdir()
    with_budget = Budget(ledger_dir, initial_known=24_182_400, initial_held=[], verified=True)
    with_budget.close()
    config = p.Configuration(revision='owned-config', account_revision='owned-account',
        parameter_revision='owned-parameters', policy_revision='owned-policy', enabled=True)
    now = int(time.time())
    value = {'version': 1, 'scope': 'owner-browser-generations', 'issued_at': now, 'expires_at': now + 86400,
        'request_ceiling': 350_000_000, 'test_ceiling': 1_500_000_000, 'project_ceiling': 5_000_000_000,
        'configuration': config.__dict__, 'facts_reference': facts_ref, 'browser_permission_reference': permission,
        'ledger': 'private/ledger/budget.json', 'accounting_floor': 24_182_400,
        'credential_metadata': {name: getattr(info, 'st_' + name) for name in ('dev', 'ino', 'size', 'mtime_ns', 'ctime_ns')}}
    write(private / 'authority.json', value)
    return root, value


def factory(authority, sent, *, cost='0.001', excerpt='Original source with café.'):
    root, _ = authority

    class OwnedAdapter:
        # Explicit test adapter bridges real authority to an in-memory-only wire.
        def available(self, config):
            return self._live_authorized and config.enabled and not config.synthetic

        async def dispatch(self, plan, config, receipt, *, clock=time.monotonic):
            async def handler(request):
                sent.append(request.content)
                return response(envelope(candidate(plan.function, plan.language, plan.detail, refs=[{'physicalPage': 1, 'excerpt': excerpt}]), cost=cost))
            synthetic = replace(config, synthetic=True)
            mock = HTTPXAdapter(httpx.MockTransport(handler))
            return await mock.dispatch(replace(plan, configuration_sha256=synthetic.fingerprint), synthetic, receipt, clock=clock)

    def loader(path):
        assert path == root / '.env'
        return Service(adapter=OwnedAdapter())
    return live.session_factory(root, 'private/authority.json', credential_loader=loader)


async def source(store, language='nb', detail='brief'):
    reg = await store.register_preparation(PreparationRegistration(
        sourceSha256='c' * 64, language=language, detail=detail, acknowledged=True))
    workspace = store._workspaces[reg.session_handle]
    prep = workspace.preparation
    prep.expiry.cancel()
    prep.scope = (await assess_source(PdfResult(reg.session_handle, reg.attempt_id,
        (PhysicalPage(1, TEXT, ()),)))).scope
    prep.state, prep.completed, prep.transport_released = 'source-ready', True, True
    store._heavy = None
    await store.read(reg.session_handle)
    return reg, workspace


@pytest.mark.parametrize('function,language,detail', [
    *(('summary', lang, detail) for lang in ('nb', 'en') for detail in ('brief', 'detailed')),
    *((kind, lang, 'brief') for kind in ('quiz', 'flashcards') for lang in ('nb', 'en'))])
def test_live_composition_full_validation_settlement_replay_and_restart(authority, function, language, detail):
    sent = []
    async def scenario():
        create = factory(authority, sent)
        store = create()
        try:
            await store.start()
            assert store.startup_capability()['startup'] == 'own-pdf'
            assert sent == []
            reg, workspace = await source(store, language, detail)
            assert sent == []
            intent = GenerationIntent(sourceAttemptId=reg.attempt_id, intentId=workspace.generation_intents[function])
            started = await store.start_generation(reg.session_handle, function, intent)
            await workspace.tasks[started.attempt_id]
            state = getattr(workspace, {'summary': 'attempt', 'quiz': 'quiz_attempt', 'flashcards': 'flashcard_attempt'}[function])
            assert state.status == 'accepted', (state, len(sent))
            assert len(sent) == 1
            assert 'Original source with café.' in json.loads(sent[0])['messages'][1]['content']
            assert store._generation_service.budget.snapshot == {'version': 1, 'known': 25_182_400, 'held': []}
            assert (await store.start_generation(reg.session_handle, function, intent)).attempt_id == started.attempt_id
            assert len(sent) == 1
        finally:
            await store.shutdown()
        reopened = create()
        try:
            assert reopened._generation_service.budget.snapshot['known'] == 25_182_400
            assert len(sent) == 1
        finally:
            await reopened.shutdown()
    asyncio.run(scenario())


@pytest.mark.parametrize('damage', ['missing', 'expired', 'changed-fact', 'changed-key-metadata', 'duplicate-ledger',
    'unknown-hold', 'rollback', 'test-cap', 'changed-model', 'symlink', 'public-config'])
def test_authority_blocks_without_loading_credential_or_calling_provider(authority, damage):
    root, value = authority
    path = root / 'private/authority.json'
    ledger = root / value['ledger']
    if damage == 'missing':
        path.unlink()
    elif damage == 'expired':
        value['expires_at'] = time.time() - 1
        write(path, value)
    elif damage == 'changed-fact':
        write(root / 'private/evidence.json', {'changed': True})
    elif damage == 'changed-key-metadata':
        (root / '.env').touch()
    elif damage == 'duplicate-ledger':
        write(root / 'private/other/budget.json', {'version': 1, 'known': 0, 'held': []})
    elif damage in ('unknown-hold', 'rollback', 'test-cap'):
        write(ledger, {'version': 1, 'known': 0 if damage == 'rollback' else 1_200_000_000 if damage == 'test-cap' else 24_182_400,
            'held': [335_052_800] if damage == 'unknown-hold' else []})
    elif damage == 'changed-model':
        value['configuration']['model'] = 'unreviewed'
        write(path, value)
    elif damage == 'symlink':
        path.rename(path.with_name('actual.json'))
        path.symlink_to('actual.json')
    else:
        path.chmod(0o644)
    def denied(_):
        pytest.fail('Credential loader must not run')
    with pytest.raises(live.LiveUnavailable):
        live.session_factory(root, 'private/authority.json', credential_loader=denied)()


def test_metadata_check_never_opens_key_and_second_owner_blocks(authority, monkeypatch):
    root, _ = authority
    original = live.os.open
    def guarded(path, *args, **kwargs):
        assert Path(path) != root / '.env'
        return original(path, *args, **kwargs)
    monkeypatch.setattr(live.os, 'open', guarded)
    live.check_authority(root, 'private/authority.json')
    create = factory(authority, [])
    store = create()
    try:
        with pytest.raises(live.LiveUnavailable):
            create()
    finally:
        asyncio.run(store.shutdown())
    other = create()
    asyncio.run(other.shutdown())


def test_loader_failure_releases_owner(authority):
    root, _ = authority
    def denied(_):
        raise live.ProviderConfigurationError('Provider configuration unavailable.')
    with pytest.raises(live.LiveUnavailable):
        live.session_factory(root, 'private/authority.json', credential_loader=denied)()
    assert not (root / 'private/ledger/budget.owner').exists()


def test_default_http_startup_independent_of_live(authority, monkeypatch):
    monkeypatch.setattr(live, 'check_authority', lambda *a: pytest.fail('Saved mode read live authority'))
    with TestClient(create_app(authority[0])) as client:
        assert client.get('/api/study/capability').json() == {'startup': 'saved'}
        assert client.get('/api/health').status_code == 200


def test_live_http_capability_and_shutdown_release(authority):
    sent = []
    with TestClient(create_app(authority[0], session_factory=factory(authority, sent))) as client:
        assert client.get('/api/study/capability').json() == {'startup': 'own-pdf'}
        assert client.get('/api/health').status_code == 200
        assert sent == []
    assert not (authority[0] / 'private/ledger/budget.owner').exists()


@pytest.mark.parametrize('args', [['--live', '--container-bind'], ['--check-live', '--container-bind'],
    ['--live', '--check-provider-config'], ['--live', '--check-live']])
def test_invalid_live_cli_combinations(args, monkeypatch):
    monkeypatch.setattr("sys.argv", ["study-buddy", *args])
    with pytest.raises(SystemExit):
        main()


def test_http_pdf_upload_then_three_explicit_generations(authority):
    from backend.tests.own_pdf_server import owned_pdf
    raw, sent = owned_pdf(), []
    app = create_app(authority[0], session_factory=factory(authority, sent, excerpt='Owned useful text.'))
    with TestClient(app) as client:
        reg = client.post('/api/study/preparations', json={'sourceSha256': p.digest(raw),
            'language': 'nb', 'detail': 'brief', 'acknowledged': True}).json()
        handle, attempt = reg['sessionHandle'], reg['attemptId']
        headers = {'X-Study-Session': handle}
        upload = client.put(f'/api/study/preparations/{attempt}/pdf', content=raw,
                            headers={**headers, 'Content-Type': 'application/pdf'})
        assert upload.status_code == 200
        # Join only owned local PDF work; no provider is used during upload.
        async def prepared():
            store = app.state.sessions
            await asyncio.gather(*store._workspaces[handle].tasks.values())
        client.portal.call(prepared)
        assert sent == []
        for function in ('summary', 'quiz', 'flashcards'):
            session = client.get('/api/study/session', headers=headers).json()['session']
            # Browser gets these same intent IDs from the public session contract.
            intent_id = session['generationIntents'][function]
            started = client.post('/api/study/' + function, json={'sourceAttemptId': attempt,
                'intentId': intent_id}, headers=headers).json()
            async def completed():
                await app.state.sessions._workspaces[handle].tasks[started['attemptId']]
            client.portal.call(completed)
            session = client.get('/api/study/session', headers=headers).json()['session']
            assert session[function] is not None
        assert len(sent) == 3
    state = json.loads((authority[0] / authority[1]['ledger']).read_bytes())
    assert state == {'version': 1, 'known': 27_182_400, 'held': []}


def test_unknown_settlement_persists_hold_and_blocks_restart(authority):
    async def scenario():
        sent = []
        create = factory(authority, sent, cost=None)
        store = create()
        try:
            reg, workspace = await source(store)
            intent = GenerationIntent(sourceAttemptId=reg.attempt_id, intentId=workspace.generation_intents['summary'])
            started = await store.start_generation(reg.session_handle, 'summary', intent)
            await workspace.tasks[started.attempt_id]
            assert len(sent) == 1
            assert store._generation_service.budget.snapshot['held'] == [350_000_000]
        finally:
            await store.shutdown()
        with pytest.raises(live.LiveUnavailable):
            create()
    asyncio.run(scenario())


def test_changed_authority_after_start_stops_before_transport(authority):
    async def scenario():
        sent = []
        store = factory(authority, sent)()
        try:
            reg, workspace = await source(store)
            write(authority[0] / 'private/evidence.json', {'changed': True})
            intent = GenerationIntent(sourceAttemptId=reg.attempt_id, intentId=workspace.generation_intents['summary'])
            started = await store.start_generation(reg.session_handle, 'summary', intent)
            await workspace.tasks[started.attempt_id]
            assert workspace.attempt.status == 'rejected'
            assert sent == []
            assert store._generation_service.budget.snapshot['held'] == []
        finally:
            await store.shutdown()
    asyncio.run(scenario())


def test_cancelled_shutdown_joins_before_releasing_accounting(authority, monkeypatch):
    from backend.app.sessions import SessionStore
    async def scenario():
        entered, release = asyncio.Event(), asyncio.Event()
        original = SessionStore.shutdown
        async def delayed(store):
            entered.set()
            await release.wait()  # represents unfinished owned settlement/cleanup
            await original(store)
        monkeypatch.setattr(SessionStore, 'shutdown', delayed)
        store = factory(authority, [])()
        closing = asyncio.create_task(store.shutdown())
        await entered.wait()
        closing.cancel()
        await asyncio.sleep(0)
        closing.cancel()
        await asyncio.sleep(0)
        assert (authority[0] / 'private/ledger/budget.owner').is_dir()
        assert not closing.done()
        release.set()
        await closing
        assert not (authority[0] / 'private/ledger/budget.owner').exists()
    asyncio.run(scenario())


def test_authority_revoked_during_reservation_never_sends(authority, monkeypatch):
    async def scenario():
        sent = []
        store = factory(authority, sent)()
        budget = store._generation_service.budget
        reserve = budget.reserve
        def revoked(bound):
            token = reserve(bound)
            write(authority[0] / 'private/evidence.json', {'revoked': True})
            return token
        monkeypatch.setattr(budget, 'reserve', revoked)
        try:
            reg, workspace = await source(store)
            started = await store.start_generation(reg.session_handle, 'summary', GenerationIntent(
                sourceAttemptId=reg.attempt_id, intentId=workspace.generation_intents['summary']))
            await workspace.tasks[started.attempt_id]
            assert workspace.attempt.code == 'setup-required'
            assert sent == []
            assert budget.snapshot == {'version': 1, 'known': 24_182_400, 'held': []}
        finally:
            await store.shutdown()
    asyncio.run(scenario())


def test_incomplete_inventory_is_not_accepted(authority, monkeypatch):
    def incomplete(*args, **kwargs):
        kwargs['onerror'](PermissionError('owned inaccessible directory'))
        yield
    monkeypatch.setattr(live.os, 'walk', incomplete)
    with pytest.raises(live.LiveUnavailable):
        live.check_authority(authority[0], 'private/authority.json')


def test_unreviewed_platform_is_blocked(authority, monkeypatch):
    monkeypatch.setattr(live.sys, 'platform', 'linux')
    with pytest.raises(live.LiveUnavailable):
        live.check_authority(authority[0], 'private/authority.json')


def test_real_credential_loader_and_adapter_offline_on_owned_fake_file(authority):
    root, value = authority
    env = root / '.env'
    env.write_text('OPENROUTER_API_KEY=owned-test-placeholder-not-a-real-key\n')
    info = env.stat()
    value['credential_metadata'] = {name: getattr(info, 'st_' + name) for name in ('dev', 'ino', 'size', 'mtime_ns', 'ctime_ns')}
    write(root / 'private/authority.json', value)
    store = live.session_factory(root, 'private/authority.json')()
    try:
        adapter = store._generation_service.adapter.adapter
        assert type(adapter) is HTTPXAdapter
        assert adapter.available(store._generation_service.configuration)
        assert adapter._transport is None
    finally:
        asyncio.run(store.shutdown())


def test_cli_reports_failed_startup_and_selects_factory(authority, monkeypatch):
    import backend.app.main as cli
    root = authority[0]
    (root / 'index.html').write_text('<!doctype html><title>Owned fixture</title>')
    monkeypatch.setattr(cli, 'BUILD', root)
    chosen = []
    live_factory = factory(authority, [])
    monkeypatch.setattr(live, 'session_factory', lambda: live_factory)
    original_create = cli.create_app
    def app(*args, **kwargs):
        chosen.append(kwargs['session_factory'])
        return original_create(*args, **kwargs)
    monkeypatch.setattr(cli, 'create_app', app)
    class OwnedSocket:
        def setsockopt(self, *args): pass
        def bind(self, address): assert address == ('127.0.0.1', 8000)
        def close(self): pass
    class FailedServer:
        started = False
        def __init__(self, config): pass
        def run(self, **kwargs): pass
    monkeypatch.setattr(cli.socket, 'socket', OwnedSocket)
    monkeypatch.setattr(cli.uvicorn, 'Server', FailedServer)
    monkeypatch.setattr('sys.argv', ['study-buddy', '--live'])
    assert cli.main() == 1
    assert chosen == [live_factory]
