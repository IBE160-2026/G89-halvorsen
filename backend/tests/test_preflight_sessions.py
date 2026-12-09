"""In-process owned text/scope fixtures, no parser, provider, token or ledger IO."""
import asyncio
from dataclasses import replace
import socket

import pytest
from backend.app import preflight as p
from backend.app.contracts import PreparationRegistration, CreateSessionRequest
from backend.app.pdf_ipc import PdfResult, PhysicalPage
from backend.app.sessions import SessionStore, LEASE_SECONDS
from backend.app.source_policy import assess_source
from backend.tests.test_preflight import configuration, evidence, deny_external


async def accepted(store):
    registration = PreparationRegistration(sourceSha256='c' * 64, language='nb', detail='brief', acknowledged=True)
    registered = await store.register_preparation(registration)
    workspace = store._workspaces[registered.session_handle]
    prep = workspace.preparation
    prep.expiry.cancel()
    prep.scope = (await assess_source(PdfResult(registered.session_handle, registered.attempt_id,
        (PhysicalPage(1, 'Private owned learning passage'),)))).scope
    prep.state, prep.completed, prep.transport_released = 'source-ready', True, True
    store._heavy = None
    return registered, workspace


def proposed(workspace, function='summary', *, config=None, admitted_at=0, deadline=120):
    config = config or configuration()
    request = p.build(workspace.preparation.scope, function, workspace.language, workspace.detail, config,
        admitted_at=admitted_at, deadline=deadline)
    return evidence(request, config)


async def prepare(store, registered, workspace, function='summary', *, config=None, proof=None):
    config = config or configuration()
    proof = proof or proposed(workspace, function, config=config)
    return await store.prepare_study_request(registered.session_handle, registered.attempt_id, function,
        config, proof, admitted_at=0, deadline=120)


def test_same_session_retry_function_acknowledgement_and_supersession(tmp_path):
    async def scenario():
        store = SessionStore(clock=lambda: 1, pdf_scratch=tmp_path)
        try:
            registered, workspace = await accepted(store)
            last_contact = workspace.last_contact
            acknowledgement = workspace.preparation.registration
            for function in ('summary', 'summary', 'flashcards', 'quiz'):
                outcome = await prepare(store, registered, workspace, function)
                assert outcome.code == 'eligible' and outcome.synthetic is True
                assert not hasattr(outcome.ticket, 'body')
                assert workspace.last_contact == last_contact
                assert workspace.preparation.registration is acknowledgement
                proof = proposed(workspace, function)
                assert (await store.recheck_study_request(registered.session_handle, registered.attempt_id,
                    outcome.ticket, configuration(), proof)).code == 'eligible'
            old = outcome.ticket
            current = await prepare(store, registered, workspace)
            assert current.code == 'eligible'
            assert (await store.recheck_study_request(registered.session_handle, registered.attempt_id,
                old, configuration(), proposed(workspace))).code == 'stale'
            assert workspace.study_plan[0] is current.ticket
            assert (await store.recheck_study_request(registered.session_handle, 'z' * 43,
                current.ticket, configuration(), proposed(workspace))).code == 'stale'
            assert workspace.study_plan[0] is current.ticket
            assert (await store.recheck_study_request(registered.session_handle, registered.attempt_id,
                current.ticket, configuration(), proposed(workspace))).code == 'eligible'
        finally:
            await store.shutdown()
    asyncio.run(scenario())


@pytest.mark.parametrize('kind', ['missing-ack', 'false-ack', 'cross-session', 'superseded', 'unaccepted', 'ended', 'lease-expired', 'replaced', 'settings', 'deadline', 'evidence', 'configuration', 'body', 'schema', 'mutable', 'ack-replaced'])
def test_owner_rechecks_and_releases_invalid_plan(tmp_path, kind):
    async def scenario():
        clock = [1]
        store = SessionStore(clock=lambda: clock[0], pdf_scratch=tmp_path)
        try:
            registered, workspace = await accepted(store)
            proof = proposed(workspace)
            outcome = await prepare(store, registered, workspace, proof=proof)
            assert outcome.code == 'eligible'
            config = configuration()
            if kind == 'missing-ack': workspace.preparation.registration = None
            elif kind == 'false-ack': workspace.preparation.registration = workspace.preparation.registration.model_copy(update={'acknowledged': False})
            elif kind == 'cross-session':
                other, _ = await accepted(store)
                registered = other
            elif kind == 'superseded': registered = registered.model_copy(update={'attempt_id': 'z' * 43})
            elif kind == 'unaccepted': workspace.preparation.state = 'complete'
            elif kind == 'ended': await store.end(registered.session_handle)
            elif kind == 'lease-expired': clock[0] += LEASE_SECONDS
            elif kind == 'replaced': workspace.preparation.scope = replace(workspace.preparation.scope)
            elif kind == 'settings': workspace.language = 'en'
            elif kind == 'deadline': clock[0] = 120
            elif kind == 'evidence': proof = replace(proof, revision='changed')
            elif kind == 'configuration': config = replace(config, policy_revision='changed')
            elif kind in ('body', 'schema', 'mutable'):
                ticket, request, *tail = workspace.study_plan
                changed = replace(request, **{'body': b'changed'} if kind == 'body' else {'schema_sha256': 'changed'} if kind == 'schema' else {'body': bytearray(request.body)})
                workspace.study_plan = (ticket, changed, *tail)
            elif kind == 'ack-replaced':
                workspace.preparation.registration = workspace.preparation.registration.model_copy(update={'source_sha256': 'd' * 64})
            result = await store.recheck_study_request(registered.session_handle, registered.attempt_id,
                outcome.ticket, config, proof)
            assert result.code == 'stale'
            # Unknown attempt cannot retain a current plan on its workspace.
            assert workspace.study_plan is None or kind in ('cross-session', 'superseded')
        finally:
            await store.shutdown()
        assert workspace.study_plan is None and workspace.preparation.scope is None
    asyncio.run(scenario())


def test_missing_ack_preparation_failure_preserves_scope_practice_and_logs(tmp_path, caplog):
    async def scenario():
        store = SessionStore(clock=lambda: 1, pdf_scratch=tmp_path)
        try:
            registered, workspace = await accepted(store)
            scope = workspace.preparation.scope
            # Existing accepted state remains owned and unchanged on local failure.
            accepted_state = object()
            workspace.quiz = accepted_state
            outcome = await store.prepare_study_request(registered.session_handle, registered.attempt_id,
                'summary', admitted_at=0, deadline=120)
            assert outcome.code == 'setup-required'
            assert workspace.quiz is accepted_state and workspace.preparation.scope is scope
            assert workspace.preparation.state == 'source-ready' and workspace.active
            assert workspace.study_plan is None
            workspace.preparation.registration = None
            assert (await prepare(store, registered, workspace)).code == 'stale'
        finally:
            await store.shutdown()
    asyncio.run(scenario())
    assert not caplog.records


def test_end_expiry_navigation_and_configuration_cleanup(tmp_path):
    async def scenario():
        clock = [1]
        store = SessionStore(clock=lambda: clock[0], pdf_scratch=tmp_path)
        try:
            registered, workspace = await accepted(store)
            assert (await prepare(store, registered, workspace)).code == 'eligible'
            assert (await store.preparation_status(registered.session_handle, registered.attempt_id)).phase == 'source-ready'
            assert workspace.study_plan is not None
            await store.invalidate_study_requests()
            assert workspace.study_plan is None and workspace.preparation.scope is not None
            assert (await prepare(store, registered, workspace)).code == 'eligible'
            clock[0] = 120
            await store.sweep()
            assert workspace.study_plan is None and workspace.active and workspace.preparation.scope is not None
            await store.end(registered.session_handle)
            assert workspace.preparation.scope is None
        finally:
            await store.shutdown()
    asyncio.run(scenario())


def test_saved_flow_bypasses_preflight_and_cost_storage(tmp_path, monkeypatch):
    def denied(*args, **kwargs):
        raise AssertionError('Saved flow invoked preflight')
    monkeypatch.setattr(p, 'build', denied)
    monkeypatch.setattr(p, 'check', denied)
    monkeypatch.setenv('OPENROUTER_API_KEY', 'dummy-unused')
    async def scenario():
        store = SessionStore(pdf_scratch=tmp_path)
        try:
            created = await store.create(CreateSessionRequest(documentId='strategisk-ledelse-v2', language='nb', detail='brief', acknowledged=True))
            assert created.status == 'created'
            assert (await store.read(created.session_handle)).status == 'active'
            assert (await store.heartbeat(created.session_handle)).status == 'renewed'
            assert (await store.start_summary(created.session_handle)).status == 'loading'
            await asyncio.gather(*store._workspaces[created.session_handle].tasks.values())
            assert (await store.read(created.session_handle)).session.summary is not None
            assert store._workspaces[created.session_handle].study_plan is None
        finally:
            await store.shutdown()
    asyncio.run(scenario())


@pytest.mark.parametrize('operation', ['cancel', 'invalidate'])
def test_pdf_invalidation_immediately_discards_owned_plan(tmp_path, operation):
    async def scenario():
        store = SessionStore(clock=lambda: 1, pdf_scratch=tmp_path)
        try:
            registered, workspace = await accepted(store)
            assert (await prepare(store, registered, workspace)).code == 'eligible'
            request = workspace.preparation.request
            if operation == 'cancel':
                await store.cancel_pdf(request)
            else:
                await store._invalidate_pdf(request)
            assert workspace.study_plan is None and workspace.preparation.scope is None
        finally:
            await store.shutdown()
    asyncio.run(scenario())


@pytest.mark.parametrize('operation', ['prepare', 'recheck'])
@pytest.mark.parametrize('forgery', ['identity', 'physical-map', 'surrogate'])
def test_forged_original_safely_rejects_and_releases_exact_plan(tmp_path, operation, forgery):
    async def scenario():
        store = SessionStore(clock=lambda: 1, pdf_scratch=tmp_path)
        try:
            registered, workspace = await accepted(store)
            proof = proposed(workspace)
            outcome = await prepare(store, registered, workspace, proof=proof)
            scope = workspace.preparation.scope
            original = scope.original
            if forgery == 'identity':
                forged = replace(original, session='invalid')
            elif forgery == 'physical-map':
                forged = replace(original, pages=(PhysicalPage(2, 'Original'),))
            else:
                forged = replace(original, pages=(PhysicalPage(1, '\ud800'),))
            object.__setattr__(scope, 'original', forged)
            if operation == 'prepare':
                result = await prepare(store, registered, workspace, proof=proof)
            else:
                result = await store.recheck_study_request(registered.session_handle,
                    registered.attempt_id, outcome.ticket, configuration(), proof)
            assert result.code in ('setup-required', 'stale') and result.ticket is None
            assert workspace.study_plan is None and workspace.active
        finally:
            await store.shutdown()
    asyncio.run(scenario())


@pytest.mark.parametrize('operation', ['prepare', 'recheck'])
@pytest.mark.parametrize('stage', ['build', 'hash', 'check'])
@pytest.mark.parametrize('expiry', ['lease', 'generation', 'evidence'])
def test_expiry_during_expensive_work_never_returns_eligible(tmp_path, monkeypatch, operation, stage, expiry):
    async def scenario():
        from dataclasses import asdict
        clock = [1]
        store = SessionStore(clock=lambda: clock[0], pdf_scratch=tmp_path)
        try:
            registered, workspace = await accepted(store)
            proof = proposed(workspace)
            outcome = await prepare(store, registered, workspace, proof=proof)
            target = {'lease': 1 + LEASE_SECONDS, 'generation': 120, 'evidence': 119}[expiry]
            if stage == 'build':
                original = p.build
                def advancing(*args, **kwargs):
                    result = original(*args, **kwargs)
                    clock[0] = target
                    return result
                monkeypatch.setattr(p, 'build', advancing)
            elif stage == 'hash':
                original = p.digest
                serialized = p.canonical(asdict(proof))
                def advancing(raw):
                    result = original(raw)
                    if raw == serialized:
                        clock[0] = target
                    return result
                monkeypatch.setattr(p, 'digest', advancing)
            else:
                original = p.check
                def advancing(*args, **kwargs):
                    result = original(*args, **kwargs)
                    clock[0] = target
                    return result
                monkeypatch.setattr(p, 'check', advancing)
            if operation == 'prepare':
                result = await prepare(store, registered, workspace, proof=proof)
            else:
                result = await store.recheck_study_request(registered.session_handle,
                    registered.attempt_id, outcome.ticket, configuration(), proof)
            assert result.code != 'eligible' and result.ticket is None
            assert workspace.study_plan is None
        finally:
            await store.shutdown()
    asyncio.run(scenario())


def test_evidence_expiry_observed_by_sweep_releases_body_before_generation_deadline(tmp_path):
    async def scenario():
        clock = [1]
        store = SessionStore(clock=lambda: clock[0], pdf_scratch=tmp_path)
        try:
            registered, workspace = await accepted(store)
            assert (await prepare(store, registered, workspace)).code == 'eligible'
            assert workspace.study_plan[5] == 119
            clock[0] = 119
            await store.sweep()
            assert workspace.study_plan is None and workspace.active
            assert workspace.preparation.scope is not None
        finally:
            await store.shutdown()
    asyncio.run(scenario())


def test_cyclic_replacement_evidence_is_safe_and_foreign_ticket_preserves_work(tmp_path):
    async def scenario():
        store = SessionStore(clock=lambda: 1, pdf_scratch=tmp_path)
        try:
            registered, workspace = await accepted(store)
            proof = proposed(workspace)
            outcome = await prepare(store, registered, workspace, proof=proof)
            cyclic = []
            cyclic.append(cyclic)
            forged = replace(proof, facts=cyclic)
            assert (await store.recheck_study_request(registered.session_handle, registered.attempt_id,
                object(), configuration(), forged)).code == 'stale'
            assert workspace.study_plan[0] is outcome.ticket
            assert (await store.recheck_study_request(registered.session_handle, registered.attempt_id,
                outcome.ticket, configuration(), forged)).code == 'stale'
            assert workspace.study_plan is None
        finally:
            await store.shutdown()
    asyncio.run(scenario())


@pytest.mark.parametrize('field', ['deadline', 'evidence-expiry'])
def test_malformed_owned_expiry_metadata_is_safely_discarded(tmp_path, field):
    async def scenario():
        store = SessionStore(clock=lambda: 1, pdf_scratch=tmp_path)
        try:
            registered, workspace = await accepted(store)
            proof = proposed(workspace)
            outcome = await prepare(store, registered, workspace, proof=proof)
            slot = workspace.study_plan
            if field == 'deadline':
                workspace.study_plan = (slot[0], replace(slot[1], deadline=None), *slot[2:])
            else:
                workspace.study_plan = (*slot[:5], None)
            result = await store.recheck_study_request(registered.session_handle, registered.attempt_id,
                outcome.ticket, configuration(), proof)
            assert result.code == 'stale' and workspace.study_plan is None
        finally:
            await store.shutdown()
    asyncio.run(scenario())


@pytest.mark.parametrize('changes', [dict(enabled=False), dict(service='https://unsupported.invalid'),
    dict(model='unsupported'), dict(upstream='unsupported')])
def test_owner_matching_proofs_block_disabled_and_unsupported_configuration(tmp_path, changes):
    async def scenario():
        store = SessionStore(clock=lambda: 1, pdf_scratch=tmp_path)
        try:
            registered, workspace = await accepted(store)
            config = replace(configuration(), **changes)
            result = await prepare(store, registered, workspace, config=config)
            assert result.code == 'setup-required' and result.ticket is None
            assert workspace.study_plan is None
        finally:
            await store.shutdown()
    asyncio.run(scenario())


@pytest.mark.parametrize('operation', ['prepare', 'recheck'])
def test_expiring_old_operation_does_not_discard_newer_valid_owned_slot(tmp_path, monkeypatch, operation):
    async def scenario():
        from dataclasses import asdict
        clock = [1]
        store = SessionStore(clock=lambda: clock[0], pdf_scratch=tmp_path)
        try:
            registered, workspace = await accepted(store)
            proof = proposed(workspace)
            outcome = await prepare(store, registered, workspace, proof=proof)
            old_slot = workspace.study_plan
            newer_proof = replace(proof, valid_until=120)
            newer_ticket = object()
            newer_slot = (newer_ticket, old_slot[1], p.digest(p.canonical(asdict(newer_proof))),
                          old_slot[3], old_slot[4], 120)
            original = p.check
            def superseding(*args, **kwargs):
                result = original(*args, **kwargs)
                workspace.study_plan = newer_slot
                clock[0] = 119
                return result
            monkeypatch.setattr(p, 'check', superseding)
            if operation == 'prepare':
                result = await prepare(store, registered, workspace, proof=proof)
            else:
                result = await store.recheck_study_request(registered.session_handle,
                    registered.attempt_id, outcome.ticket, configuration(), proof)
            assert result.code == 'stale' and workspace.study_plan is newer_slot
            monkeypatch.setattr(p, 'check', original)
            assert (await store.recheck_study_request(registered.session_handle, registered.attempt_id,
                newer_ticket, configuration(), newer_proof)).code == 'eligible'
        finally:
            await store.shutdown()
    asyncio.run(scenario())


@pytest.mark.parametrize('operation', ['prepare', 'recheck'])
@pytest.mark.parametrize('stage', ['build', 'check'])
def test_isolated_lease_expiry_after_work_invalidates_owner(tmp_path, monkeypatch, operation, stage):
    async def scenario():
        clock = [1791]
        store = SessionStore(clock=lambda: clock[0], pdf_scratch=tmp_path)
        try:
            registered, workspace = await accepted(store)
            workspace.last_contact = 0
            config = configuration()
            proof = replace(proposed(workspace, config=config, admitted_at=1790, deadline=1910),
                            valid_until=1909)
            outcome = await store.prepare_study_request(registered.session_handle, registered.attempt_id,
                'summary', config, proof, admitted_at=1790, deadline=1910)
            assert outcome.code == 'eligible'
            original = getattr(p, stage)
            def advancing(*args, **kwargs):
                result = original(*args, **kwargs)
                clock[0] = 1800
                return result
            monkeypatch.setattr(p, stage, advancing)
            if operation == 'prepare':
                result = await store.prepare_study_request(registered.session_handle, registered.attempt_id,
                    'summary', config, proof, admitted_at=1790, deadline=1910)
            else:
                result = await store.recheck_study_request(registered.session_handle, registered.attempt_id,
                    outcome.ticket, config, proof)
            assert 1800 < min(1910, proof.valid_until)
            assert result.code == 'stale' and result.ticket is None
            assert not workspace.active and workspace.study_plan is None
            assert workspace.preparation.scope is None
        finally:
            await store.shutdown()
    asyncio.run(scenario())
