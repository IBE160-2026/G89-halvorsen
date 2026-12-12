"""Synthetic pilot matrix only. No credentials, original material or outbound IO."""
import asyncio
from dataclasses import replace
import importlib.util
import json
from pathlib import Path

import httpx2 as httpx
import pytest

from backend.app import preflight as p
from backend.tests.test_generation import setup, candidate, envelope, response, no_network
from backend.tests.test_preflight import configuration, evidence, plan, source

PATH = Path(__file__).resolve().parents[2] / 'evaluation/epic-4/run_t1_pilot.py'
spec = importlib.util.spec_from_file_location('t1_pilot', PATH)
pilot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pilot)


def estimate(request, config=None):
    config = config or configuration()
    facts = tuple((name, 'confirmed', p.PILOT_ESTIMATE_METHOD if name == 'count-method' else 'fixture')
                  for name in sorted(p.FACTS))
    return pilot.estimated_evidence(request, config, facts, {'known': 0, 'held': []})


def test_explicit_estimate_and_model_capacity_envelope():
    request = plan()
    proof = estimate(request)
    assert proof.count.semantics == 'estimated'
    assert proof.count.input_tokens == 8 * len(request.body) + 65536
    assert proof.count.approval_revision == pilot.APPROVAL_SHA256
    assert p.check(request, configuration(), proof, now=1).bound == 335_052_800
    assert 3 * p.CONDITIONAL_SEED < 1_500_000_000
    assert proof.count.input_tokens + 8192 <= 1048576


@pytest.mark.parametrize('change', [
    {'input_tokens': 1}, {'input_limit': 250001}, {'context_limit': 1048577},
    {'approval_revision': 'other'}, {'method_revision': 'exact-tokenizer'},
    {'reasoning_tokens': 1}, {'reasoning_semantics': 'separate'},
    {'semantics': 'exact'},
])
def test_estimate_is_hash_method_approval_and_semantics_bound(change):
    request = plan()
    proof = estimate(request)
    changed = replace(proof, count=replace(proof.count, **change))
    assert p.check(request, configuration(), changed, now=1).code == 'context-limit'


def test_oversized_estimate_never_admitted_or_trimmed():
    scope = source('x' * 30000)
    request = plan(scope)
    assert len(scope.pages[0].text) == 30000
    assert p.check(request, configuration(), estimate(request), now=1).code == 'context-limit'


@pytest.mark.parametrize('provider', [None, {'only': ['google-vertex/global']},
    {'only': ['google-vertex/global'], 'allow_fallbacks': False, 'require_parameters': True,
     'max_price': {'prompt': 0.31, 'completion': 2.5, 'request': 0}},
    {'only': ['google-vertex/global'], 'allow_fallbacks': False, 'require_parameters': True,
     'max_price': {'prompt': 0.3, 'completion': 2.5, 'request': 1}},
])
def test_provider_price_filters_are_required_even_with_matching_proof(provider):
    request = plan()
    body = json.loads(request.body)
    body['provider'] = provider
    request = replace(request, body=p.canonical(body))
    assert p.check(request, configuration(), estimate(request), now=1).code == 'setup-required'


def test_default_cli_never_loads_private_authority_or_credentials(monkeypatch, capsys):
    def forbidden(*args, **kwargs):
        raise AssertionError('Private authority/credential access forbidden')
    monkeypatch.setattr(pilot, 'load_authority', forbidden)
    monkeypatch.setattr(pilot, 'service_from_env_file', forbidden)
    assert pilot.main([]) == 0
    assert json.loads(capsys.readouterr().out)['live_enabled'] is False


def test_changed_approval_never_uses_credentials(tmp_path, monkeypatch):
    path = tmp_path / 'authority.json'
    path.write_text('{}')
    path.chmod(0o600)
    def forbidden(*args, **kwargs):
        raise AssertionError('Credential access forbidden')
    monkeypatch.setattr(pilot, 'service_from_env_file', forbidden)
    with pytest.raises(pilot.PilotBlocked, match='approval'):
        pilot.load_authority(path, private=tmp_path)


async def reviewed(*args, **kwargs):
    return None


def test_serial_three_claims_artifacts_and_no_replay_across_restart(tmp_path):
    sent, reviews = [], []
    def handler(request):
        function = json.loads(request.content)['response_format']['json_schema']['name']
        # Exclusive claims must already be durable when the first transport runs.
        assert (tmp_path / f'api-call-0{len(sent)+2}.claim').is_file()
        sent.append(function)
        return response(envelope(candidate(function)))
    async def review(directory, run_id, function, artifact_hash, **kwargs):
        assert len(sent) == len(reviews) + 1
        artifact = directory / f'{run_id}-{function}-result.json'
        assert p.digest(artifact.read_bytes()) == artifact_hash
        reviews.append(function)
    async def scenario():
        for run in ('first', 'restarted'):
            store, reg, workspace, budget = await setup(tmp_path, handler)
            service = store._generation_service
            service.evidence = lambda request: estimate(request)
            service.adapter = pilot.ClaimedAdapter(service.adapter, tmp_path, pilot.APPROVAL_SHA256, run)
            try:
                if run == 'first':
                    result = await pilot.run_session(store, reg, workspace, tmp_path, run, reviewer=review)
                    assert result['generation_calls'] == 3
                    assert budget.snapshot == {'version': 1, 'known': 3_000_000, 'held': []}
                else:
                    with pytest.raises(pilot.PilotBlocked, match='generation-rejected'):
                        await pilot.run_session(store, reg, workspace, tmp_path, run, reviewer=review)
            finally:
                await store.shutdown()
                budget.close()
    # The shared fixture initializer cannot reset a ledger on restart; reopen it.
    original_setup = setup
    async def restart_setup(*args, **kwargs):
        if (tmp_path / 'numeric/budget.json').exists():
            from backend.app.budget import Budget
            kwargs['budget'] = Budget(tmp_path / 'numeric')
        return await original_setup(*args, **kwargs)
    globals()['setup'], previous = restart_setup, setup
    try:
        asyncio.run(scenario())
    finally:
        globals()['setup'] = previous
    assert sent == reviews == ['summary', 'quiz', 'flashcards']
    assert len(list(tmp_path.glob('api-call-0*.claim'))) == 3


@pytest.mark.parametrize('failure', ['invalid-source', 'missing-cost', 'invalid-cost', 'over-reserve', 'timeout', 'review'])
def test_stop_after_first_failure_and_hold_uncertain_billing(tmp_path, failure):
    sent = []
    def handler(request):
        sent.append(True)
        if failure == 'timeout':
            raise httpx.ReadTimeout('synthetic private diagnostic')
        value = candidate()
        if failure == 'invalid-source':
            value['blocks'][1]['references'][0]['excerpt'] = 'Unsupported quotation'
        cost = {'missing-cost': None, 'invalid-cost': 'NaN', 'over-reserve': '0.36'}.get(failure, '0.001')
        return response(envelope(value, cost))
    async def review(*args, **kwargs):
        if failure == 'review':
            raise pilot.PilotBlocked('rubric-review')
    async def scenario():
        store, reg, workspace, budget = await setup(tmp_path, handler)
        service = store._generation_service
        service.evidence = lambda request: estimate(request)
        service.adapter = pilot.ClaimedAdapter(service.adapter, tmp_path, pilot.APPROVAL_SHA256, 'failure')
        try:
            with pytest.raises(pilot.PilotBlocked):
                await pilot.run_session(store, reg, workspace, tmp_path, 'failure', reviewer=review)
            assert len(sent) == 1
            assert workspace.quiz is workspace.flashcards is None
            assert bool(budget.snapshot['held']) == (failure in ('missing-cost', 'invalid-cost', 'over-reserve', 'timeout'))
            assert (tmp_path / 'failure-summary-transport.json').is_file()
            assert (tmp_path / 'failure-summary-result.json').is_file()
            assert len(list(tmp_path.glob('api-call-0*.claim'))) == 1
        finally:
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())


@pytest.mark.parametrize('failure', ['oversize', 'price', 'evidence', 'configuration'])
def test_failed_generation_gates_have_zero_sends_and_zero_claims(tmp_path, failure):
    sent = []
    async def scenario():
        store, reg, workspace, budget = await setup(tmp_path, lambda request: sent.append(True))
        service = store._generation_service
        def proof(request):
            result = estimate(request)
            if failure == 'oversize': result = replace(result, count=replace(result.count, input_tokens=250001))
            if failure == 'price': result = replace(result, input_rate=300_000_001)
            if failure == 'evidence': result = replace(result, facts=())
            return result
        service.evidence = proof
        if failure == 'configuration': service.configuration = p.Configuration()
        service.adapter = pilot.ClaimedAdapter(service.adapter, tmp_path, pilot.APPROVAL_SHA256, 'gates')
        try:
            with pytest.raises(pilot.PilotBlocked):
                await pilot.run_session(store, reg, workspace, tmp_path, 'gates', reviewer=reviewed)
            assert not sent and not list(tmp_path.glob('api-call-*.claim'))
            assert budget.snapshot['held'] == []
        finally:
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())


@pytest.mark.parametrize('tamper', ['missing', 'hash', 'source', 'run', 'rubric', 'fail', 'claims'])
def test_private_assessment_is_bound_and_fails_closed(tmp_path, tamper):
    async def scenario():
        if tamper != 'missing':
            review = {'run_id': 'run', 'function': 'summary', 'artifact_sha256': 'a' * 64,
                'source_sha256': pilot.MATERIAL_SHA256, 'rubric_sha256': p.digest(pilot.RUBRIC.read_bytes()),
                'status': 'pass', 'reviewer': 'offline-fixture', 'unresolved': [],
                'claim_judgments': [{'claim': 'Synthetic claim', 'status': 'supported', 'physical_pages': [1], 'source_basis': 'Synthetic basis'}],
                'coverage': {'covered': ['T1-P01', 'T1-P02', 'T1-P03', 'T1-P04', 'T1-P05'], 'missing': []}}
            key = {'hash': 'artifact_sha256', 'source': 'source_sha256', 'run': 'run_id', 'rubric': 'rubric_sha256', 'fail': 'status', 'claims': 'claim_judgments'}[tamper]
            review[key] = [] if tamper == 'claims' else 'wrong'
            pilot.record(tmp_path, 'run-summary-assessment.json', review)
        with pytest.raises(pilot.PilotBlocked):
            await pilot.wait_assessment(tmp_path, 'run', 'summary', 'a' * 64, timeout=0.01)
    asyncio.run(scenario())


def test_only_frozen_owner_intent_binds_approval():
    raw = pilot.APPROVAL.read_bytes()
    assert pilot.approval_digest(raw) == pilot.APPROVAL_SHA256
    mutable = raw.replace(b"status: 'in-progress'", b"status: 'in-review'") + b"\n## Review notes\nVerified offline.\n"
    assert pilot.approval_digest(mutable) == pilot.APPROVAL_SHA256
    changed = raw.replace(b'raises the pilot ceiling to US$1.50', b'raises the pilot ceiling to US$9.00')
    assert pilot.approval_digest(changed) != pilot.APPROVAL_SHA256


def synthetic_authority(tmp_path, monkeypatch):
    """Complete independently referenced owned fixture; no original source/key."""
    root = tmp_path / 'project'
    root.mkdir(mode=0o700)
    private = root / 'private'
    private.mkdir(mode=0o700)
    (root / 'backend/app').mkdir(parents=True)
    for name in ('pyproject.toml', 'uv.lock'):
        (root / name).write_bytes((pilot.ROOT / name).read_bytes())
    env = root / '.env'
    env.write_text('SYNTHETIC_ONLY=no-real-credential\n')
    env.chmod(0o600)
    pilot.record(private, 'api-call-01.claim', {'synthetic': True})
    def ref(name, value):
        return {'path': name, 'sha256': pilot.record(private, name, value)}
    account = {'call_number': 1, 'status': 'completed', 'generation_calls': 0, 'usage': 0,
        'limit': 5, 'limit_remaining': 5, 'lifetime_no_reset_cap_verified': True}
    ref('account-check-sanitised.json', account)
    ref('owner-policy-confirmation.json', {'project_key_dedicated': True, 'generation_calls': 0, 'calls_already_used': 1})
    mapping = {'source_sha256': pilot.MATERIAL_SHA256, 'brief_core_ids': ['P01','P02','P03','P04','P05'],
        'points': [{'point_id': f'P0{i}', 'expected_meaning': 'Synthetic expectation', 'support': []} for i in range(1,6)]}
    map_ref = ref('reviewed-map.json', mapping)
    pilot_map = {'status': 'reviewed', 'reference': map_ref,
                 'review_reference': ref('map-review.json', {'reviewed': True})}
    facts = {name: {'status': 'confirmed', 'reference': ref(f'fact-{name}.json', {'synthetic_fact': name})} for name in sorted(p.FACTS)}
    manifest = {'approval_sha256': pilot.APPROVAL_SHA256, 'material_sha256': pilot.MATERIAL_SHA256,
        'pilot_ceiling_nanodollars': 1_500_000_000, 'billing_dimensions': ['prompt','completion','request'],
        'facts': facts, 'implementation_review': {'status': 'pass', 'reference': ref('review.json', {'synthetic': True})},
        'implementation_hashes': {},
        'credential_continuity': pilot.credential_metadata(env), 'pilot_map': pilot_map,
        'reconciliation': {'known': 0, 'held': [], 'inventory': {}, 'reference': ref('reconcile.json', {'observed': 'synthetic-zero'})}}
    manifest['implementation_hashes'] = {'evaluation/epic-4/run_t1_pilot.py': p.digest(PATH.read_bytes()),
        'evaluation/epic-4/protocol.md': p.digest(pilot.RUBRIC.read_bytes()),
        **{name: p.digest((root / name).read_bytes()) for name in ('pyproject.toml','uv.lock')}}
    authority = private / 'authority.json'
    pilot.record(private, 'authority.json', manifest)
    return root, private, authority, manifest


@pytest.mark.parametrize('change', ['none', 'reference', 'code', 'lock', 'account', 'ledger', 'metadata'])
def test_complete_authority_success_and_integrity_gates(tmp_path, monkeypatch, change):
    root, private, authority, manifest = synthetic_authority(tmp_path, monkeypatch)
    if change == 'reference': (private / 'fact-service.json').write_text('{}')
    if change == 'code': (root / 'backend/app/changed.py').write_text('# changed\n')
    if change == 'lock': (root / 'uv.lock').write_text('changed')
    if change == 'account':
        account = json.loads((private / 'account-check-sanitised.json').read_bytes()); account['usage'] = 1
        (private / 'account-check-sanitised.json').write_text(json.dumps(account))
    if change == 'ledger':
        state = root / 'budget.json'; state.write_text('{"version":1,"known":1,"held":[]}'); state.chmod(0o600)
    if change == 'metadata':
        (root / '.env').write_text('SYNTHETIC_ONLY=changed\n')
    if change == 'none':
        value, authority_hash, config, facts = pilot.load_authority(authority, root=root, private=private)
        assert value['pilot_map']['reference']['sha256'] == manifest['pilot_map']['reference']['sha256']
        assert authority_hash == p.digest(authority.read_bytes()) and config.enabled
        assert {item[0] for item in facts} == p.FACTS
    else:
        with pytest.raises(pilot.PilotBlocked):
            pilot.load_authority(authority, root=root, private=private)


def assessment_fixture(tmp_path, function='summary', units=None):
    mapping = {'brief_core_ids': ['P01','P02','P03','P04','P05']}
    mapped = {'reference': {'path': 'map.json', 'sha256': pilot.record(tmp_path, 'map.json', mapping)}}
    units = units or ['summary:block:0', 'summary:block:1']
    value = {'run_id': 'run', 'function': function, 'artifact_sha256': 'a'*64,
        'source_sha256': pilot.MATERIAL_SHA256, 'rubric_sha256': p.digest(pilot.RUBRIC.read_bytes()),
        'pilot_map_sha256': mapped['reference']['sha256'], 'status': 'pass', 'reviewer': 'synthetic-reviewer', 'unresolved': [],
        'claim_judgments': [{'unit_id': unit, 'claim': 'Whole synthetic unit', 'status': 'supported', 'physical_pages': [1], 'source_basis': 'Synthetic basis'} for unit in units],
        'coverage': {'covered': mapping['brief_core_ids'], 'missing': []},
        'quality_judgments': {name: {'status': 'pass', 'basis': 'Synthetic reviewed basis'} for name in ('language','readability','organisation','relevance','repetition','detail','omissions')}}
    return value, mapped, units


@pytest.mark.parametrize('function', ['summary','quiz','flashcards'])
def test_assessment_success_covers_all_units_and_snapshot_is_immutable(tmp_path, function):
    value, mapped, units = assessment_fixture(tmp_path, function)
    raw = (json.dumps(value, indent=2) + '\n').encode()
    pilot.record_raw(tmp_path, f'run-{function}-assessment.json', raw)
    accepted_hash = asyncio.run(pilot.wait_assessment(tmp_path, 'run', function, 'a'*64,
        expected_units=units, pilot_map=mapped))
    snapshot = tmp_path / f'run-{function}-assessment-accepted.json'
    assert snapshot.read_bytes() == raw and accepted_hash == p.digest(raw)
    (tmp_path / f'run-{function}-assessment.json').write_text('{}')
    assert snapshot.read_bytes() == raw


@pytest.mark.parametrize('change', ['one-unit','missing-quality','wrong-core','changed-map'])
def test_assessment_rejects_incomplete_review(tmp_path, change):
    value, mapped, units = assessment_fixture(tmp_path)
    if change == 'one-unit': value['claim_judgments'].pop()
    if change == 'missing-quality': del value['quality_judgments']['omissions']
    if change == 'wrong-core': value['coverage']['covered'] = ['T1-P01']
    if change == 'changed-map': (tmp_path / 'map.json').write_text('{}')
    pilot.record(tmp_path, 'run-summary-assessment.json', value)
    with pytest.raises(pilot.PilotBlocked):
        asyncio.run(pilot.wait_assessment(tmp_path, 'run', 'summary', 'a'*64, expected_units=units, pilot_map=mapped))


def test_decimal_candidate_retained_and_validator_still_rejects(tmp_path):
    # Build content with an actual JSON number, preserving strict_json Decimal.
    content = json.dumps(candidate()).replace('"detail": "brief"', '"detail": 0.125')
    raw = json.dumps({'usage': {'cost': '0.001'}, 'choices': [{'finish_reason':'stop','message':{'content':content}}]}).encode()
    async def scenario():
        store, reg, workspace, budget = await setup(tmp_path, lambda _: httpx.Response(200, stream=httpx.ByteStream(raw)))
        service = store._generation_service
        service.evidence = lambda request: estimate(request)
        service.adapter = pilot.ClaimedAdapter(service.adapter, tmp_path, pilot.APPROVAL_SHA256, 'numeric')
        try:
            with pytest.raises(pilot.PilotBlocked, match='generation-rejected'):
                await pilot.run_session(store, reg, workspace, tmp_path, 'numeric', reviewer=reviewed)
            retained = json.loads((tmp_path / 'numeric-summary-transport.json').read_bytes())
            assert '["decimal", "0.125"]' in json.dumps(retained)
            assert workspace.attempt.code == 'invalid-result' and not budget.snapshot['held']
        finally:
            await store.shutdown(); budget.close()
    asyncio.run(scenario())


@pytest.mark.parametrize('failure', ['none', 'prebuild', 'key-change', 'root-ledger'])
def test_real_synthetic_pdf_composition_prebuilds_all_before_loader(tmp_path, monkeypatch, failure):
    import io
    from pypdf import PdfReader, PdfWriter
    from backend.tests.test_preparation_sessions import owned_pdf
    from backend.app.generation import Service, HTTPXAdapter
    writer, stream = PdfWriter(), io.BytesIO()
    page = PdfReader(io.BytesIO(owned_pdf())).pages[0]
    for _ in range(6): writer.add_page(page)
    writer.write(stream)
    raw = stream.getvalue()
    monkeypatch.setattr(pilot, 'MATERIAL_SHA256', p.digest(raw))
    root, private, authority, manifest = synthetic_authority(tmp_path, monkeypatch)
    if failure == 'root-ledger':
        from backend.app.budget import Budget
        with Budget(root, initial_known=0, initial_held=[], verified=True): pass
        manifest['reconciliation']['inventory'] = pilot.inventory(root)
        authority.write_bytes(p.canonical(manifest))
    material = private / 'T1-live-pilot.pdf'; material.write_bytes(raw); material.chmod(0o600)
    value, authority_hash, config, facts = pilot.load_authority(authority, root=root, private=private, material=material)
    monkeypatch.setattr(pilot, 'ROOT', root)
    calls, loaders = [], []
    def handler(request):
        function = json.loads(request.content)['response_format']['json_schema']['name']
        calls.append(function)
        return response(envelope(candidate(function, refs=[{'physicalPage':1,'excerpt':'Owned useful text.'}])))
    def loader():
        loaders.append(True)
        if failure == 'key-change': (root / '.env').write_text('SYNTHETIC_ONLY=changed-during-load')
        return Service(adapter=HTTPXAdapter(httpx.MockTransport(handler)))
    monkeypatch.setattr(pilot, 'service_from_env_file', loader)
    original_check = pilot.p.check
    if failure == 'prebuild':
        monkeypatch.setattr(pilot.p, 'check', lambda plan, *args, **kwargs: p.Outcome('context-limit') if plan.function == 'flashcards' else original_check(plan,*args,**kwargs))
    async def review(directory, run_id, function, artifact_hash, *, expected_units, pilot_map, **kwargs):
        # Trusted synthetic judgments stand in for the private human/agent rubric.
        return pilot.record(directory, f'{run_id}-{function}-synthetic-assessment.json', {'units': expected_units, 'artifact':artifact_hash})
    monkeypatch.setattr(pilot, 'wait_assessment', review)
    async def scenario():
        if failure == 'prebuild':
            with pytest.raises(pilot.PilotBlocked, match='preflight'):
                await pilot.compose(material, private, value, replace(config, synthetic=True), facts, authority_hash, live=True)
            assert loaders == [] and calls == [] and not pilot.generation_claims(private)
        elif failure == 'key-change':
            with pytest.raises(pilot.PilotBlocked, match='credential-continuity'):
                await pilot.compose(material, private, value, replace(config, synthetic=True), facts, authority_hash, live=True)
            assert loaders == [True] and calls == [] and not pilot.generation_claims(private)
        else:
            result = await pilot.compose(material, private, value, replace(config, synthetic=True), facts, authority_hash, live=True)
            assert loaders == [True] and calls == ['summary','quiz','flashcards']
            assert len(result['assessment_snapshot_sha256']) == 3
    asyncio.run(scenario())


@pytest.mark.parametrize('change', ['after-claim', 'inode', 'permissions'])
def test_credential_continuity_rejects_metadata_changes_without_reading_key(tmp_path, change):
    env, claim = tmp_path / '.env', tmp_path / 'api-call-01.claim'
    env.write_text('SYNTHETIC_ONLY=value'); env.chmod(0o600)
    pilot.record(tmp_path, claim.name, {'success': True})
    identity = pilot.credential_metadata(env)
    assert pilot.credential_continuity(env, claim, identity) == identity
    if change == 'after-claim':
        env.write_text('SYNTHETIC_ONLY=changed')
        identity = pilot.credential_metadata(env)
    if change == 'inode':
        replacement = tmp_path / 'replacement'; replacement.write_text('SYNTHETIC_ONLY=value'); replacement.chmod(0o600)
        replacement.replace(env)
    if change == 'permissions': env.chmod(0o644)
    with pytest.raises(pilot.PilotBlocked): pilot.credential_continuity(env, claim, identity)


def test_runtime_version_mismatch_rejected_offline(monkeypatch):
    original = pilot.importlib.metadata.version
    monkeypatch.setattr(pilot.importlib.metadata, 'version', lambda name: '0.0.0' if name == 'packaging' else original(name))
    with pytest.raises(pilot.PilotBlocked, match='runtime-lock'):
        pilot.verify_runtime(pilot.ROOT)
