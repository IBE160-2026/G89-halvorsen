"""Owned temporary evidence and fake transport only; outbound access denied."""
import asyncio
from dataclasses import asdict, replace
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

import httpx2 as httpx
import pytest

from backend.app import preflight as p
from backend.app.generation import Receipt, GenerationFailure
from backend.app.summary_validation import accept_summary, source_document_id
from backend.app.quiz_validation import accept_quiz
from backend.tests.test_generation import setup, candidate, envelope, response, no_network
from backend.tests.test_preflight import configuration, source

PATH = Path(__file__).resolve().parents[2] / 'evaluation/epic-4/run_t1_practice_pilot.py'
spec = importlib.util.spec_from_file_location('t1_practice', PATH)
pilot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pilot)


def write(directory, name, value):
    digest = pilot.h.record(directory, name, value)
    return {'path': name, 'sha256': digest}


def bind_plan(request, config, packet):
    disabled = replace(config, enabled=False)
    packet.update({'request_reference': {'path': 'request.json', 'sha256': p.digest(request.body)},
        'schema_sha256': request.schema_sha256,
        'configuration_sha256': disabled.fingerprint,
        'estimated_count': asdict(p.estimated_count(replace(request, configuration_sha256=disabled.fingerprint), disabled, pilot.APPROVAL_SHA256))})
    return packet


def facts():
    return tuple((name, 'confirmed', p.PILOT_ESTIMATE_METHOD if name == 'count-method' else 'fixture') for name in sorted(p.FACTS))


def packet_for(scope, config, number=6):
    request = p.build(scope, pilot.FUNCTIONS[number], 'nb', 'brief', config, admitted_at=1, deadline=121)
    return bind_plan(request, config, {'next_call_number': number, 'function': pilot.FUNCTIONS[number]}), request


def seeded(workspace):
    workspace.summary = accept_summary(candidate(), workspace.preparation.scope,
                                       file_name='Uploaded PDF', language='nb', detail='brief')


def test_actual_default_cli_and_live_missing_packet():
    for args, code, status in (([], 0, 'offline'), (['--live-approved'], 1, 'blocked-or-stopped')):
        result = subprocess.run([sys.executable, str(PATH), *args], capture_output=True, text=True)
        assert result.returncode == code
        assert json.loads(result.stdout)['status'] == status
        assert not result.stderr


def test_default_no_private_key_or_accounting_access(monkeypatch, capsys):
    def denied(*args, **kwargs):
        raise AssertionError('forbidden side effect')
    for name in ('load_authority', 'service_from_env_file', 'Budget'):
        monkeypatch.setattr(pilot, name, denied)
    assert pilot.main([]) == 0
    assert json.loads(capsys.readouterr().out)['generation_calls'] == 0


@pytest.mark.parametrize('number,function', [(6, 'quiz'), (7, 'flashcards')])
def test_one_function_claim_before_send_and_manual_handoff(tmp_path, number, function):
    sent = []
    def handler(request):
        assert (tmp_path / f'api-call-{number:02}.claim').exists()
        assert json.loads(request.content)['response_format']['json_schema']['name'] == function
        sent.append(function)
        value = candidate(function)
        items = 'questions' if function == 'quiz' else 'cards'
        value[items].append({**value[items][0], 'references': [{'physicalPage': 1, 'excerpt': 'missing source'}]})
        return response(envelope(value))
    async def scenario():
        store, ticket, workspace, budget = await setup(tmp_path, handler)
        seeded(workspace)
        packet, request = packet_for(workspace.preparation.scope, store._generation_service.configuration, number)
        service = store._generation_service
        service.evidence = lambda plan: pilot.estimate(plan, service.configuration, facts(), budget.snapshot)
        service.adapter = pilot.ClaimedAdapter(service.adapter, tmp_path, packet, 'packet', 'permission', 'owned')
        try:
            result = await pilot.run_one(store, ticket, workspace, tmp_path, 'owned', function)
            assert result['generation_calls'] == 1 and result['automatic_next_call'] is False
            assert result['status'] == ('awaiting-human-quiz-review' if number == 6 else 'awaiting-human-card-review')
            assert result['protocol_freeze'] is False and result['pilot_complete'] is False
            assert workspace.summary is not None and workspace.attempt is None
            prefix = 'question-' if number == 6 else 'card-'
            subset = json.loads((tmp_path / f'owned-{function}-subset.json').read_text())
            assert subset['retained_ids'] == [prefix + '1']
            assert subset['omitted_ids'] == [prefix + '2']
            assert subset['refilled'] is False
            assert budget.snapshot == {'version': 1, 'known': 1_000_000, 'held': []}
            assert json.loads((tmp_path / f'owned-{function}-transport.json').read_text())['actual_nanodollars'] == 1_000_000
        finally:
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())
    assert sent == [function]
    assert not (tmp_path / ('api-call-07.claim' if number == 6 else 'api-call-06.claim')).exists()


@pytest.mark.parametrize('failure', ['invalid-source', 'missing-cost', 'timeout', 'cancelled'])
def test_failure_unknown_cost_cancellation_no_retry(tmp_path, failure):
    sent = []
    def handler(request):
        sent.append(True)
        if failure == 'timeout':
            raise httpx.ReadTimeout('owned')
        if failure == 'cancelled':
            raise asyncio.CancelledError()
        value = candidate('quiz')
        if failure == 'invalid-source':
            value['questions'][0]['references'][0]['excerpt'] = 'missing'
        return response(envelope(value, None if failure == 'missing-cost' else '0.001'))
    async def scenario():
        store, ticket, workspace, budget = await setup(tmp_path, handler)
        seeded(workspace)
        service = store._generation_service
        packet, _ = packet_for(workspace.preparation.scope, service.configuration)
        service.evidence = lambda plan: pilot.estimate(plan, service.configuration, facts(), budget.snapshot)
        service.adapter = pilot.ClaimedAdapter(service.adapter, tmp_path, packet, 'packet', 'permission', 'failed')
        try:
            with pytest.raises(pilot.PilotBlocked):
                await pilot.run_one(store, ticket, workspace, tmp_path, 'failed', 'quiz')
            assert (tmp_path / 'api-call-06.claim').exists()
            assert not (tmp_path / 'api-call-07.claim').exists()
            assert bool(budget.snapshot['held']) is (failure != 'invalid-source')
            # A new wrapper/process cannot replay an existing durable claim.
            wrapper = pilot.ClaimedAdapter(service.adapter.adapter, tmp_path, packet, 'packet', 'permission', 'restart')
            request = p.build(workspace.preparation.scope, 'quiz', 'nb', 'brief', service.configuration, admitted_at=1, deadline=121)
            with pytest.raises(GenerationFailure):
                await wrapper.dispatch(request, service.configuration, Receipt(), clock=lambda: 1)
        finally:
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())
    assert sent == [True]


@pytest.mark.parametrize('change', ['function', 'body', 'schema', 'count', 'configuration'])
def test_exact_plan_changes_stop_before_claim(tmp_path, change):
    config = configuration()
    packet, request = packet_for(source(), config)
    if change == 'function':
        request = replace(request, function='flashcards')
    elif change == 'body':
        request = replace(request, body=request.body + b' ')
    elif change == 'schema':
        request = replace(request, schema_sha256='changed')
    elif change == 'configuration':
        config = replace(config, policy_revision='changed')
    else:
        packet['estimated_count']['input_tokens'] += 1
    with pytest.raises(pilot.PilotBlocked, match='prepared-request'):
        pilot.check_plan(request, config, packet)
    assert not list(tmp_path.iterdir())


@pytest.mark.parametrize('number', [6, 7])
def test_missing_or_wrong_permission_never_loader_or_budget(tmp_path, monkeypatch, number):
    def denied(*args, **kwargs):
        raise AssertionError('loader/reservation forbidden')
    monkeypatch.setattr(pilot, 'service_from_env_file', denied)
    monkeypatch.setattr(pilot, 'Budget', denied)
    packet = {'next_call_number': number, 'function': pilot.FUNCTIONS[number]}
    config = configuration()
    with pytest.raises(pilot.PilotBlocked, match='execution-approval-required'):
        asyncio.run(pilot.execute(None, tmp_path, None, packet, 'packet', config, facts(), None))
    write(tmp_path, 'permission.json', {'execution_authorized': True, 'prepared_binding_sha256': 'other'})
    with pytest.raises(pilot.PilotBlocked, match='execution-approval-required'):
        pilot.require_approval(tmp_path / 'permission.json', 'packet', packet, config)
    assert not (tmp_path / 'pilot.owner').exists()


def human_binding(directory, name, function, artifact_hash):
    original = {'reviewer': 'owned', 'owner_statement': 'Owned acceptance',
        'artifact_sha256': artifact_hash, 'source_sha256': pilot.h.MATERIAL_SHA256,
        'function': function, 'observations': 'Broader coverage and coarse references'}
    original_ref = write(directory, name + '-original.json', original)
    return write(directory, name + '.json', {'function': function, 'artifact_sha256': artifact_hash,
        'source_sha256': pilot.h.MATERIAL_SHA256, 'accepted_for_continuation': True,
        'factual_correctness_accepted': True, 'language_accepted': True, 'brief_suitability_accepted': True,
        'formal_core_point_coverage': 'not-established', 'owner': original['reviewer'],
        'statement': original['owner_statement'], 'observations': original['observations'],
        'original_review_reference': original_ref})


def fixture_facts(directory):
    policy = write(directory, 'owner-policy-confirmation.json', {'owned': 'policy'})
    fact = write(directory, 'fact.json', {'owned': 'fact'})
    return write(directory, 'facts.json', {name: {'status': 'confirmed', 'reference': fact} for name in p.FACTS}), policy['sha256']


def seed_fixture(tmp_path, monkeypatch, scope):
    """Synthetic 05 lineage; original04 audit remains covered by test_t1_pilot."""
    monkeypatch.setattr(pilot.h, 'check_retry_audit', lambda packet, private: None)
    prior = {f'api-call-{i:02}.claim': write(tmp_path, f'api-call-{i:02}.claim', {'owned': i})['sha256'] for i in range(1, 5)}
    summary_config = configuration()
    previous = {'configuration': asdict(replace(summary_config, enabled=False)), 'request_reference': {'sha256': 'summary-body'},
        'schema_sha256': 'summary-schema', 'material_sha256': pilot.h.MATERIAL_SHA256, 'prior_claims': prior,
        'retained_source_reference': write(tmp_path, 'source.json', pilot.h.source_snapshot(scope))}
    previous_ref = write(tmp_path, 'previous05.json', previous)
    claim = {'call_number': 5, 'function': 'summary', 'run_id': 'summary05', 'approval_sha256': previous_ref['sha256'],
        'body_sha256': 'summary-body', 'schema_sha256': 'summary-schema', 'configuration_sha256': summary_config.fingerprint}
    prior = {**prior, 'api-call-05.claim': write(tmp_path, 'api-call-05.claim', claim)['sha256']}
    approved = accept_summary(candidate(), scope, file_name='Uploaded PDF', language='nb', detail='brief').model_dump(mode='json')
    approved['documentId'] = 'own-pdf-previous-session'
    accounting = {'version': 1, 'known': pilot.INITIAL_KNOWN, 'held': []}
    result_ref = write(tmp_path, 'summary05-summary-result.json', {'run_id': 'summary05', 'function': 'summary',
        'state': {'status': 'accepted'}, 'accepted': approved, 'accounting': accounting})
    transport_ref = write(tmp_path, 'summary05-summary-transport.json', {'sent': True, 'actual_nanodollars': 4_862_300,
        'candidate_typed': pilot.h.evidence_value(candidate())})
    settled_ref = write(tmp_path, 'settled05.json', {'status': 'provider-settled', 'call_number': 5,
        'claim_sha256': prior['api-call-05.claim'], 'accounting': accounting,
        'transport_reference': transport_ref, 'result_reference': result_ref})
    review_ref = human_binding(tmp_path, 'owner05', 'summary', result_ref['sha256'])
    fact_ref, policy_hash = fixture_facts(tmp_path)
    return {'next_call_number': 6, 'function': 'quiz', 'prior_claims': prior, 'summary05_packet_reference': previous_ref,
        'summary05_settlement_reference': settled_ref, 'summary05_owner_review_reference': review_ref,
        'retained_source_reference': previous['retained_source_reference'],
        'facts_reference': fact_ref, 'configuration': {'policy_revision': policy_hash}}


def test_reconstructed_summary_new_session_identity_and_unchanged_content(tmp_path, monkeypatch):
    async def scenario():
        store, ticket, workspace, budget = await setup(tmp_path, lambda _: None)
        try:
            scope = workspace.preparation.scope
            packet = seed_fixture(tmp_path, monkeypatch, scope)
            accepted = pilot.bind_seed(scope, packet, tmp_path)
            assert accepted.document_id == source_document_id(scope)
            assert accepted.document_id != 'own-pdf-previous-session'
            assert accepted.blocks[1].content[0].text == 'A learning explanation.'
            altered = replace(scope, spans=())
            with pytest.raises(pilot.PilotBlocked, match='retained-source'):
                pilot.bind_seed(altered, packet, tmp_path)
            packet.pop('summary05_owner_review_reference')
            with pytest.raises(pilot.PilotBlocked):
                pilot.bind_seed(scope, packet, tmp_path)
        finally:
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())


def test_typed_candidate_roundtrip():
    value = {'cost': __import__('decimal').Decimal('0.004'), 'nested': [None, True, 1, 'ø']}
    assert pilot.decoded(pilot.h.evidence_value(value)) == value
    with pytest.raises(pilot.PilotBlocked):
        pilot.decoded(['object', [['x', ['int', 1]], ['x', ['int', 2]]]])


@pytest.mark.parametrize('number', [6, 7])
def test_existing_claims_or_shifted_attempt_fail_closed(tmp_path, number):
    packet = {'next_call_number': number, 'prior_claims': {}}
    with pytest.raises(pilot.PilotBlocked, match='existing-claim'):
        pilot.check_state(packet, root=tmp_path, private=tmp_path)


def test_own_module_is_review_bound():
    hashes = pilot.implementation_hashes()
    assert hashes['evaluation/epic-4/run_t1_practice_pilot.py'] == p.digest(PATH.read_bytes())
    assert 'uv.lock' in hashes and 'backend/app/summary_validation.py' in hashes


@pytest.mark.parametrize('function,unit', [('summary', 'prose block or list item'), ('quiz', 'question'), ('flashcards', 'card')])
def test_literal_reference_policy_shared_without_schema_change(function, unit):
    request = p.build(source(), function, 'nb', 'brief', configuration(), admitted_at=1, deadline=121)
    instructions = json.loads(request.body)['messages'][0]['content']
    assert 'copy one contiguous substring verbatim' in instructions
    assert 'use separate references with independently copied excerpts' in instructions
    assert f'Use at most eight references per {unit};' in instructions
    assert request.schema_sha256 == p.digest(p.canonical(p._provider_schema(function)))


@pytest.mark.parametrize('number', [6, 7])
@pytest.mark.parametrize('change', [None, 'ledger', 'claims', 'code', 'owner-review', 'settlement'])
def test_current_financial_claim_code_and_review_bindings(tmp_path, monkeypatch, number, change):
    async def scenario():
        store, ticket, workspace, budget = await setup(tmp_path, lambda _: None)
        try:
            packet = seed_fixture(tmp_path, monkeypatch, workspace.preparation.scope)
            known = pilot.INITIAL_KNOWN
            if number == 7:
                config = replace(configuration(), policy_revision=packet['configuration']['policy_revision'])
                packet.update({'total_api_calls': 7, 'material_sha256': pilot.h.MATERIAL_SHA256,
                    'configuration': asdict(replace(config, enabled=False)),
                    'request_reference': {'sha256': 'quiz-body'}, 'schema_sha256': 'quiz-schema'})
                quiz_ref = write(tmp_path, 'packet06.json', packet)
                claim_ref = write(tmp_path, 'api-call-06.claim', {'call_number': 6, 'function': 'quiz',
                    'run_id': 'quiz06', 'approval_sha256': quiz_ref['sha256'], 'body_sha256': 'quiz-body',
                    'schema_sha256': 'quiz-schema', 'configuration_sha256': config.fingerprint})
                known += 1_000_000
                accounting = {'version': 1, 'known': known, 'held': []}
                result_ref = write(tmp_path, 'quiz06-quiz-result.json', {'run_id': 'quiz06', 'function': 'quiz',
                    'state': {'status': 'accepted'}, 'accepted': accept_quiz(candidate('quiz'), workspace.preparation.scope, file_name='Uploaded PDF', language='nb').model_dump(mode='json'), 'accounting': accounting})
                transport_ref = write(tmp_path, 'quiz06-quiz-transport.json', {'sent': True,
                    'actual_nanodollars': 1_000_000, 'candidate_typed': pilot.h.evidence_value(candidate('quiz'))})
                settlement_ref = write(tmp_path, 'settled06.json', {'status': 'provider-settled', 'call_number': 6,
                    'claim_sha256': claim_ref['sha256'], 'accounting': accounting,
                    'transport_reference': transport_ref, 'result_reference': result_ref})
                review_ref = human_binding(tmp_path, 'owner06', 'quiz', result_ref['sha256'])
                packet = {**packet, 'next_call_number': 7, 'function': 'flashcards',
                    'prior_claims': {**packet['prior_claims'], 'api-call-06.claim': claim_ref['sha256']},
                    'quiz06_packet_reference': quiz_ref, 'quiz06_settlement_reference': settlement_ref,
                    'quiz06_owner_review_reference': review_ref}
            # Numeric fixture is read-only for check_state; no Budget mutation API is called.
            ledger = tmp_path / 'numeric/budget.json'
            ledger.write_bytes(p.canonical({'version': 1, 'known': known, 'held': []}))
            packet.update({'ledger_inventory': pilot.h.inventory(tmp_path), 'implementation_hashes': {'owned': 'code'}})
            monkeypatch.setattr(pilot, 'implementation_hashes', lambda root: {'owned': 'code'})
            monkeypatch.setattr(pilot.h, 'verify_runtime', lambda root: None)
            monkeypatch.setattr(pilot.h, 'credential_continuity', lambda *args: None)
            packet['implementation_review'] = write(tmp_path, 'implementation-review.json', {'status': 'pass',
                'scope': 'single-practice-continuation', 'prepared_fields_sha256': pilot.review_binding(packet), 'reviewer': 'owned'})
            if change == 'ledger':
                ledger.write_bytes(p.canonical({'version': 1, 'known': known, 'held': [350_000_000]}))
            elif change == 'claims':
                write(tmp_path, f'api-call-{number:02}.claim', {'crash': True})
            elif change == 'code':
                monkeypatch.setattr(pilot, 'implementation_hashes', lambda root: {'owned': 'changed'})
            elif change == 'owner-review':
                packet.pop('quiz06_owner_review_reference' if number == 7 else 'summary05_owner_review_reference')
            elif change == 'settlement':
                target = tmp_path / ('settled06.json' if number == 7 else 'settled05.json')
                target.write_text('{}')
            if change:
                with pytest.raises(pilot.PilotBlocked):
                    pilot.check_state(packet, root=tmp_path, private=tmp_path)
            else:
                assert pilot.check_state(packet, root=tmp_path, private=tmp_path) == {'version': 1, 'known': known, 'held': []}
        finally:
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())


def test_disabled_preparation_normal_source_and_dry_cli_no_accounting(tmp_path, monkeypatch, capsys):
    from backend.app.pdf_ipc import PdfResult, PhysicalPage
    from backend.app.source_policy import assess_source
    from backend.app.sessions import SessionStore
    material = tmp_path / 'owned-material'
    material.write_bytes(b'owned synthetic source transport')
    material.chmod(0o600)
    monkeypatch.setattr(pilot.h, 'MATERIAL_SHA256', p.digest(material.read_bytes()))
    config = configuration()
    packet_holder = {}
    original_upload = SessionStore.upload_preparation
    async def synthetic_upload(self, handle, attempt, headers, receive):
        # Owned fake extraction at the worker boundary, retaining normal registration.
        assert (await receive())['body'] == b'owned synthetic source transport'
        assert self._generation_service.configuration.enabled is False
        assert self._generation_service.budget is None
        workspace = self._workspaces[handle]
        prep = workspace.preparation
        prep.expiry.cancel()
        result = PdfResult(handle, attempt, tuple(PhysicalPage(i, 'Original source with café. More original text.', ()) for i in range(1, 7)))
        prep.scope = (await assess_source(result)).scope
        prep.state, prep.completed, prep.transport_released = 'source-ready', True, True
        self._heavy = None
        packet = seed_fixture(tmp_path, monkeypatch, prep.scope)
        bound, request = packet_for(prep.scope, config)
        ledger = tmp_path / 'owned-ledger.json'
        ledger.write_bytes(p.canonical({'version': 1, 'known': pilot.INITIAL_KNOWN, 'held': []}))
        ledger.chmod(0o600)
        packet_holder.update({**packet, **bound, 'ledger_inventory': {'owned-ledger.json': p.digest(ledger.read_bytes())},
                              'conservative_bound_nanodollars': 335_052_800})
    monkeypatch.setattr(SessionStore, 'upload_preparation', synthetic_upload)
    monkeypatch.setattr(pilot, 'ROOT', tmp_path)
    def forbidden(*args, **kwargs):
        raise AssertionError('key/ledger use forbidden in preparation')
    monkeypatch.setattr(pilot, 'Budget', forbidden)
    monkeypatch.setattr(pilot, 'service_from_env_file', forbidden)
    # Populate the packet after synthetic extraction, as though prepared beforehand.
    class Packet(dict):
        def __getitem__(self, key):
            return packet_holder[key]
        def get(self, key, default=None):
            return packet_holder.get(key, default)
    monkeypatch.setattr(pilot, 'PRIVATE', tmp_path)
    monkeypatch.setattr(pilot, 'load_authority', lambda *args, **kwargs: (Packet(), 'owned', config, facts()))
    assert pilot.main(['--packet', str(tmp_path / 'packet'), '--material', str(material)]) == 0
    assert json.loads(capsys.readouterr().out)['generation_calls'] == 0
    assert not (tmp_path / 'api-call-06.claim').exists()
    assert json.loads((tmp_path / 'owned-ledger.json').read_bytes()) == {'version': 1, 'known': pilot.INITIAL_KNOWN, 'held': []}


def full_owned_chain(tmp_path, monkeypatch, *, number=6):
    """Complete real authority/provenance, fake source worker and fake backend only."""
    import shutil
    from backend.app.pdf_ipc import PdfResult, PhysicalPage
    from backend.app.source_policy import assess_source
    real_root = PATH.parents[2]
    root = tmp_path / 'project'
    root.mkdir(mode=0o700)
    private = root / 'private'
    private.mkdir(mode=0o700)
    for relative in ('backend/app', 'evaluation/epic-4'):
        (root / relative).mkdir(parents=True, exist_ok=True)
    for path in (real_root / 'backend/app').glob('*.py'):
        shutil.copyfile(path, root / 'backend/app' / path.name)
    for name in ('run_t1_pilot.py', 'run_t1_practice_pilot.py', 'protocol.md'):
        shutil.copyfile(real_root / 'evaluation/epic-4' / name, root / 'evaluation/epic-4' / name)
    for name in ('pyproject.toml', 'uv.lock'):
        shutil.copyfile(real_root / name, root / name)
    approval_path = root / pilot.APPROVAL.relative_to(pilot.ROOT)
    approval_path.parent.mkdir(parents=True)
    shutil.copyfile(pilot.APPROVAL, approval_path)
    monkeypatch.setattr(pilot, 'ROOT', root)
    monkeypatch.setattr(pilot, 'PRIVATE', private)
    monkeypatch.setattr(pilot, 'APPROVAL', approval_path)
    # Empty owned metadata fixture; no credentials exist or are read.
    env = root / '.env'
    env.write_bytes(b'')
    env.chmod(0o600)
    material = private / 'T1-live-pilot.pdf'
    material.write_bytes(b'owned source transport; worker replaced at extraction boundary')
    material.chmod(0o600)
    monkeypatch.setattr(pilot.h, 'MATERIAL_SHA256', p.digest(material.read_bytes()))
    result = PdfResult('a' * 43, 'b' * 43, tuple(PhysicalPage(i, 'Original source with café. More original text.', ()) for i in range(1, 7)))
    scope = asyncio.run(assess_source(result)).scope
    source_ref = write(private, 'retained.json', pilot.h.source_snapshot(scope))
    fact_ref, policy_hash = fixture_facts(private)
    claims = {f'api-call-{i:02}.claim': write(private, f'api-call-{i:02}.claim', {'owned': i})['sha256'] for i in range(1, 4)}
    ledger_dir = private / 'numeric'
    ledger_dir.mkdir(mode=0o700)
    ledger_name = 'private/numeric/budget.json'
    zero = {'version': 1, 'known': 0, 'held': []}
    after04 = {'version': 1, 'known': 4_546_700, 'held': []}
    before_ref = write(private, 'before03.json', {'version': 1, 'known': 0, 'held': [350_000_000]})
    intent = {'status': 'operator-reconciliation-intent', 'basis': 'Owned basis', 'source': 'Owned source',
        'activity_period': 'Owned period', 'scope': 'Owned project', 'reconciled_call_number': 3,
        'total_spend_usd': '0.00', 'balance_usd': '5.00', 'requests': 0, 'token_volume': 0,
        'before_sha256': before_ref['sha256'], 'before_state': {'version': 1, 'known': 0, 'held': [350_000_000]},
        'claims': dict(claims), 'requested_after': zero, 'not_assumed_from_http_status': True,
        'provider_usage_cost_in_failed_response': None, 'future_calls_authorized': False}
    intent_ref = write(private, 'intent03.json', intent)
    audit_ref = write(private, 'audit03.json', {'status': 'manually-reconciled', 'intent_sha256': intent_ref['sha256'],
        'before_sha256': before_ref['sha256'], 'after_sha256': p.digest(p.canonical(zero)), 'after_state': zero,
        'claims_unchanged': True, 'new_calls': 0, 'future_calls_authorized': False})
    historical_config = replace(configuration(), enabled=False, synthetic=False)
    historical = {'configuration': asdict(historical_config), 'request_reference': {'sha256': 'summary-body'},
        'schema_sha256': 'summary-schema', 'prior_claims': dict(claims), 'ledger_inventory': {ledger_name: p.digest(p.canonical(zero))},
        'reconciliation_reference': audit_ref, 'reconciliation_intent_reference': intent_ref, 'reconciliation_before_reference': before_ref}
    old04 = write(private, 'packet04.json', historical)
    claims['api-call-04.claim'] = write(private, 'api-call-04.claim', {'call_number': 4, 'function': 'summary',
        'run_id': 'owned04', 'approval_sha256': old04['sha256'], 'body_sha256': 'summary-body', 'schema_sha256': 'summary-schema',
        'configuration_sha256': replace(historical_config, enabled=True).fingerprint})['sha256']
    transport04 = write(private, 'owned04-summary-transport.json', {'sent': True, 'actual_nanodollars': 4_546_700})
    result04 = write(private, 'owned04-summary-result.json', {'run_id': 'owned04', 'function': 'summary', 'accounting': after04})
    settled04 = write(private, 'settled04.json', {'status': 'provider-settled', 'call_number': 4,
        'claim_sha256': claims['api-call-04.claim'], 'transport_reference': transport04, 'result_reference': result04,
        'accounting': after04, 'ledger_inventory': {ledger_name: p.digest(p.canonical(after04))}})
    limit = write(private, 'limit05.json', {'owner': 'owned', 'total_api_calls': 6, 'next_call_number': 5,
        'max_new_calls': 1, 'execution_authorized': False, 'material_sha256': pilot.h.MATERIAL_SHA256,
        'pilot_ceiling_nanodollars': pilot.CEILING})
    previous05 = {**historical, 'prior_claims': dict(claims), 'previous_retry_reference': old04,
        'settlement_reference': settled04, 'call_limit_reference': limit,
        'ledger_inventory': {ledger_name: p.digest(p.canonical(after04))}, 'retained_source_reference': source_ref,
        'material_sha256': pilot.h.MATERIAL_SHA256}
    old05 = write(private, 'packet05.json', previous05)
    claims['api-call-05.claim'] = write(private, 'api-call-05.claim', {'call_number': 5, 'function': 'summary',
        'run_id': 'owned05', 'approval_sha256': old05['sha256'], 'body_sha256': 'summary-body', 'schema_sha256': 'summary-schema',
        'configuration_sha256': replace(historical_config, enabled=True).fingerprint})['sha256']
    current = {'version': 1, 'known': pilot.INITIAL_KNOWN, 'held': []}
    summary = accept_summary(candidate(), scope, file_name='Uploaded PDF', language='nb', detail='brief').model_dump(mode='json')
    result05 = write(private, 'owned05-summary-result.json', {'run_id': 'owned05', 'function': 'summary',
        'state': {'status': 'accepted'}, 'accepted': summary, 'accounting': current})
    transport05 = write(private, 'owned05-summary-transport.json', {'sent': True, 'actual_nanodollars': 4_862_300,
        'candidate_typed': pilot.h.evidence_value(candidate())})
    settled05 = write(private, 'settled05.json', {'status': 'provider-settled', 'call_number': 5,
        'claim_sha256': claims['api-call-05.claim'], 'transport_reference': transport05,
        'result_reference': result05, 'accounting': current})
    review05 = human_binding(private, 'review05', 'summary', result05['sha256'])
    ledger = ledger_dir / 'budget.json'
    ledger.write_bytes(p.canonical(current))
    ledger.chmod(0o600)
    base = {'status': 'prepared-not-execution-authorised', 'execution_authorized': False,
        'next_call_number': 6, 'function': 'quiz', 'max_new_calls': 1, 'total_api_calls': 7,
        'calls_used_before': 5, 'calls_remaining_before': 2, 'language': 'nb', 'detail': 'brief',
        'material_sha256': pilot.h.MATERIAL_SHA256, 'approval_sha256': pilot.APPROVAL_SHA256,
        'pilot_ceiling_nanodollars': pilot.CEILING, 'reservation_nanodollars': 350_000_000, 'no_automatic_retries': True,
        'prior_claims': dict(claims), 'summary05_packet_reference': old05, 'summary05_settlement_reference': settled05,
        'summary05_owner_review_reference': review05, 'retained_source_reference': source_ref, 'facts_reference': fact_ref,
        'credential_continuity': pilot.h.credential_metadata(env)}
    def finish(packet, suffix, settlement_ref):
        function = packet['function']
        schema = p.digest(p.canonical(p._provider_schema(function)))
        config = p.Configuration(revision=pilot.APPROVAL_SHA256, account_revision=settlement_ref['sha256'],
            policy_revision=policy_hash, parameter_revision=schema, enabled=False)
        request = p.build(scope, function, 'nb', 'brief', config, admitted_at=1, deadline=121)
        packet.update({'configuration': asdict(config), 'configuration_sha256': config.fingerprint,
            'schema_sha256': schema, 'request_reference': {'path': suffix + '-request.json',
                'sha256': pilot.h.record_raw(private, suffix + '-request.json', request.body)},
            'estimated_count': asdict(p.estimated_count(request, config, pilot.APPROVAL_SHA256)),
            'conservative_bound_nanodollars': 335_052_800, 'ledger_inventory': pilot.h.inventory(root),
            'implementation_hashes': pilot.implementation_hashes(root)})
        packet['implementation_review'] = write(private, suffix + '-implementation.json', {'status': 'pass',
            'scope': 'single-practice-continuation', 'reviewer': 'owned', 'prepared_fields_sha256': pilot.review_binding(packet)})
        ref = write(private, suffix + '.json', packet)
        approval = write(private, suffix + '-permission.json', {'execution_authorized': True,
            'prepared_binding_sha256': ref['sha256'], 'configuration_sha256': replace(config, enabled=True).fingerprint,
            'call_number': packet['next_call_number'], 'function': function, 'max_new_calls': 1,
            'current_acknowledgement': True, 'owner': 'owned'})
        return private / ref['path'], private / approval['path'], replace(config, enabled=True)
    path06, approval06, config06 = finish(base, 'packet06', settled05)
    packet, path, permission, config = base, path06, approval06, config06
    if number == 7:
        # Reduced valid06 preserves original position IDs after dropping question1.
        raw_quiz = candidate('quiz')
        raw_quiz['questions'].insert(0, {**raw_quiz['questions'][0], 'references': [{'physicalPage': 1, 'excerpt': 'absent'}]})
        accepted06 = accept_quiz(raw_quiz, scope, file_name='Uploaded PDF', language='nb').model_dump(mode='json')
        assert [q['id'] for q in accepted06['questions']] == ['question-2']
        claims['api-call-06.claim'] = write(private, 'api-call-06.claim', {'call_number': 6, 'function': 'quiz', 'run_id': 'owned06',
            'approval_sha256': p.digest(path06.read_bytes()), 'body_sha256': base['request_reference']['sha256'],
            'schema_sha256': base['schema_sha256'], 'configuration_sha256': config06.fingerprint})['sha256']
        current = {'version': 1, 'known': pilot.INITIAL_KNOWN + 1_000_000, 'held': []}
        result06 = write(private, 'owned06-quiz-result.json', {'run_id': 'owned06', 'function': 'quiz',
            'state': {'status': 'accepted'}, 'accepted': accepted06, 'accounting': current})
        transport06 = write(private, 'owned06-quiz-transport.json', {'sent': True, 'actual_nanodollars': 1_000_000,
            'candidate_typed': pilot.h.evidence_value(raw_quiz)})
        settled06 = write(private, 'settled06.json', {'status': 'provider-settled', 'call_number': 6,
            'claim_sha256': claims['api-call-06.claim'], 'result_reference': result06, 'transport_reference': transport06, 'accounting': current})
        ledger.write_bytes(p.canonical(current))
        packet = {k: v for k, v in base.items() if k != 'implementation_review'}
        packet.update({'next_call_number': 7, 'function': 'flashcards', 'calls_used_before': 6, 'calls_remaining_before': 1,
            'prior_claims': dict(claims), 'quiz06_packet_reference': {'path': path06.name, 'sha256': p.digest(path06.read_bytes())},
            'quiz06_settlement_reference': settled06, 'quiz06_owner_review_reference': human_binding(private, 'review06', 'quiz', result06['sha256'])})
        path, permission, config = finish(packet, 'packet07', settled06)
    # Native git exclusion checks execute against a completely owned local repository.
    subprocess.run(['git', 'init', '-q', str(root)], check=True)
    (root / '.gitignore').write_text('private/\n.env\n')
    async def worker(self, handle, attempt, headers, receive):
        assert (await receive())['body'] == material.read_bytes()
        workspace = self._workspaces[handle]
        prep = workspace.preparation
        prep.expiry.cancel()
        native = replace(result, session=handle, attempt=attempt)
        prep.scope = (await assess_source(native)).scope
        prep.state, prep.completed, prep.transport_released = 'source-ready', True, True
        self._heavy = None
    monkeypatch.setattr(pilot.SessionStore, 'upload_preparation', worker)
    return root, private, material, path, packet, permission, config, scope


@pytest.mark.parametrize('number', [6, 7])
def test_full_real_authority_cli_execute_one_send_and_handoff(tmp_path, monkeypatch, capsys, number):
    from types import SimpleNamespace
    from backend.app.generation import HTTPXAdapter
    root, private, material, path, packet, permission, config, scope = full_owned_chain(tmp_path, monkeypatch, number=number)
    calls = []
    def transport(request):
        assert (private / f'api-call-{number:02}.claim').exists()
        function = json.loads(request.content)['response_format']['json_schema']['name']
        calls.append(function)
        return response(envelope(candidate(function)))
    loaded = []
    def loader():
        loaded.append(True)
        return SimpleNamespace(adapter=owned_backend(transport))
    monkeypatch.setattr(pilot, 'service_from_env_file', loader)
    # Full dry load/preparation must neither load backend nor mutate ledger/claims.
    before = (private / 'numeric/budget.json').read_bytes()
    assert pilot.main(['--packet', str(path), '--material', str(material)]) == 0
    assert json.loads(capsys.readouterr().out)['generation_calls'] == 0
    assert not loaded and not calls and (private / 'numeric/budget.json').read_bytes() == before
    assert pilot.main(['--packet', str(path), '--material', str(material), '--live-approved', '--execution-approval', str(permission)]) == 0
    result = json.loads(capsys.readouterr().out)
    assert result['status'] == ('awaiting-human-quiz-review' if number == 6 else 'awaiting-human-card-review')
    assert loaded == [True] and calls == [pilot.FUNCTIONS[number]]
    assert result['automatic_next_call'] is False and not (private / 'pilot.owner').exists()


def owned_backend(handler):
    from backend.app.generation import HTTPXAdapter
    class Backend:
        def available(self, config):
            return config.enabled
        def redact(self, raw):
            return raw
        async def dispatch(self, plan, config, receipt, *, clock):
            delegate = HTTPXAdapter(httpx.MockTransport(handler))
            delegate._response_evidence_sink = self._response_evidence_sink
            synthetic = replace(config, synthetic=True)
            return await delegate.dispatch(replace(plan, configuration_sha256=synthetic.fingerprint), synthetic, receipt, clock=clock)
    return Backend()


def rewrite_ref(private, ref, value):
    (private / ref['path']).write_bytes(p.canonical(value))
    ref['sha256'] = p.digest((private / ref['path']).read_bytes())


def refresh_packet(private, path, packet, permission):
    config = p.Configuration(**packet['configuration'])
    current_settlement = packet['summary05_settlement_reference' if packet['next_call_number'] == 6 else 'quiz06_settlement_reference']
    config = replace(config, account_revision=current_settlement['sha256'])
    packet['configuration'] = asdict(config)
    packet['configuration_sha256'] = config.fingerprint
    packet['estimated_count']['configuration_sha256'] = config.fingerprint
    review_ref = packet['implementation_review']
    review = pilot.h.referenced_json(private, review_ref)
    review['prepared_fields_sha256'] = pilot.review_binding(packet)
    rewrite_ref(private, review_ref, review)
    path.write_bytes(p.canonical(packet))
    approval = json.loads(permission.read_bytes())
    approval['prepared_binding_sha256'] = p.digest(path.read_bytes())
    approval['configuration_sha256'] = replace(config, enabled=True).fingerprint
    permission.write_bytes(p.canonical(approval))


@pytest.mark.parametrize('change', ['cap', 'source', 'config', 'facts', 'approval', 'summary-seed', 'request-symlink', 'fact-symlink'])
def test_full_chain_changed_bindings_block_before_backend_loader(tmp_path, monkeypatch, capsys, change):
    root, private, material, path, packet, permission, config, scope = full_owned_chain(tmp_path, monkeypatch)
    def forbidden():
        pytest.fail('backend loader forbidden')
    monkeypatch.setattr(pilot, 'service_from_env_file', forbidden)
    if change == 'cap':
        packet['total_api_calls'] = 8
    elif change == 'source':
        material.write_bytes(b'changed owned source')
    elif change == 'config':
        packet['configuration']['model'] = 'changed'
    elif change == 'facts':
        (private / 'fact.json').write_text('{}')
    elif change == 'approval':
        approval = json.loads(permission.read_bytes())
        approval['current_acknowledgement'] = False
        permission.write_bytes(p.canonical(approval))
    elif change == 'summary-seed':
        settled = pilot.h.referenced_json(private, packet['summary05_settlement_reference'])
        transport = pilot.h.referenced_json(private, settled['transport_reference'])
        unequal = candidate()
        unequal['blocks'][1]['content'][0]['text'] = 'Different but valid accepted explanation.'
        # Both candidates independently validate; the new one must still fail content equality.
        accept_summary(unequal, scope, file_name='Uploaded PDF', language='nb', detail='brief')
        transport['candidate_typed'] = pilot.h.evidence_value(unequal)
        rewrite_ref(private, settled['transport_reference'], transport)
        rewrite_ref(private, packet['summary05_settlement_reference'], settled)
        refresh_packet(private, path, packet, permission)
    elif change.endswith('symlink'):
        ref = packet['request_reference'] if change == 'request-symlink' else pilot.h.referenced_json(private, packet['facts_reference'])['service']['reference']
        target = private / ref['path']
        original = private / ('original-' + target.name)
        target.rename(original)
        target.symlink_to(original.name)
    if change in ('cap', 'config'):
        path.write_bytes(p.canonical(packet))
    assert pilot.main(['--packet', str(path), '--material', str(material), '--live-approved', '--execution-approval', str(permission)]) == 1
    stopped = json.loads(capsys.readouterr().out)
    if change == 'summary-seed':
        assert stopped['reason'] == 'summary-seed'
    assert not (private / 'api-call-06.claim').exists()
    assert json.loads((private / 'numeric/budget.json').read_bytes())['held'] == []


@pytest.mark.parametrize('change', ['facts-reference', 'fact', 'policy', 'approval', 'source'])
def test_mutation_during_preparation_blocks_before_key_budget_and_send(tmp_path, monkeypatch, capsys, change):
    root, private, material, path, packet, permission, config, scope = full_owned_chain(tmp_path, monkeypatch)
    normal = pilot.prepare
    async def changed(*args, **kwargs):
        prepared = await normal(*args, **kwargs)
        if change == 'source':
            material.write_bytes(b'changed during source preparation')
        elif change == 'approval':
            value = json.loads(permission.read_bytes())
            value['current_acknowledgement'] = False
            permission.write_bytes(p.canonical(value))
        else:
            name = {'facts-reference': 'facts.json', 'fact': 'fact.json', 'policy': 'owner-policy-confirmation.json'}[change]
            (private / name).write_text('{}')
        return prepared
    monkeypatch.setattr(pilot, 'prepare', changed)
    def forbidden(*args, **kwargs):
        pytest.fail('backend key or Budget loading forbidden after changed binding')
    monkeypatch.setattr(pilot, 'service_from_env_file', forbidden)
    monkeypatch.setattr(pilot, 'Budget', forbidden)
    assert pilot.main(['--packet', str(path), '--material', str(material), '--live-approved', '--execution-approval', str(permission)]) == 1
    assert json.loads(capsys.readouterr().out)['status'] == 'blocked-or-stopped'
    assert not (private / 'api-call-06.claim').exists()


def test_trackable_ledger_blocks_direct_execute_before_budget_key_or_send(tmp_path, monkeypatch):
    root, private, material, path, packet, permission, config, scope = full_owned_chain(tmp_path, monkeypatch)
    ledger = private / 'numeric/budget.json'
    public = root / 'numeric'
    public.mkdir(mode=0o700)
    public_ledger = public / 'budget.json'
    ledger.rename(public_ledger)
    packet['ledger_inventory'] = {'numeric/budget.json': p.digest(public_ledger.read_bytes())}
    refresh_packet(private, path, packet, permission)
    packet, digest, config, facts_value = pilot.load_authority(path, material=material, root=root, private=private)
    def forbidden(*args, **kwargs):
        pytest.fail('trackable ledger must block before Budget/backend loading')
    monkeypatch.setattr(pilot, 'service_from_env_file', forbidden)
    monkeypatch.setattr(pilot, 'Budget', forbidden)
    with pytest.raises(pilot.PilotBlocked, match='private-exclusion'):
        asyncio.run(pilot.execute(material, private, path, packet, digest, config, facts_value, permission))
    assert not (private / 'api-call-06.claim').exists()


@pytest.mark.parametrize('change', ['empty-output', 'unequal-output', 'unsupported-candidate'])
def test_cards_revalidate_actual_quiz_candidate_output_current_source(tmp_path, monkeypatch, capsys, change):
    root, private, material, path, packet, permission, config, scope = full_owned_chain(tmp_path, monkeypatch, number=7)
    settled = pilot.h.referenced_json(private, packet['quiz06_settlement_reference'])
    result = pilot.h.referenced_json(private, settled['result_reference'])
    if change == 'empty-output':
        result['accepted']['questions'] = []
    elif change == 'unequal-output':
        result['accepted']['questions'][0]['explanation'] = 'Different valid explanation.'
    else:
        transport = pilot.h.referenced_json(private, settled['transport_reference'])
        bad = candidate('quiz')
        bad['questions'][0]['references'][0]['excerpt'] = 'unsupported'
        transport['candidate_typed'] = pilot.h.evidence_value(bad)
        rewrite_ref(private, settled['transport_reference'], transport)
    if change != 'unsupported-candidate':
        rewrite_ref(private, settled['result_reference'], result)
        binding = pilot.h.referenced_json(private, packet['quiz06_owner_review_reference'])
        original = pilot.h.referenced_json(private, binding['original_review_reference'])
        original['artifact_sha256'] = settled['result_reference']['sha256']
        rewrite_ref(private, binding['original_review_reference'], original)
        binding['artifact_sha256'] = original['artifact_sha256']
        rewrite_ref(private, packet['quiz06_owner_review_reference'], binding)
    rewrite_ref(private, packet['quiz06_settlement_reference'], settled)
    refresh_packet(private, path, packet, permission)
    monkeypatch.setattr(pilot, 'service_from_env_file', lambda: pytest.fail('no backend loader for invalid06 seed'))
    assert pilot.main(['--packet', str(path), '--material', str(material), '--live-approved', '--execution-approval', str(permission)]) == 1
    assert json.loads(capsys.readouterr().out)['reason'] == 'quiz-seed'
    assert not (private / 'api-call-07.claim').exists()


@pytest.mark.parametrize('field', ['reviewer', 'owner_statement', 'artifact_sha256', 'source_sha256', 'function', 'observations'])
def test_human_binding_requires_exact_original_statement_identity(tmp_path, field):
    ref = human_binding(tmp_path, 'human', 'summary', 'artifact')
    binding = pilot.h.referenced_json(tmp_path, ref)
    original = pilot.h.referenced_json(tmp_path, binding['original_review_reference'])
    original[field] = 'changed'
    rewrite_ref(tmp_path, binding['original_review_reference'], original)
    rewrite_ref(tmp_path, ref, binding)
    with pytest.raises(pilot.PilotBlocked, match='owner-review'):
        pilot.owner_review(tmp_path, ref, function='summary', artifact_hash='artifact')


@pytest.mark.parametrize('array', [None, {}, 'bad-array', 1])
def test_malformed_initial_array_retains_result_without_invented_ids(tmp_path, array):
    def transport(request):
        bad = candidate('quiz')
        bad['questions'] = array
        return response(envelope(bad))
    async def scenario():
        store, ticket, workspace, budget = await setup(tmp_path, transport)
        seeded(workspace)
        service = store._generation_service
        packet, _ = packet_for(workspace.preparation.scope, service.configuration)
        service.evidence = lambda plan: pilot.estimate(plan, service.configuration, facts(), budget.snapshot)
        service.adapter = pilot.ClaimedAdapter(service.adapter, tmp_path, packet, 'packet', 'permission', 'malformed')
        try:
            with pytest.raises(pilot.PilotBlocked, match='generation-rejected'):
                await pilot.run_one(store, ticket, workspace, tmp_path, 'malformed', 'quiz')
            subset = json.loads((tmp_path / 'malformed-quiz-subset.json').read_bytes())
            assert subset['initial_ids'] is None and subset['omitted_ids'] is None
            assert subset['initial_shape'] == 'invalid'
            result = json.loads((tmp_path / 'malformed-quiz-result.json').read_bytes())
            assert result['state']['status'] == 'rejected' and result['accounting']['held'] == []
        finally:
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())


def test_zero_dispatch_rejection_keeps_actual_state_and_fixed_reason(tmp_path):
    async def scenario():
        store, ticket, workspace, budget = await setup(tmp_path, lambda request: pytest.fail('no send'))
        seeded(workspace)
        store._generation_service.evidence = None
        try:
            with pytest.raises(pilot.PilotBlocked, match='generation-rejected'):
                await pilot.run_one(store, ticket, workspace, tmp_path, 'zero', 'quiz')
            result = json.loads((tmp_path / 'zero-quiz-result.json').read_bytes())
            subset = json.loads((tmp_path / 'zero-quiz-subset.json').read_bytes())
            assert result['state']['code'] == 'setup-required'
            assert subset['initial_shape'] == 'no-dispatch-evidence' and subset['initial_ids'] is None
            assert budget.snapshot == {'version': 1, 'known': 0, 'held': []}
        finally:
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())


@pytest.mark.parametrize('boundary,exitcode', [('owner', 71), ('claimed-send', 72)])
def test_abrupt_subprocess_exit_preserves_durable_owner_claim_and_hold(tmp_path, monkeypatch, capsys, boundary, exitcode):
    from backend.app.budget import Budget, BudgetError
    root, private, material, path, packet, permission, config, scope = full_owned_chain(tmp_path, monkeypatch)
    code = r'''
import asyncio, importlib.util, json, os, pathlib, socket, sys
from dataclasses import replace
from types import SimpleNamespace
module_path, root_value, private_value, boundary = sys.argv[1:]
sys.path.insert(0, str(pathlib.Path(module_path).parents[2]))
def denied(*args, **kwargs):
    raise AssertionError('outbound denied')
socket.socket.connect = socket.socket.connect_ex = socket.socket.sendto = denied
socket.getaddrinfo = socket.gethostbyname = denied
spec = importlib.util.spec_from_file_location('owned_crash', module_path)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.ROOT, m.PRIVATE = pathlib.Path(root_value), pathlib.Path(private_value)
m.APPROVAL = m.ROOT / '_bmad-output/implementation-artifacts/spec-4-8-continue-quiz-flashcards.md'
material = m.PRIVATE / 'T1-live-pilot.pdf'
m.h.MATERIAL_SHA256 = m.p.digest(material.read_bytes())
from backend.app.pdf_ipc import PdfResult, PhysicalPage
from backend.app.source_policy import assess_source
async def worker(self, handle, attempt, headers, receive):
    await receive()
    prep = self._workspaces[handle].preparation
    prep.expiry.cancel()
    native = PdfResult(handle, attempt, tuple(PhysicalPage(i, 'Original source with café. More original text.', ()) for i in range(1, 7)))
    prep.scope = (await assess_source(native)).scope
    prep.state, prep.completed, prep.transport_released = 'source-ready', True, True
    self._heavy = None
m.SessionStore.upload_preparation = worker
class CrashBackend:
    def available(self, config): return True
    def redact(self, raw): return raw
    async def dispatch(self, plan, config, receipt, **kwargs):
        receipt.sent = True
        os._exit(72)
m.service_from_env_file = lambda: SimpleNamespace(adapter=CrashBackend())
if boundary == 'owner':
    async def stop_after_owner(*args, **kwargs): os._exit(71)
    m.prepare = stop_after_owner
raise SystemExit(m.main(['--packet', str(m.PRIVATE / 'packet06.json'), '--material', str(material),
    '--live-approved', '--execution-approval', str(m.PRIVATE / 'packet06-permission.json')]))
'''
    child = subprocess.run([sys.executable, '-c', code, str(PATH), str(root), str(private), boundary], capture_output=True, text=True)
    assert child.returncode == exitcode, (child.stdout, child.stderr)
    assert (private / 'pilot.owner').is_dir()
    ledger = json.loads((private / 'numeric/budget.json').read_bytes())
    if boundary == 'claimed-send':
        assert (private / 'api-call-06.claim').exists()
        assert ledger == {'version': 1, 'known': pilot.INITIAL_KNOWN, 'held': [350_000_000]}
        assert (private / 'numeric/budget.owner').is_dir()
        with pytest.raises(BudgetError):
            Budget(private / 'numeric')
    else:
        assert not (private / 'api-call-06.claim').exists()
        assert ledger['held'] == []
    monkeypatch.setattr(pilot, 'service_from_env_file', lambda: pytest.fail('crashed execution cannot reopen/send'))
    assert pilot.main(['--packet', str(path), '--material', str(material), '--live-approved', '--execution-approval', str(permission)]) == 1
    assert json.loads(capsys.readouterr().out)['status'] == 'blocked-or-stopped'
    assert (private / 'pilot.owner').exists()
    assert json.loads((private / 'numeric/budget.json').read_bytes()) == ledger



def quiz_retry_chain(tmp_path, monkeypatch):
    import shutil
    root, private, material, old_path, old, _, old_config, scope = full_owned_chain(tmp_path, monkeypatch)
    approval = root / pilot.RETRY_APPROVAL_RELATIVE
    shutil.copyfile(PATH.parents[2] / pilot.RETRY_APPROVAL_RELATIVE, approval)
    claims = dict(old['prior_claims'])
    claims['api-call-06.claim'] = write(private, 'api-call-06.claim', {'call_number': 6, 'function': 'quiz',
        'run_id': 'failed06', 'approval_sha256': p.digest(old_path.read_bytes()),
        'body_sha256': old['request_reference']['sha256'], 'schema_sha256': old['schema_sha256'],
        'configuration_sha256': old_config.fingerprint})['sha256']
    before = {'version': 1, 'known': pilot.INITIAL_KNOWN, 'held': [350_000_000]}
    after = {'version': 1, 'known': pilot.INITIAL_KNOWN, 'held': []}
    ledger_bytes = lambda state: (json.dumps(state, separators=(',', ':')) + '\n').encode('ascii')
    result = write(private, 'failed06-quiz-result.json', {'run_id': 'failed06', 'function': 'quiz',
        'accepted': None, 'accounting': before, 'state': {'status': 'rejected', 'code': 'service-failed'}})
    transport = write(private, 'failed06-quiz-transport.json', {'sent': True, 'actual_nanodollars': None})
    before_ref = write(private, 'before06.json', before)
    intent = write(private, 'intent06.json', {'status': 'operator-reconciliation-intent',
        'reconciled_call_number': 6, 'reported_call_cost_usd': '0.00', 'source': 'Owned report',
        'owner_statement': 'Det var ingen kostnad i OpenRouter for Quiz06',
        'not_assumed_from_http_status': True, 'provider_usage_cost_in_failed_response': None,
        'before_state': before, 'before_sha256': p.digest(ledger_bytes(before)),
        'before_reference': before_ref, 'requested_after': after, 'claims': claims,
        'future_calls_authorized': False, 'new_calls': 0})
    audit = write(private, 'audit06.json', {'status': 'manually-reconciled', 'after_state': after,
        'claims_unchanged': True, 'future_calls_authorized': False, 'new_calls': 0,
        'intent_reference': intent, 'before_sha256': p.digest(ledger_bytes(before)),
        'after_sha256': p.digest(ledger_bytes(after))})
    (private / 'numeric/budget.json').write_bytes(ledger_bytes(after))
    before_raw = {'path': 'before06-raw.json', 'sha256': pilot.h.record_raw(private, 'before06-raw.json', ledger_bytes(before))}
    after_raw = {'path': 'after06-raw.json', 'sha256': pilot.h.record_raw(private, 'after06-raw.json', ledger_bytes(after))}
    byte_proof = write(private, 'audit06-bytes.json', {'original_reconciliation_reference': audit,
        'before_raw_reference': before_raw, 'after_raw_reference': after_raw})
    packet = {k: v for k, v in old.items() if k != 'implementation_review'}
    packet.update({'purpose': 'quiz06-schema-control', 'next_call_number': 7, 'function': 'quiz',
        'calls_used_before': 6, 'calls_remaining_before': 1, 'prior_claims': claims,
        'approval_sha256': pilot.RETRY_APPROVAL_SHA256,
        'quiz06_packet_reference': {'path': old_path.name, 'sha256': p.digest(old_path.read_bytes())},
        'quiz06_result_reference': result, 'quiz06_transport_reference': transport,
        'quiz06_reconciliation_reference': audit, 'quiz06_reconciliation_bytes_reference': byte_proof})
    config = replace(p.Configuration(**old['configuration']), revision=pilot.RETRY_APPROVAL_SHA256,
                     account_revision=audit['sha256'])
    request = p.build(scope, 'quiz', 'nb', 'brief', config, admitted_at=1, deadline=121)
    packet.update({'configuration': asdict(config), 'configuration_sha256': config.fingerprint,
        'estimated_count': asdict(p.estimated_count(request, config, pilot.RETRY_APPROVAL_SHA256)),
        'request_reference': write(private, 'retry-request.json', json.loads(request.body)),
        'schema_sha256': request.schema_sha256, 'ledger_inventory': pilot.h.inventory(root),
        'implementation_hashes': pilot.implementation_hashes(root)})
    packet['implementation_review'] = write(private, 'retry-review.json', {'status': 'pass',
        'scope': 'single-practice-continuation', 'reviewer': 'owned',
        'prepared_fields_sha256': pilot.review_binding(packet)})
    ref = write(private, 'retry07.json', packet)
    permission = write(private, 'retry07-permission.json', {'execution_authorized': True,
        'prepared_binding_sha256': ref['sha256'], 'configuration_sha256': replace(config, enabled=True).fingerprint,
        'call_number': 7, 'function': 'quiz', 'max_new_calls': 1, 'current_acknowledgement': True, 'owner': 'owned'})
    return root, private, material, private / ref['path'], packet, private / permission['path']


def test_quiz07_retry_full_dry_and_one_execute_with_no_replay(tmp_path, monkeypatch, capsys):
    from types import SimpleNamespace
    root, private, material, path, packet, permission = quiz_retry_chain(tmp_path, monkeypatch)
    calls, loaded = [], []
    def transport(request):
        assert (private / 'api-call-07.claim').exists()
        assert json.loads(request.content)['response_format']['json_schema']['name'] == 'quiz'
        calls.append('quiz')
        return response(envelope(candidate('quiz')))
    def loader():
        loaded.append(True)
        return SimpleNamespace(adapter=owned_backend(transport))
    monkeypatch.setattr(pilot, 'service_from_env_file', loader)
    original_claims = {p.name: p.read_bytes() for p in private.glob('api-call-*.claim')}
    assert pilot.main(['--packet', str(path), '--material', str(material)]) == 0
    assert not loaded and not calls and len(list(private.glob('api-call-*.claim'))) == 6
    capsys.readouterr()
    args = ['--packet', str(path), '--material', str(material), '--live-approved', '--execution-approval', str(permission)]
    assert pilot.main(args) == 0
    result = json.loads(capsys.readouterr().out)
    assert result['status'] == 'awaiting-human-quiz-review'
    assert result['accounting'] == {'version': 1, 'known': pilot.INITIAL_KNOWN + 1_000_000, 'held': []}
    assert calls == ['quiz'] and loaded == [True] and not (private / 'pilot.owner').exists()
    assert all((private / name).read_bytes() == raw for name, raw in original_claims.items())
    assert pilot.main(args) == 1
    assert calls == ['quiz'] and loaded == [True]


@pytest.mark.parametrize('change', ['purpose', 'function', 'approval', 'audit', 'claim', 'ledger', 'missing-permission'])
def test_quiz07_retry_gate_failures_never_load_key_or_send(tmp_path, monkeypatch, capsys, change):
    root, private, material, path, packet, permission = quiz_retry_chain(tmp_path, monkeypatch)
    loaded = []
    def denied(*args, **kwargs):
        loaded.append(True)
        raise AssertionError('backend must not be loaded')
    monkeypatch.setattr(pilot, 'service_from_env_file', denied)
    if change == 'audit':
        (private / packet['quiz06_reconciliation_reference']['path']).write_bytes(b'{}')
    elif change == 'claim':
        (private / 'api-call-06.claim').write_bytes(b'{}')
    elif change == 'ledger':
        (private / 'numeric/budget.json').write_bytes(p.canonical({'version': 1, 'known': pilot.INITIAL_KNOWN, 'held': [350_000_000]}))
    elif change == 'missing-permission':
        permission.unlink()
    else:
        packet[{'purpose': 'purpose', 'function': 'function', 'approval': 'approval_sha256'}[change]] = 'changed'
        path.write_bytes(p.canonical(packet))
    assert pilot.main(['--packet', str(path), '--material', str(material), '--live-approved', '--execution-approval', str(permission)]) == 1
    assert not (private / 'api-call-07.claim').exists()
    assert not loaded


def refresh_retry_fixture(private, path, packet, permission):
    config = replace(p.Configuration(**packet['configuration']), account_revision=packet['quiz06_reconciliation_reference']['sha256'])
    packet['configuration'] = asdict(config)
    packet['configuration_sha256'] = config.fingerprint
    packet['estimated_count']['configuration_sha256'] = config.fingerprint
    review = pilot.h.referenced_json(private, packet['implementation_review'])
    review['prepared_fields_sha256'] = pilot.review_binding(packet)
    rewrite_ref(private, packet['implementation_review'], review)
    path.write_bytes(p.canonical(packet))
    approval = json.loads(permission.read_bytes())
    approval['prepared_binding_sha256'] = p.digest(path.read_bytes())
    approval['configuration_sha256'] = replace(config, enabled=True).fingerprint
    permission.write_bytes(p.canonical(approval))


@pytest.mark.parametrize('change', ['audit-total', 'intent-claims', 'before-digest', 'accepted06', 'after-bytes'])
def test_retry_rebound_malformed_evidence_is_rejected_before_loader(tmp_path, monkeypatch, change):
    root, private, material, path, packet, permission = quiz_retry_chain(tmp_path, monkeypatch)
    loaded = []
    monkeypatch.setattr(pilot, 'service_from_env_file', lambda: loaded.append(True))
    audit = pilot.h.referenced_json(private, packet['quiz06_reconciliation_reference'])
    proof = pilot.h.referenced_json(private, packet['quiz06_reconciliation_bytes_reference'])
    if change == 'accepted06':
        result = pilot.h.referenced_json(private, packet['quiz06_result_reference'])
        result['accepted'] = {'questions': []}
        rewrite_ref(private, packet['quiz06_result_reference'], result)
    elif change == 'after-bytes':
        after = {'version': 1, 'known': pilot.INITIAL_KNOWN, 'held': []}
        raw = p.canonical(after)
        ref = proof['after_raw_reference']
        (private / ref['path']).write_bytes(raw)
        ref['sha256'] = p.digest(raw)
    elif change == 'audit-total':
        audit['after_state']['known'] += 1
    else:
        intent = pilot.h.referenced_json(private, audit['intent_reference'])
        if change == 'intent-claims':
            intent['claims']['api-call-06.claim'] = '0' * 64
        else:
            intent['before_sha256'] = '0' * 64
            audit['before_sha256'] = '0' * 64
        rewrite_ref(private, audit['intent_reference'], intent)
    rewrite_ref(private, packet['quiz06_reconciliation_reference'], audit)
    proof['original_reconciliation_reference'] = packet['quiz06_reconciliation_reference']
    rewrite_ref(private, packet['quiz06_reconciliation_bytes_reference'], proof)
    refresh_retry_fixture(private, path, packet, permission)
    # Assert a specific inner checker rejects, beyond otherwise refreshed outer hashes.
    with pytest.raises(pilot.PilotBlocked, match='retry-accounting|retry-predecessor'):
        pilot.retry_accounting(packet, private)
    assert pilot.main(['--packet', str(path), '--material', str(material), '--live-approved', '--execution-approval', str(permission)]) == 1
    assert not loaded and not (private / 'api-call-07.claim').exists()


def test_quiz07_failure_retains_hold_claim_and_all_predecessor_evidence(tmp_path, monkeypatch, capsys):
    from types import SimpleNamespace
    root, private, material, path, packet, permission = quiz_retry_chain(tmp_path, monkeypatch)
    evidence = {p.name: p.read_bytes() for p in private.glob('*.json')}
    claims = {p.name: p.read_bytes() for p in private.glob('api-call-*.claim')}
    loaded, calls = [], []
    def transport(request):
        assert (private / 'api-call-07.claim').exists()
        calls.append('quiz')
        return httpx.Response(400, stream=httpx.ByteStream(b'{"error":{"message":"Owned invalid argument"}}'))
    def loader():
        loaded.append(True)
        return SimpleNamespace(adapter=owned_backend(transport))
    monkeypatch.setattr(pilot, 'service_from_env_file', loader)
    args = ['--packet', str(path), '--material', str(material), '--live-approved', '--execution-approval', str(permission)]
    assert pilot.main(args) == 1
    outcome = json.loads(capsys.readouterr().out)
    assert outcome['reason'] == 'accounting-unresolved'
    assert json.loads((private / 'numeric/budget.json').read_bytes()) == {'version': 1, 'known': pilot.INITIAL_KNOWN, 'held': [350_000_000]}
    assert all((private / name).read_bytes() == raw for name, raw in {**evidence, **claims}.items())
    assert (private / 'api-call-07.claim').exists() and not (private / 'pilot.owner').exists()
    assert pilot.main(args) == 1
    assert loaded == [True] and calls == ['quiz']


def flashcard08_chain(tmp_path, monkeypatch):
    import shutil, io
    from contextlib import redirect_stdout
    from types import SimpleNamespace
    root, private, material, path07, packet07, permission07 = quiz_retry_chain(tmp_path, monkeypatch)
    # Produce owned accepted/settled07 through the existing complete runner, not fabricated output.
    with monkeypatch.context() as scoped, redirect_stdout(io.StringIO()):
        scoped.setattr(pilot, 'service_from_env_file', lambda: SimpleNamespace(adapter=owned_backend(lambda r: response(envelope(candidate('quiz'))))))
        assert pilot.main(['--packet', str(path07), '--material', str(material), '--live-approved', '--execution-approval', str(permission07)]) == 0
    approval = root / pilot.CARDS_APPROVAL_RELATIVE
    shutil.copyfile(PATH.parents[2] / pilot.CARDS_APPROVAL_RELATIVE, approval)
    claims = {p.name: pilot.p.digest(p.read_bytes()) for p in private.glob('api-call-*.claim')}
    claim = pilot.h.referenced_json(private, {'path': 'api-call-07.claim', 'sha256': claims['api-call-07.claim']})
    run = claim['run_id']
    result_name, transport_name = f'{run}-quiz-result.json', f'{run}-quiz-transport.json'
    result_ref = {'path': result_name, 'sha256': p.digest((private / result_name).read_bytes())}
    transport_ref = {'path': transport_name, 'sha256': p.digest((private / transport_name).read_bytes())}
    current = json.loads((private / 'numeric/budget.json').read_bytes())
    settled = write(private, 'settled07.json', {'status': 'provider-settled', 'call_number': 7,
        'claim_sha256': claims['api-call-07.claim'], 'accounting': current,
        'result_reference': result_ref, 'transport_reference': transport_ref})
    detail = write(private, 'quality07-detail.json', {'findings': ['F1', 'F2', 'F3'], 'kind': 'owned detailed review'})
    quality = write(private, 'quality07.json', {'run_id': run, 'result_sha256': result_ref['sha256'],
        'source_sha256': pilot.h.MATERIAL_SHA256, 'review_kind': 'agent-source-review',
        'owner_acceptance': False, 'formal_case_pass': False, 'whole_items_needing_clarification': 3,
        'detailed_review_sha256': detail['sha256']})
    original_instruction = write(private, 'cards-owner-original.json', {'owner': 'Camilla',
        'statement': 'Owned conditional one-call instruction', 'source': 'current conversation',
        'function': 'flashcards', 'material_sha256': pilot.h.MATERIAL_SHA256, 'conditional_single_call': True})
    authority = write(private, 'cards-owner.json', {'owner': 'Camilla', 'statement': 'Owned conditional one-call instruction',
        'original_instruction_reference': original_instruction, 'call_number': 8, 'function': 'flashcards', 'max_new_calls': 1, 'total_api_calls': 8,
        'matching_array_limits_found': [8, 10], 'quiz_quality_findings_waived': False,
        'material_sha256': pilot.h.MATERIAL_SHA256, 'reservation_nanodollars': 350_000_000,
        'pilot_ceiling_nanodollars': pilot.CEILING, 'project_ceiling_nanodollars': 5_000_000_000})
    config = replace(p.Configuration(**packet07['configuration']), revision=pilot.CARDS_APPROVAL_SHA256,
        account_revision=settled['sha256'], parameter_revision=p.digest(p.canonical(p._provider_schema('flashcards'))))
    scope = source()
    # Existing fixture preparation spans six identical owned pages; use its bound snapshot.
    retained = pilot.h.referenced_json(private, packet07['retained_source_reference'])
    from backend.app.pdf_ipc import PdfResult, PhysicalPage
    from backend.app.source_policy import assess_source
    scope = asyncio.run(assess_source(PdfResult('a' * 43, 'b' * 43,
        tuple(PhysicalPage(x['physical_page'], x['text'], ()) for x in retained['pages'])))).scope
    request = p.build(scope, 'flashcards', 'nb', 'brief', config, admitted_at=1, deadline=121)
    packet = {k: v for k, v in packet07.items() if k != 'implementation_review'}
    packet.update({'purpose': 'flashcards08-schema-control', 'next_call_number': 8, 'function': 'flashcards',
        'total_api_calls': 8, 'calls_used_before': 7, 'calls_remaining_before': 1,
        'approval_sha256': pilot.CARDS_APPROVAL_SHA256, 'prior_claims': claims,
        'quiz07_packet_reference': {'path': path07.name, 'sha256': p.digest(path07.read_bytes())},
        'quiz07_settlement_reference': settled, 'quiz07_agent_review_reference': quality,
        'quiz07_agent_review_detail_reference': detail,
        'flashcards_owner_authority_reference': authority,
        'configuration': asdict(config), 'configuration_sha256': config.fingerprint,
        'schema_sha256': request.schema_sha256,
        'request_reference': write(private, 'cards08-request.json', json.loads(request.body)),
        'estimated_count': asdict(p.estimated_count(request, config, pilot.CARDS_APPROVAL_SHA256)),
        'ledger_inventory': pilot.h.inventory(root), 'implementation_hashes': pilot.implementation_hashes(root)})
    packet['implementation_review'] = write(private, 'cards08-review.json', {'status': 'pass',
        'scope': 'single-practice-continuation', 'reviewer': 'owned', 'prepared_fields_sha256': pilot.review_binding(packet)})
    ref = write(private, 'cards08.json', packet)
    permission = write(private, 'cards08-permission.json', {'execution_authorized': True,
        'prepared_binding_sha256': ref['sha256'], 'configuration_sha256': replace(config, enabled=True).fingerprint,
        'call_number': 8, 'function': 'flashcards', 'max_new_calls': 1, 'current_acknowledgement': True, 'owner': 'Camilla'})
    return root, private, material, private / ref['path'], packet, private / permission['path']


@pytest.mark.parametrize('mode', ['success', 'unknown-cost', 'invalid-settled'])
def test_cards08_full_dry_single_send_outcomes_and_no_replay(tmp_path, monkeypatch, capsys, mode):
    from types import SimpleNamespace
    root, private, material, path, packet, permission = flashcard08_chain(tmp_path, monkeypatch)
    prior_evidence = {str(p.relative_to(private)): p.read_bytes() for p in private.rglob('*')
                      if p.is_file() and p.parent != private / 'numeric'}
    ledger = private / 'numeric/budget.json'
    before = ledger.read_bytes()
    loaded, calls = [], []
    def transport(request):
        assert (private / 'api-call-08.claim').exists()
        assert json.loads(request.content)['response_format']['json_schema']['name'] == 'flashcards'
        calls.append('flashcards')
        if mode == 'unknown-cost':
            return httpx.Response(400, stream=httpx.ByteStream(b'{"error":{"message":"Owned failure"}}'))
        value = candidate('flashcards')
        if mode == 'invalid-settled':
            value['cards'] = 'malformed'
        return response(envelope(value))
    def loader():
        loaded.append(True)
        return SimpleNamespace(adapter=owned_backend(transport))
    monkeypatch.setattr(pilot, 'service_from_env_file', loader)
    assert pilot.main(['--packet', str(path), '--material', str(material)]) == 0
    assert ledger.read_bytes() == before and not loaded and not calls
    capsys.readouterr()
    args = ['--packet', str(path), '--material', str(material), '--live-approved', '--execution-approval', str(permission)]
    assert pilot.main(args) == (0 if mode == 'success' else 1)
    outcome = json.loads(capsys.readouterr().out)
    if mode == 'success':
        assert outcome['status'] == 'awaiting-human-card-review'
    else:
        assert outcome['reason'] == ('accounting-unresolved' if mode == 'unknown-cost' else 'generation-rejected')
    state = json.loads(ledger.read_bytes())
    assert state['held'] == ([350_000_000] if mode == 'unknown-cost' else [])
    assert state['known'] == json.loads(before)['known'] + (0 if mode == 'unknown-cost' else 1_000_000)
    assert all((private / name).read_bytes() == raw for name, raw in prior_evidence.items())
    claim = json.loads((private / 'api-call-08.claim').read_bytes())
    run = claim['run_id']
    response_evidence = json.loads((private / f'{run}-flashcards-response.json').read_bytes())
    transport_evidence = json.loads((private / f'{run}-flashcards-transport.json').read_bytes())
    result = json.loads((private / f'{run}-flashcards-result.json').read_bytes())
    subset = json.loads((private / f'{run}-flashcards-subset.json').read_bytes())
    assert response_evidence['status'] == (400 if mode == 'unknown-cost' else 200)
    assert response_evidence['body_redacted_base64']
    assert transport_evidence['sent'] is True
    assert transport_evidence['actual_nanodollars'] == (None if mode == 'unknown-cost' else 1_000_000)
    raw_candidate = pilot.decoded(transport_evidence['candidate_typed'])
    if mode == 'unknown-cost':
        assert raw_candidate is None
    else:
        assert raw_candidate['cards'] == ('malformed' if mode == 'invalid-settled' else candidate('flashcards')['cards'])
    assert result['accounting'] == state and (result['accepted'] is not None) == (mode == 'success')
    assert subset['refilled'] is False and subset['quality_review'] == 'pending-human'
    if mode == 'success':
        assert subset['initial_ids'] == subset['retained_ids'] == ['card-1'] and subset['omitted_ids'] == []
        assert json.loads((private / f'{run}-completion.json').read_bytes())['status'] == 'awaiting-human-card-review'
    else:
        assert subset['retained_ids'] == []
        assert json.loads((private / f'{run}-stopped.json').read_bytes())['reason'] == outcome['reason']

    assert pilot.main(args) == 1
    assert calls == ['flashcards'] and loaded == [True]
    assert not (private / 'api-call-09.claim').exists() and not (private / 'pilot.owner').exists()


def refresh_cards_fixture(private, path, packet, permission):
    config = replace(p.Configuration(**packet['configuration']), account_revision=packet['quiz07_settlement_reference']['sha256'])
    packet['configuration'] = asdict(config)
    packet['configuration_sha256'] = config.fingerprint
    packet['estimated_count']['configuration_sha256'] = config.fingerprint
    review = pilot.h.referenced_json(private, packet['implementation_review'])
    review['prepared_fields_sha256'] = pilot.review_binding(packet)
    rewrite_ref(private, packet['implementation_review'], review)
    path.write_bytes(p.canonical(packet))
    approval = json.loads(permission.read_bytes())
    approval.update({'prepared_binding_sha256': p.digest(path.read_bytes()), 'configuration_sha256': replace(config, enabled=True).fingerprint})
    permission.write_bytes(p.canonical(approval))


@pytest.mark.parametrize('change', ['purpose', 'cap', 'function', 'quality-acceptance', 'quality-count', 'authority-waiver', 'authority-call', 'unsettled07', 'missing-permission'])
def test_cards08_rebound_gates_never_load_credentials_or_send(tmp_path, monkeypatch, change):
    root, private, material, path, packet, permission = flashcard08_chain(tmp_path, monkeypatch)
    loaded = []
    monkeypatch.setattr(pilot, 'service_from_env_file', lambda: loaded.append(True))
    if change.startswith('quality-'):
        ref = packet['quiz07_agent_review_reference']; value = pilot.h.referenced_json(private, ref)
        value['owner_acceptance' if change == 'quality-acceptance' else 'whole_items_needing_clarification'] = True if change == 'quality-acceptance' else 0
        rewrite_ref(private, ref, value)
    elif change.startswith('authority-'):
        ref = packet['flashcards_owner_authority_reference']; value = pilot.h.referenced_json(private, ref)
        value['quiz_quality_findings_waived' if change == 'authority-waiver' else 'max_new_calls'] = True if change == 'authority-waiver' else 2
        rewrite_ref(private, ref, value)
    elif change == 'unsettled07':
        settled_ref = packet['quiz07_settlement_reference']; value = pilot.h.referenced_json(private, settled_ref)
        transport = pilot.h.referenced_json(private, value['transport_reference'])
        transport['actual_nanodollars'] = None
        rewrite_ref(private, value['transport_reference'], transport)
        rewrite_ref(private, settled_ref, value)
    elif change == 'missing-permission':
        permission.unlink()
        assert pilot.main(['--packet', str(path), '--material', str(material), '--live-approved', '--execution-approval', str(permission)]) == 1
        assert not loaded and not (private / 'api-call-08.claim').exists()
        return
    else:
        packet[{'purpose': 'purpose', 'cap': 'total_api_calls', 'function': 'function'}[change]] = 'changed'
    refresh_cards_fixture(private, path, packet, permission)
    assert pilot.main(['--packet', str(path), '--material', str(material), '--live-approved', '--execution-approval', str(permission)]) == 1
    assert not loaded and not (private / 'api-call-08.claim').exists()


@pytest.mark.parametrize('change', ['claim-body', 'claim-schema', 'claim-config', 'claim-packet', 'packet-body', 'packet-schema', 'packet-config'])
def test_cards08_rebound_quiz07_lineage_failures_are_rejected(tmp_path, monkeypatch, change):
    root, private, material, path, packet, permission = flashcard08_chain(tmp_path, monkeypatch)
    loaded = []
    monkeypatch.setattr(pilot, 'service_from_env_file', lambda: loaded.append(True))
    claim = pilot.h.referenced_json(private, {'path': 'api-call-07.claim', 'sha256': packet['prior_claims']['api-call-07.claim']})
    if change.startswith('packet-'):
        previous_ref = packet['quiz07_packet_reference']
        previous = pilot.h.referenced_json(private, previous_ref)
        if change == 'packet-body': previous['request_reference']['sha256'] = 'changed'
        elif change == 'packet-schema': previous['schema_sha256'] = 'changed'
        else: previous['configuration']['account_revision'] = 'changed'
        rewrite_ref(private, previous_ref, previous)
        claim['approval_sha256'] = previous_ref['sha256']
    else:
        field = {'claim-body': 'body_sha256', 'claim-schema': 'schema_sha256', 'claim-config': 'configuration_sha256', 'claim-packet': 'approval_sha256'}[change]
        claim[field] = 'changed'
    (private / 'api-call-07.claim').write_bytes(p.canonical(claim))
    packet['prior_claims']['api-call-07.claim'] = p.digest((private / 'api-call-07.claim').read_bytes())
    settled_ref = packet['quiz07_settlement_reference']
    settled = pilot.h.referenced_json(private, settled_ref)
    settled['claim_sha256'] = packet['prior_claims']['api-call-07.claim']
    rewrite_ref(private, settled_ref, settled)
    refresh_cards_fixture(private, path, packet, permission)
    with pytest.raises(pilot.PilotBlocked, match='cards-predecessor|predecessor'):
        pilot.flashcard_accounting(packet, private)
    assert pilot.main(['--packet', str(path), '--material', str(material), '--live-approved', '--execution-approval', str(permission)]) == 1
    assert not loaded and not (private / 'api-call-08.claim').exists()


@pytest.mark.parametrize('change', ['known', 'held', 'extra-ledger'])
def test_cards08_rebound_actual_ledger_changes_block_before_loader(tmp_path, monkeypatch, change):
    root, private, material, path, packet, permission = flashcard08_chain(tmp_path, monkeypatch)
    loaded = []
    monkeypatch.setattr(pilot, 'service_from_env_file', lambda: loaded.append(True))
    ledger = private / 'numeric/budget.json'
    state = json.loads(ledger.read_bytes())
    if change == 'extra-ledger':
        other = private / 'another-ledger'; other.mkdir(mode=0o700)
        write(other, 'budget.json', state)
    else:
        if change == 'known': state['known'] += 1
        else: state['held'] = [350_000_000]
        ledger.write_bytes(p.canonical(state))
    packet['ledger_inventory'] = pilot.h.inventory(root)
    refresh_cards_fixture(private, path, packet, permission)
    assert pilot.main(['--packet', str(path), '--material', str(material), '--live-approved', '--execution-approval', str(permission)]) == 1
    assert not loaded and not (private / 'api-call-08.claim').exists()


@pytest.mark.parametrize('change', ['detail', 'original-instruction'])
def test_cards08_quality_detail_and_original_instruction_are_bound(tmp_path, monkeypatch, change):
    root, private, material, path, packet, permission = flashcard08_chain(tmp_path, monkeypatch)
    loaded = []
    monkeypatch.setattr(pilot, 'service_from_env_file', lambda: loaded.append(True))
    if change == 'detail':
        ref = packet['quiz07_agent_review_detail_reference']
        rewrite_ref(private, ref, {'findings': [], 'scope': 'changed original assessment'})
    else:
        ref = packet['flashcards_owner_authority_reference']
        value = pilot.h.referenced_json(private, ref)
        original = pilot.h.referenced_json(private, value['original_instruction_reference'])
        original['statement'] = 'A different request'
        rewrite_ref(private, value['original_instruction_reference'], original)
        rewrite_ref(private, ref, value)
    refresh_cards_fixture(private, path, packet, permission)
    assert pilot.main(['--packet', str(path), '--material', str(material), '--live-approved', '--execution-approval', str(permission)]) == 1
    assert not loaded and not (private / 'api-call-08.claim').exists()
