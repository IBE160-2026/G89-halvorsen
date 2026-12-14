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


def refresh_retry_review(private, packet):
    """Owned synthetic review record; never used for real implementation review."""
    value = {'status':'pass','scope':'single-summary-retry','reviewer':'owned-synthetic-reviewer',
        'implementation_hashes':packet['implementation_hashes'],'material_sha256':pilot.MATERIAL_SHA256,
        'body_sha256':packet['request_reference']['sha256'],'schema_sha256':packet['schema_sha256'],
        'configuration_sha256':packet['configuration_sha256']}
    name = f'synthetic-review-{len(list(private.glob("synthetic-review-*.json")))}.json'
    packet['implementation_review'] = {'status':'pass','reference':{'path':name,'sha256':pilot.record(private,name,value)}}


def call04_authority(tmp_path, monkeypatch):
    from backend.app.budget import Budget
    root, private, authority, manifest = synthetic_authority(tmp_path, monkeypatch)
    (root / 'evaluation/epic-4').mkdir(parents=True)
    for name in ('run_t1_pilot.py', 'protocol.md'):
        (root / 'evaluation/epic-4' / name).write_bytes((pilot.ROOT / 'evaluation/epic-4' / name).read_bytes())
    material = private / 'T1-live-pilot.pdf'
    import io
    from pypdf import PdfReader, PdfWriter
    from backend.tests.test_preparation_sessions import owned_pdf
    from backend.app.pdf_ipc import PdfResult, PhysicalPage
    from backend.app.source_policy import assess_source
    writer, output = PdfWriter(), io.BytesIO()
    page = PdfReader(io.BytesIO(owned_pdf())).pages[0]
    for _ in range(6): writer.add_page(page)
    writer.write(output)
    material.write_bytes(output.getvalue()); material.chmod(0o600)
    scope = asyncio.run(assess_source(PdfResult('a'*43, 'b'*43,
        tuple(PhysicalPage(i+1, page.extract_text()) for i in range(6))))).scope
    monkeypatch.setattr(pilot, 'MATERIAL_SHA256', p.digest(material.read_bytes()))
    manifest['material_sha256'] = pilot.MATERIAL_SHA256
    map_path = private / manifest['pilot_map']['reference']['path']
    mapped = json.loads(map_path.read_bytes()); mapped['source_sha256'] = pilot.MATERIAL_SHA256
    map_path.write_bytes(p.canonical(mapped)); manifest['pilot_map']['reference']['sha256'] = p.digest(map_path.read_bytes())
    authority.write_bytes(p.canonical(manifest))
    pilot.record(private, 'api-call-02.claim', {'failed_synthetic_call': True})
    pilot.record(private, 'api-call-03.claim', {'failed_synthetic_call': True})
    directory = private / 'numeric'; directory.mkdir(mode=0o700)
    with Budget(directory, initial_known=0, initial_held=[], verified=True): pass
    claims = {f'api-call-0{i}.claim': p.digest((private / f'api-call-0{i}.claim').read_bytes()) for i in (1,2,3)}
    before_raw = p.canonical({'version':1,'known':0,'held':[350000000]})
    before = {'path':'audit-before-ledger.json','sha256':pilot.record_raw(private,'audit-before-ledger.json',before_raw)}
    intent = {'status':'operator-reconciliation-intent','basis':'Owned report','source':'Owned Activity',
        'activity_period':'After call03','reconciled_call_number':3,'scope':'Owned project','total_spend_usd':'0.00','requests':0,'token_volume':0,'balance_usd':'5.00',
        'before_sha256':before['sha256'],'before_state':json.loads(before_raw),'claims':claims,
        'requested_after':{'version':1,'known':0,'held':[]},'not_assumed_from_http_status':True,
        'provider_usage_cost_in_failed_response':None,'future_calls_authorized':False}
    intent_ref = {'path':'audit-intent.json','sha256':pilot.record(private,'audit-intent.json',intent)}
    complete = {'status':'manually-reconciled','intent_sha256':intent_ref['sha256'],'before_sha256':before['sha256'],
        'after_sha256':next(iter(pilot.inventory(root).values())),'after_state':intent['requested_after'],
        'claims_unchanged':True,'new_calls':0,'future_calls_authorized':False}
    rec = {'path':'audit-complete.json','sha256':pilot.record(private,'audit-complete.json',complete)}
    schema = plan().schema_sha256
    config = replace(configuration(), enabled=False, synthetic=False, account_revision=rec['sha256'],
        revision=pilot.APPROVAL_SHA256, parameter_revision=schema,
        policy_revision=p.digest((private / 'owner-policy-confirmation.json').read_bytes()))
    request = p.build(scope, 'summary', 'nb', 'brief', config, admitted_at=0, deadline=120)
    packet = {'status': 'prepared-not-execution-authorised', 'execution_authorized': False,
        'next_call_number': 4, 'max_new_calls': 1, 'calls_used_before': 3, 'calls_remaining_before': 1,
        'function': 'summary', 'language': 'nb', 'detail': 'brief', 'material_sha256': pilot.MATERIAL_SHA256,
        'pilot_ceiling_nanodollars': 1_500_000_000, 'reservation_nanodollars': 350_000_000,
        'no_automatic_retries': True, 'configuration': config.__dict__, 'configuration_sha256': config.fingerprint,
        'schema_sha256': request.schema_sha256, 'estimated_count': pilot.asdict(p.estimated_count(request, config, pilot.APPROVAL_SHA256)),
        'conservative_bound_nanodollars': 335_052_800,
        'request_reference': {'path': 'request.json', 'sha256': pilot.record_raw(private, 'request.json', request.body)},
        'retained_source_reference': {'path': 'source.json', 'sha256': pilot.record(private, 'source.json', pilot.source_snapshot(scope))},
        'previous_authority_reference': {'path': authority.name, 'sha256': p.digest(authority.read_bytes())},
        'implementation_review': manifest['implementation_review'], 'implementation_hashes': pilot.implementation_hashes(root),
        'credential_continuity': manifest['credential_continuity'], 'pilot_map': manifest['pilot_map'],
        'reconciliation_reference': rec, 'reconciliation_intent_reference': intent_ref,
        'reconciliation_before_reference': before, 'ledger_inventory': pilot.inventory(root),
        'prior_claims': {f'api-call-0{i}.claim': p.digest((private / f'api-call-0{i}.claim').read_bytes()) for i in (1,2,3)}}
    refresh_retry_review(private, packet)
    path = private / 'retry.json'; pilot.record(private, path.name, packet)
    return root, private, material, path, packet, replace(config, enabled=True), request


def retry_authority(tmp_path, monkeypatch):
    from backend.app.budget import Budget
    root, private, material, old_path, previous, enabled, request = call04_authority(tmp_path, monkeypatch)
    old_raw = old_path.read_bytes()
    previous_ref = {'path':'previous04.json','sha256':pilot.record_raw(private,'previous04.json',old_raw)}
    claim = {'call_number':4,'function':'summary','run_id':'owned04','approval_sha256':previous_ref['sha256'],
        'body_sha256':previous['request_reference']['sha256'],'schema_sha256':previous['schema_sha256'],
        'configuration_sha256':enabled.fingerprint}
    pilot.record(private,'api-call-04.claim',claim)
    ledger_name = next(iter(previous['ledger_inventory']))
    with Budget((root/ledger_name).parent) as budget: budget.reconcile(4_546_700,[],verified=True)
    receipt = {'path':'owned04-summary-transport.json','sha256':pilot.record(private,'owned04-summary-transport.json',
        {'sent':True,'actual_nanodollars':4_546_700})}
    result = {'path':'owned04-summary-result.json','sha256':pilot.record(private,'owned04-summary-result.json',
        {'run_id':'owned04','function':'summary','accounting':{'version':1,'known':4_546_700,'held':[]}})}
    settlement = {'status':'provider-settled','call_number':4,'claim_sha256':p.digest((private/'api-call-04.claim').read_bytes()),
        'transport_reference':receipt,'result_reference':result,'ledger_inventory':pilot.inventory(root),
        'accounting':{'version':1,'known':4_546_700,'held':[]}}
    settlement_ref = {'path':'settlement04.json','sha256':pilot.record(private,'settlement04.json',settlement)}
    limit_ref = {'path':'six-call-limit.json','sha256':pilot.record(private,'six-call-limit.json',{
        'owner':'Owned synthetic owner','total_api_calls':6,'next_call_number':5,'max_new_calls':1,
        'execution_authorized':False,'material_sha256':pilot.MATERIAL_SHA256,'pilot_ceiling_nanodollars':1_500_000_000})}
    packet = json.loads(old_raw)
    config = replace(enabled,enabled=False,account_revision=settlement_ref['sha256'])
    request = replace(request,configuration_sha256=config.fingerprint)
    packet.update(next_call_number=5,calls_used_before=4,calls_remaining_before=2,total_api_calls=6,
        previous_retry_reference=previous_ref,settlement_reference=settlement_ref,call_limit_reference=limit_ref,
        configuration=config.__dict__,configuration_sha256=config.fingerprint,
        estimated_count=pilot.asdict(p.estimated_count(request,config,pilot.APPROVAL_SHA256)),
        ledger_inventory=pilot.inventory(root),prior_claims={f'api-call-0{i}.claim':p.digest((private/f'api-call-0{i}.claim').read_bytes()) for i in (1,2,3,4)})
    refresh_retry_review(private,packet)
    path=private/'retry05.json';pilot.record(private,path.name,packet)
    return root,private,material,path,packet,replace(config,enabled=True),request


@pytest.mark.parametrize('change', ['none','claim','fifth','missing03','changed03','old-packet','ledger','hold','code','previous','request','source','metadata','review','enabled'])
def test_retry_prepared_packet_is_offline_and_immutable(tmp_path, monkeypatch, change):
    root, private, material, path, packet, config, request = retry_authority(tmp_path, monkeypatch)
    monkeypatch.setattr(pilot, 'service_from_env_file', lambda: pytest.fail('loader forbidden'))
    if change == 'claim': (private / 'api-call-02.claim').write_text('{}')
    if change == 'fifth': pilot.record(private, 'api-call-05.claim', {})
    if change == 'missing03': (private / 'api-call-03.claim').unlink()
    if change == 'changed03': (private / 'api-call-03.claim').write_text('{}')
    if change == 'old-packet':
        packet.update(next_call_number=3, calls_used_before=2, calls_remaining_before=2)
        path.write_bytes(p.canonical(packet))
    if change in ('ledger','hold'):
        ledger = root / next(iter(packet['ledger_inventory']))
        ledger.write_text(json.dumps({'version':1,'known':1 if change == 'ledger' else 0,'held':[350000000] if change == 'hold' else []}))
    if change == 'code': (root / 'backend/app/changed.py').write_text('# changed')
    if change == 'previous': (private / 'authority.json').write_text('{}')
    if change == 'request': (private / 'request.json').write_text('{}')
    if change == 'source': material.write_text('Changed owned synthetic material')
    if change == 'metadata': (root / '.env').write_text('SYNTHETIC_ONLY=changed')
    if change == 'review': packet['implementation_review'] = {'status':'pending'}; path.write_bytes(p.canonical(packet))
    if change == 'enabled': packet['configuration']['enabled'] = True; path.write_bytes(p.canonical(packet))
    if change == 'none':
        value, digest, enabled, facts = pilot.load_retry_authority(path, root=root, private=private, material=material)
        assert not value['execution_authorized'] and enabled.enabled
        assert digest == p.digest(path.read_bytes()) and len(facts) == len(p.FACTS)
        pilot.check_retry_plan(replace(request, configuration_sha256=enabled.fingerprint), enabled, value)
    else:
        with pytest.raises(pilot.PilotBlocked):
            pilot.load_retry_authority(path, root=root, private=private, material=material)


def test_retry_pending_approval_fails_before_loader_and_accounting(tmp_path, monkeypatch):
    monkeypatch.setattr(pilot, 'service_from_env_file', lambda: pytest.fail('loader forbidden'))
    with pytest.raises(pilot.PilotBlocked, match='execution-approval-required'):
        asyncio.run(pilot.compose(None, tmp_path, {}, configuration(), (), 'prepared', live=True, retry_packet={}))
    assert not list(tmp_path.iterdir())


@pytest.mark.parametrize('change', ['none','body','schema','estimate','configuration'])
def test_retry_exact_request_binding(tmp_path, monkeypatch, change):
    _, _, _, _, packet, config, request = retry_authority(tmp_path, monkeypatch)
    request = replace(request, configuration_sha256=config.fingerprint)
    if change == 'body': request = replace(request, body=request.body + b' ')
    if change == 'schema': request = replace(request, schema_sha256='changed')
    if change == 'estimate': packet['estimated_count']['input_tokens'] += 1
    if change == 'configuration': config = replace(config, policy_revision='changed')
    if change == 'none': pilot.check_retry_plan(request, config, packet)
    else:
        with pytest.raises(pilot.PilotBlocked, match='prepared-request'):
            pilot.check_retry_plan(request, config, packet)


@pytest.mark.parametrize('change', ['none','pending','packet','configuration','call','scope','ack'])
def test_future_retry_approval_is_separate_and_exact(tmp_path, change):
    config = configuration()
    value = {'execution_authorized':True,'prepared_binding_sha256':'prepared','configuration_sha256':config.fingerprint,
        'call_number':5,'max_new_calls':1,'function':'summary','owner':'synthetic-owner','current_acknowledgement':True}
    if change != 'none':
        key = {'pending':'execution_authorized','packet':'prepared_binding_sha256','configuration':'configuration_sha256','call':'call_number','scope':'function','ack':'current_acknowledgement'}[change]
        value[key] = 4 if change == 'call' else False if change in ('pending','ack') else 'changed'
    path = tmp_path / 'approval.json'; pilot.record(tmp_path, path.name, value)
    if change == 'none': assert pilot.require_retry_approval(path, 'prepared', config)
    else:
        with pytest.raises(pilot.PilotBlocked, match='execution-approval-required'):
            pilot.require_retry_approval(path, 'prepared', config)


@pytest.mark.parametrize('failure', ['none','unknown-cost','timeout','existing05','rejected'])
def test_one_summary_retry_keeps_predecessors_and_never_continues(tmp_path, failure):
    calls = []
    for i in (1,2,3,4): pilot.record(tmp_path, f'api-call-0{i}.claim', {'synthetic_prior':i})
    old = {i: (tmp_path / f'api-call-0{i}.claim').read_bytes() for i in (1,2,3,4)}
    if failure == 'existing05': pilot.record(tmp_path, 'api-call-05.claim', {'crashed':True})
    def handler(request):
        assert (tmp_path / 'api-call-05.claim').is_file()
        calls.append('summary')
        if failure == 'timeout': raise httpx.ReadTimeout('owned synthetic timeout')
        value = candidate()
        if failure == 'rejected': value['blocks'][1]['references'][0]['excerpt'] = 'Unsupported quotation'
        return response(envelope(value, None if failure == 'unknown-cost' else '0.001'))
    async def scenario():
        store, reg, workspace, budget = await setup(tmp_path, handler)
        service = store._generation_service
        service.evidence = lambda request: estimate(request)
        class BoundRetry(pilot.ClaimedAdapter):
            async def dispatch(self, request, config, receipt, **kwargs):
                # Fixture binds to this actual owned source/configuration body.
                prepared = replace(config, enabled=False)
                bound = replace(request, configuration_sha256=prepared.fingerprint)
                self.retry_packet = {'request_reference':{'sha256':p.digest(request.body)}, 'schema_sha256':request.schema_sha256,
                    'estimated_count':pilot.asdict(p.estimated_count(bound, prepared, pilot.APPROVAL_SHA256))}
                return await super().dispatch(request, config, receipt, **kwargs)
        service.adapter = BoundRetry(service.adapter, tmp_path, 'explicit-synthetic-approval', 'retry', retry_packet={})
        try:
            if failure == 'none':
                result = await pilot.run_session(store, reg, workspace, tmp_path, 'retry', reviewer=reviewed, summary_only=True)
                assert result['generation_calls'] == 1 and result['remaining_call_slots'] == 1
                assert result['status'] == 'summary-only-reviewed-pilot-incomplete'
            else:
                with pytest.raises(pilot.PilotBlocked):
                    await pilot.run_session(store, reg, workspace, tmp_path, 'retry', reviewer=reviewed, summary_only=True)
            assert workspace.quiz is workspace.flashcards is None
            assert calls == ([] if failure == 'existing05' else ['summary'])
            assert bool(budget.snapshot['held']) == (failure in ('unknown-cost','timeout'))
            for i in (1,2,3,4): assert (tmp_path / f'api-call-0{i}.claim').read_bytes() == old[i]
            assert not (tmp_path / 'api-call-06.claim').exists()
        finally:
            await store.shutdown(); budget.close()
    asyncio.run(scenario())


@pytest.mark.parametrize('failure', ['none','missing-approval','changed-body','existing05','changed-ledger','retained-source'])
def test_full_owned_retry_composition_prepares_then_requires_exact_approval(tmp_path, monkeypatch, failure):
    from backend.app.generation import Service, HTTPXAdapter
    root, private, material, path, packet, config, prepared_request = retry_authority(tmp_path, monkeypatch)
    monkeypatch.setattr(pilot, 'ROOT', root)
    config = replace(config, synthetic=True)
    facts = tuple((name,'confirmed',p.PILOT_ESTIMATE_METHOD if name == 'count-method' else 'fixture') for name in sorted(p.FACTS))
    prepared = replace(config, enabled=False)
    request = replace(prepared_request, configuration_sha256=prepared.fingerprint)
    packet['configuration'] = prepared.__dict__
    packet['configuration_sha256'] = prepared.fingerprint
    packet['estimated_count'] = pilot.asdict(p.estimated_count(request,prepared,pilot.APPROVAL_SHA256))
    refresh_retry_review(private, packet)
    monkeypatch.setattr(pilot, 'service_from_env_file', lambda: pytest.fail('dry credential loading forbidden'))
    asyncio.run(pilot.check_prepared_source(material, private, packet, config, facts))
    assert not (private / 'api-call-05.claim').exists()
    if failure == 'changed-body': packet['request_reference']['sha256'] = 'wrong'
    if failure == 'retained-source':
        ref = packet['retained_source_reference']; file = private / ref['path']
        value = json.loads(file.read_bytes()); value['spans'][0]['end'] -= 1
        file.write_bytes(p.canonical(value)); ref['sha256'] = p.digest(file.read_bytes())
    path.write_bytes(p.canonical(packet)); digest = p.digest(path.read_bytes())
    approval = private / 'execution-approval.json'
    pilot.record(private, approval.name, {'execution_authorized':True,'prepared_binding_sha256':digest,
        'configuration_sha256':config.fingerprint,'call_number':5,'max_new_calls':1,'function':'summary',
        'owner':'synthetic-owner','current_acknowledgement':True})
    if failure == 'existing05': pilot.record(private, 'api-call-05.claim', {'crashed':True})
    if failure == 'changed-ledger':
        (root / next(iter(packet['ledger_inventory']))).write_text('{"version":1,"known":0,"held":[350000000]}')
    calls, loaders = [], []
    def handler(request):
        calls.append(json.loads(request.content)['response_format']['json_schema']['name'])
        assert (private / 'api-call-05.claim').exists()
        return response(envelope(candidate(refs=[{'physicalPage':1,'excerpt':'Owned useful text.'}])))
    def loader():
        loaders.append(True)
        return Service(adapter=HTTPXAdapter(httpx.MockTransport(handler)))
    monkeypatch.setattr(pilot, 'service_from_env_file', loader)
    async def review(directory, run, function, artifact_hash, **kwargs):
        return pilot.record(directory, f'{run}-synthetic-review.json', {'artifact':artifact_hash})
    monkeypatch.setattr(pilot, 'wait_assessment', review)
    manifest = {'reconciliation':{'inventory':packet['ledger_inventory']},'credential_continuity':packet['credential_continuity'],'pilot_map':packet['pilot_map']}
    async def scenario():
        kwargs = {'live':True,'retry_packet':packet,'execution_approval':None if failure == 'missing-approval' else approval,'retry_path':path}
        if failure == 'none':
            result = await pilot.compose(material,private,manifest,config,facts,digest,**kwargs)
            assert result['generation_calls'] == 1 and result['status'] == 'summary-only-reviewed-pilot-incomplete'
            assert calls == ['summary'] and loaders == [True]
        else:
            with pytest.raises(pilot.PilotBlocked):
                await pilot.compose(material,private,manifest,config,facts,digest,**kwargs)
            assert calls == loaders == []
    asyncio.run(scenario())


def test_execution_approval_hashes_the_one_validated_buffer(tmp_path, monkeypatch):
    config = configuration()
    raw = p.canonical({'execution_authorized':True,'prepared_binding_sha256':'prepared',
        'configuration_sha256':config.fingerprint,'call_number':5,'max_new_calls':1,'function':'summary',
        'owner':'synthetic-owner','current_acknowledgement':True})
    reads = []
    def read(_):
        reads.append(True)
        return raw if len(reads) == 1 else b'{}'
    monkeypatch.setattr(pilot, 'read_private', read)
    assert pilot.require_retry_approval(tmp_path / 'approval.json', 'prepared', config) == p.digest(raw)
    assert reads == [True]


@pytest.mark.parametrize('field', ['revision','parameter_revision','policy_revision'])
def test_retry_configuration_rejects_refingerprinted_unapproved_provenance(tmp_path, monkeypatch, field):
    root, private, material, path, packet, config, request = retry_authority(tmp_path, monkeypatch)
    prepared = replace(config, enabled=False, **{field:'unapproved'})
    packet['configuration'] = prepared.__dict__; packet['configuration_sha256'] = prepared.fingerprint
    packet['estimated_count'] = pilot.asdict(p.estimated_count(replace(request,configuration_sha256=prepared.fingerprint),prepared,pilot.APPROVAL_SHA256))
    refresh_retry_review(private, packet); path.write_bytes(p.canonical(packet))
    with pytest.raises(pilot.PilotBlocked, match='configuration'):
        pilot.load_retry_authority(path, root=root, private=private, material=material)


@pytest.mark.parametrize('field', ['implementation_hashes','body_sha256','schema_sha256','configuration_sha256','scope'])
def test_retry_review_must_describe_this_implementation_and_request(tmp_path, monkeypatch, field):
    root, private, material, path, packet, *_ = retry_authority(tmp_path, monkeypatch)
    ref = packet['implementation_review']['reference']; file = private / ref['path']
    review = json.loads(file.read_bytes()); review[field] = {} if field == 'implementation_hashes' else 'wrong'
    file.write_bytes(p.canonical(review)); ref['sha256'] = p.digest(file.read_bytes()); path.write_bytes(p.canonical(packet))
    with pytest.raises(pilot.PilotBlocked, match='implementation-review'):
        pilot.load_retry_authority(path, root=root, private=private, material=material)


@pytest.mark.parametrize('field,value', [(field, 'wrong') for field in
    ('status','before_state','claims','requested_after','total_spend_usd','requests','token_volume','balance_usd','not_assumed_from_http_status','future_calls_authorized','reconciled_call_number')] +
    [('reconciled_call_number', value) for value in (None, 2, 3.0, True)])
def test_retry_reconciliation_requires_the_completed_operator_intent(tmp_path, monkeypatch, field, value):
    root, private, material, path, packet, *_ = retry_authority(tmp_path, monkeypatch)
    ref = packet['reconciliation_intent_reference']; file = private / ref['path']
    intent = json.loads(file.read_bytes())
    if value is None: intent.pop(field)
    else: intent[field] = value
    file.write_bytes(p.canonical(intent)); ref['sha256'] = p.digest(file.read_bytes())
    complete_ref = packet['reconciliation_reference']; file = private / complete_ref['path']
    complete = json.loads(file.read_bytes()); complete['intent_sha256'] = ref['sha256']
    file.write_bytes(p.canonical(complete)); complete_ref['sha256'] = p.digest(file.read_bytes())
    packet['configuration']['account_revision'] = packet['settlement_reference']['sha256']
    config = p.Configuration(**packet['configuration']); packet['configuration_sha256'] = config.fingerprint
    refresh_retry_review(private, packet); path.write_bytes(p.canonical(packet))
    with pytest.raises(pilot.PilotBlocked, match='account-reconciliation|evidence-reference'):
        pilot.load_retry_authority(path, root=root, private=private, material=material)


@pytest.mark.parametrize('field', ['source_sha256','brief_core_ids','points'])
def test_retry_map_semantics_cannot_be_replaced_with_hash_matching_invalid_map(tmp_path, monkeypatch, field):
    root, private, material, path, packet, *_ = retry_authority(tmp_path, monkeypatch)
    ref = packet['pilot_map']['reference']; file = private / ref['path']
    value = json.loads(file.read_bytes()); value[field] = ['P01']*5 if field == 'brief_core_ids' else [] if field == 'points' else 'wrong'
    file.write_bytes(p.canonical(value)); ref['sha256'] = p.digest(file.read_bytes())
    previous_ref = packet['previous_authority_reference']; file = private / previous_ref['path']
    previous = json.loads(file.read_bytes()); previous['pilot_map'] = packet['pilot_map']
    file.write_bytes(p.canonical(previous)); previous_ref['sha256'] = p.digest(file.read_bytes())
    path.write_bytes(p.canonical(packet))
    with pytest.raises(pilot.PilotBlocked, match='pilot-map'):
        pilot.load_retry_authority(path, root=root, private=private, material=material)


@pytest.mark.parametrize('mismatch', ['none','body','retained-source'])
def test_actual_retry_cli_rebuilds_owned_source_without_loading_credentials(tmp_path, monkeypatch, capsys, mismatch):
    root, private, material, path, packet, config, request = retry_authority(tmp_path, monkeypatch)
    monkeypatch.setattr(pilot, 'ROOT', root); monkeypatch.setattr(pilot, 'PRIVATE', private)
    monkeypatch.setattr(pilot, 'service_from_env_file', lambda: pytest.fail('credential loader forbidden'))
    if mismatch == 'body':
        # Internally consistent body/reference/count/review, different from rebuilt PDF.
        body = json.loads(request.body); body['messages'][0]['content'] += ' Changed instruction.'
        raw = p.canonical(body); (private / 'request.json').write_bytes(raw)
        packet['request_reference']['sha256'] = p.digest(raw)
        prepared = replace(config, enabled=False)
        packet['estimated_count'] = pilot.asdict(p.estimated_count(replace(request,body=raw,configuration_sha256=prepared.fingerprint),prepared,pilot.APPROVAL_SHA256))
        refresh_retry_review(private, packet)
    if mismatch == 'retained-source':
        ref = packet['retained_source_reference']; file = private / ref['path']
        value = json.loads(file.read_bytes()); value['pages'][0]['text'] = 'Unrelated owned text'
        file.write_bytes(p.canonical(value)); ref['sha256'] = p.digest(file.read_bytes())
    path.write_bytes(p.canonical(packet))
    claims = {name: (private / name).read_bytes() for name in packet['prior_claims']}
    result = pilot.main(['--summary-retry',str(path),'--material',str(material)])
    output = json.loads(capsys.readouterr().out)
    if mismatch == 'none':
        assert output == {'status':'prepared-not-execution-authorised', 'generation_calls':0,
                          'live_enabled':False, 'remaining_call_slots':2}
    status = output['status']
    assert result == (0 if mismatch == 'none' else 1)
    assert status == ('prepared-not-execution-authorised' if mismatch == 'none' else 'blocked-or-stopped')
    assert not (private / 'api-call-05.claim').exists()
    assert {name:(private/name).read_bytes() for name in claims} == claims


@pytest.mark.parametrize('boundary', ['before-claim','after-claim','after-dispatch'])
def test_process_crash_preserves_reservation_and_durable_retry_claim(tmp_path, boundary):
    import subprocess
    import sys
    private = tmp_path / 'private'; private.mkdir(mode=0o700)
    for i in (1,2,3,4): pilot.record(private,f'api-call-0{i}.claim',{'owned_prior':i})
    claims = {f'api-call-0{i}.claim':p.digest((private/f'api-call-0{i}.claim').read_bytes()) for i in (1,2,3,4)}
    script = r'''
import asyncio, importlib.util, json, os, socket, sys
from dataclasses import replace, asdict
from pathlib import Path
from backend.app.budget import Budget
from backend.tests.test_preflight import plan, configuration
spec = importlib.util.spec_from_file_location('owned_pilot', sys.argv[1])
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
private, boundary = Path(sys.argv[2]), sys.argv[3]
def denied(*args, **kwargs): raise AssertionError('outbound or credentials forbidden')
socket.socket.connect = denied; socket.create_connection = denied
m.service_from_env_file = denied
numeric = private/'numeric'; numeric.mkdir(mode=0o700)
budget = Budget(numeric, initial_known=0, initial_held=[], verified=True)
budget.reserve(335052800)
config, request = configuration(), plan()
prepared = replace(config, enabled=False)
packet = {'request_reference':{'sha256':m.p.digest(request.body)},'schema_sha256':request.schema_sha256,
    'estimated_count':asdict(m.p.estimated_count(replace(request,configuration_sha256=prepared.fingerprint),prepared,m.APPROVAL_SHA256))}
original = m.record
def record(directory, name, value):
    if name == 'api-call-05.claim' and boundary == 'before-claim': os._exit(17)
    result = original(directory,name,value)
    if name == 'api-call-05.claim' and boundary == 'after-claim': os._exit(17)
    return result
m.record = record
class Adapter:
    async def dispatch(self, plan, config, receipt, **kwargs):
        receipt.sent = True
        original(private,'owned-dispatch.json',{'sent':True})
        os._exit(17)
    def available(self, config): return True
receipt = type('Receipt',(),{'sent':False,'actual':None})()
asyncio.run(m.ClaimedAdapter(Adapter(),private,'owned-approval','owned-run',retry_packet=packet).dispatch(request,config,receipt,clock=lambda:1))
'''
    result = subprocess.run([sys.executable,'-c',script,str(PATH),str(private),boundary],cwd=pilot.ROOT,capture_output=True)
    assert result.returncode == 17, result.stderr.decode()
    assert json.loads((private/'numeric/budget.json').read_bytes()) == {'version':1,'known':0,'held':[350000000]}
    assert (private/'api-call-05.claim').exists() == (boundary != 'before-claim')
    assert (private/'owned-dispatch.json').exists() == (boundary == 'after-dispatch')
    assert {name:p.digest((private/name).read_bytes()) for name in claims} == claims
    assert not (private/'api-call-06.claim').exists()
    with pytest.raises(pilot.PilotBlocked, match='account-reconciliation' if boundary == 'before-claim' else 'existing-claim'):
        pilot.check_retry_state({'prior_claims':claims,'ledger_inventory':pilot.inventory(tmp_path)},root=tmp_path,private=private)


@pytest.mark.parametrize('change', ['receipt-actual','receipt-sent','result-accounting','result-run',
    'settlement-claim','receipt-path','limit-count','limit-execution','limit-boolean'])
def test_call05_requires_real_settled04_and_exact_owner_six_call_limit(tmp_path, monkeypatch, change):
    root, private, material, path, packet, config, request = retry_authority(tmp_path, monkeypatch)
    monkeypatch.setattr(pilot,'service_from_env_file',lambda:pytest.fail('loader forbidden'))
    def rewrite(ref, value):
        (private/ref['path']).write_bytes(p.canonical(value))
        ref['sha256']=p.digest((private/ref['path']).read_bytes())
    settlement = json.loads((private/packet['settlement_reference']['path']).read_bytes())
    if change.startswith('receipt-') and change != 'receipt-path':
        ref=settlement['transport_reference'];value=json.loads((private/ref['path']).read_bytes())
        value['actual_nanodollars' if change=='receipt-actual' else 'sent']=0 if change=='receipt-actual' else False
        rewrite(ref,value)
    elif change.startswith('result-'):
        ref=settlement['result_reference'];value=json.loads((private/ref['path']).read_bytes())
        value['accounting' if change=='result-accounting' else 'run_id']={} if change=='result-accounting' else 'other-run'
        rewrite(ref,value)
    elif change=='settlement-claim':settlement['claim_sha256']='changed'
    elif change=='receipt-path':
        original=private/settlement['transport_reference']['path']
        pilot.record_raw(private,'unrelated-transport.json',original.read_bytes())
        settlement['transport_reference']['path']='unrelated-transport.json'
    else:
        ref=packet['call_limit_reference'];value=json.loads((private/ref['path']).read_bytes())
        key='execution_authorized' if change=='limit-execution' else 'total_api_calls'
        value[key]=True if change in ('limit-execution','limit-boolean') else 7
        rewrite(ref,value)
    rewrite(packet['settlement_reference'],settlement)
    prepared=replace(config,enabled=False,account_revision=packet['settlement_reference']['sha256'])
    packet['configuration']=prepared.__dict__;packet['configuration_sha256']=prepared.fingerprint
    packet['estimated_count']=pilot.asdict(p.estimated_count(replace(request,configuration_sha256=prepared.fingerprint),prepared,pilot.APPROVAL_SHA256))
    refresh_retry_review(private,packet);path.write_bytes(p.canonical(packet))
    before=pilot.inventory(root)
    with pytest.raises(pilot.PilotBlocked):pilot.load_retry_authority(path,root=root,private=private,material=material)
    assert pilot.inventory(root)==before and not (private/'api-call-05.claim').exists()


def test_call05_rejects_preserved_call04_packet_before_credentials(tmp_path, monkeypatch):
    root,private,material,path,*_=call04_authority(tmp_path,monkeypatch)
    monkeypatch.setattr(pilot,'service_from_env_file',lambda:pytest.fail('loader forbidden'))
    with pytest.raises(pilot.PilotBlocked,match='retry-authority'):
        pilot.load_retry_authority(path,root=root,private=private,material=material)
    assert not (private/'api-call-05.claim').exists()


@pytest.mark.parametrize('change', ['previous-ref','claim-body','claim-schema','claim-config',
    'settlement-bool-version','result-float-known','previous-shape','claim-shape',
    'settlement-shape','receipt-shape','result-shape','limit-shape'])
def test_call05_rejects_coherent_predecessor_accounting_and_shape_tampering(tmp_path, monkeypatch, change):
    root,private,material,path,packet,config,request=retry_authority(tmp_path,monkeypatch)
    def rewrite(ref,value):
        (private/ref['path']).write_bytes(p.canonical(value));ref['sha256']=p.digest((private/ref['path']).read_bytes())
    sr=packet['settlement_reference'];settlement=json.loads((private/sr['path']).read_bytes())
    if change.startswith('claim-'):
        cp=private/'api-call-04.claim';claim=json.loads(cp.read_bytes())
        if change=='claim-shape':claim=[]
        else:claim[{'claim-body':'body_sha256','claim-schema':'schema_sha256','claim-config':'configuration_sha256'}[change]]='changed'
        cp.write_bytes(p.canonical(claim));packet['prior_claims']['api-call-04.claim']=p.digest(cp.read_bytes())
        settlement['claim_sha256']=packet['prior_claims']['api-call-04.claim']
    elif change.startswith('previous-'):
        ref=packet['previous_retry_reference'];previous=json.loads((private/ref['path']).read_bytes())
        if change=='previous-shape':previous=None
        else:previous['schema_sha256']='changed'
        rewrite(ref,previous)
    elif change=='settlement-shape':settlement=[]
    elif change=='settlement-bool-version':settlement['accounting']['version']=True
    elif change.startswith('result-') or change=='receipt-shape':
        ref=settlement['transport_reference' if change=='receipt-shape' else 'result_reference']
        value=json.loads((private/ref['path']).read_bytes())
        if change=='result-float-known':value['accounting']['known']=4546700.0
        else:value=[]
        rewrite(ref,value)
    elif change=='limit-shape':rewrite(packet['call_limit_reference'],[])
    rewrite(sr,settlement)
    prepared=replace(config,enabled=False,account_revision=sr['sha256'])
    packet['configuration']=prepared.__dict__;packet['configuration_sha256']=prepared.fingerprint
    packet['estimated_count']=pilot.asdict(p.estimated_count(replace(request,configuration_sha256=prepared.fingerprint),prepared,pilot.APPROVAL_SHA256))
    refresh_retry_review(private,packet);path.write_bytes(p.canonical(packet))
    before=pilot.inventory(root)
    with pytest.raises(pilot.PilotBlocked):pilot.load_retry_authority(path,root=root,private=private,material=material)
    assert pilot.inventory(root)==before and not (private/'api-call-05.claim').exists()
