"""Cancellation, joined local work, numeric faults and lease-sensitive publication."""
import asyncio
import json
from dataclasses import replace
import threading

import httpx2 as httpx
import pytest

from backend.app import sessions
from backend.app.budget import Budget, BudgetError, CONDITIONAL_SEED
from backend.app.generation import HTTPXAdapter
from backend.app.sessions import LEASE_SECONDS
from backend.tests.test_generation import setup, intent, run, candidate, envelope, response, no_network
from backend.tests.test_generation_transport import Stream


@pytest.mark.parametrize('operation', ['end', 'expire', 'cancel', 'configuration'])
def test_controls_invalidate_first_and_join_local_request_before_slot_release(tmp_path, operation):
    async def scenario():
        entered, cleanup_entered, release = asyncio.Event(), asyncio.Event(), asyncio.Event()
        clock = [1]
        class Held(Stream):
            async def __aiter__(self):
                entered.set()
                await asyncio.Event().wait()
                yield b''
            async def aclose(self):
                cleanup_entered.set()
                await release.wait()
                self.closed = True
        stream = Held([])
        store, reg, workspace, budget = await setup(tmp_path,
            lambda _: httpx.Response(200, stream=stream), clock=lambda: clock[0])
        try:
            started = await store.start_generation(reg.session_handle, 'summary', intent(reg, workspace))
            task = workspace.tasks[started.attempt_id]
            await entered.wait()
            if operation == 'end':
                assert (await store.end(reg.session_handle)).status == 'ended'
                assert not workspace.active
            elif operation == 'expire':
                clock[0] += LEASE_SECONDS
                await store.sweep()
                assert not workspace.active
            elif operation == 'cancel':
                await store.cancel_pdf(workspace.preparation.request)
                assert workspace.preparation.scope is None
            else:
                await store.invalidate_study_requests()
            await cleanup_entered.wait()
            assert store._heavy is not None and not task.done()
            # Controls stay responsive while close owns the heavy reservation.
            await asyncio.wait_for(store.end(reg.session_handle), timeout=0.5)
            release.set()
            await task
            assert stream.closed and store._heavy is None and workspace.summary is None
            assert budget.snapshot['known'] == 0 and budget.snapshot['held'] == [CONDITIONAL_SEED]
        finally:
            release.set()
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())


@pytest.mark.parametrize('operation', ['end', 'configuration', 'ack', 'body', 'deadline'])
def test_change_during_numeric_reservation_never_sends_and_releases_provably_unsent(tmp_path, monkeypatch, operation):
    entered, release = threading.Event(), threading.Event()
    sent = []
    async def scenario():
        clock = [1]
        store, reg, workspace, budget = await setup(tmp_path,
            lambda r: sent.append(r) or response(envelope(candidate())), clock=lambda: clock[0])
        reserve = budget.reserve
        def delayed(bound):
            token = reserve(bound)
            entered.set()
            assert release.wait(5)
            return token
        monkeypatch.setattr(budget, 'reserve', delayed)
        try:
            started = await store.start_generation(reg.session_handle, 'summary', intent(reg, workspace))
            task = workspace.tasks[started.attempt_id]
            await asyncio.to_thread(entered.wait, 5)
            assert entered.is_set()
            if operation == 'end': await store.end(reg.session_handle)
            elif operation == 'configuration':
                store._generation_service.configuration = replace(store._generation_service.configuration, revision='changed')
            elif operation == 'ack':
                workspace.preparation.registration = workspace.preparation.registration.model_copy(update={'source_sha256': 'd' * 64})
            elif operation == 'body':
                slot = workspace.study_plan
                workspace.study_plan = (slot[0], replace(slot[1], body=b'changed'), *slot[2:])
            else: clock[0] = 121
            assert store._heavy is not None
            release.set()
            await task
            assert not sent and budget.snapshot['known'] == 0 and budget.snapshot['held'] == []
            assert store._heavy is None
        finally:
            release.set()
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())


@pytest.mark.parametrize('ending', [False, True])
def test_local_validation_join_settles_known_usage_without_late_publication(tmp_path, monkeypatch, ending):
    entered, release = threading.Event(), threading.Event()
    original = sessions.accept_summary
    clock = [1]
    def delayed(*args, **kwargs):
        entered.set()
        assert release.wait(5)
        return original(*args, **kwargs)
    monkeypatch.setattr(sessions, 'accept_summary', delayed)
    async def scenario():
        store, reg, workspace, budget = await setup(tmp_path, lambda _: response(envelope(candidate())), clock=lambda: clock[0])
        try:
            started = await store.start_generation(reg.session_handle, 'summary', intent(reg, workspace))
            task = workspace.tasks[started.attempt_id]
            await asyncio.to_thread(entered.wait, 5)
            assert entered.is_set()
            assert (await store.heartbeat(reg.session_handle)).status == 'renewed'
            if ending:
                await store.end(reg.session_handle)
            else:
                clock[0] = 121
            assert store._heavy is not None and not task.done()
            release.set()
            await task
            assert workspace.summary is None and store._heavy is None
            assert budget.snapshot['known'] == 1_000_000 and budget.snapshot['held'] == []
        finally:
            release.set()
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())


def test_settlement_write_fault_keeps_hold_and_accepted_practice(tmp_path, monkeypatch):
    async def scenario():
        store, reg, workspace, budget = await setup(tmp_path, lambda _: response(envelope(candidate())))
        try:
            await run(store, reg, workspace)
            accepted = workspace.summary
            write = budget._write
            def fail(state):
                if state['known'] > 1_000_000:
                    raise BudgetError('Owned injected disk failure')
                return write(state)
            monkeypatch.setattr(budget, '_write', fail)
            await run(store, reg, workspace)
            assert workspace.summary is accepted and workspace.attempt.code == 'accounting'
            assert budget._state['known'] == 1_000_000 and budget._state['held'] == [CONDITIONAL_SEED]
            assert store._generation_service.accounting_blocked and not budget._poisoned
            forbidden = []
            async def no_dispatch(*args, **kwargs):
                forbidden.append(True)
                raise AssertionError('Accounting latch bypassed')
            monkeypatch.setattr(store._generation_service.adapter, 'dispatch', no_dispatch)
            again = await store.start_generation(reg.session_handle, 'summary', intent(reg, workspace))
            assert again.code == 'setup-required' and not forbidden
        finally:
            await store.shutdown()
            budget.close()
        # Restart preserves unresolved numeric allowance, never infers a free call.
        reopened = Budget(tmp_path / 'numeric')
        try:
            assert reopened.snapshot['held'] == [CONDITIONAL_SEED]
            with pytest.raises(BudgetError): reopened.reserve(1)
        finally:
            reopened.close()
    asyncio.run(scenario())


@pytest.mark.parametrize("operation", ["end", "configuration"])
def test_end_during_blocked_numeric_settlement_releases_study_copies_first(tmp_path, monkeypatch, operation):
    import gc
    import weakref
    entered, release = threading.Event(), threading.Event()
    observed = []
    original = sessions.accept_summary
    def observing(*args, **kwargs):
        result = original(*args, **kwargs)
        observed.append(weakref.ref(result))
        return result
    monkeypatch.setattr(sessions, 'accept_summary', observing)
    async def scenario():
        store, reg, workspace, budget = await setup(tmp_path, lambda _: response(envelope(candidate())))
        settle = budget.settle
        def delayed(token, actual, *, verified=False):
            assert actual == 1_000_000 and verified is True
            entered.set()
            assert release.wait(5)
            settle(token, actual, verified=verified)
        monkeypatch.setattr(budget, 'settle', delayed)
        try:
            started = await store.start_generation(reg.session_handle, 'summary', intent(reg, workspace))
            task = workspace.tasks[started.attempt_id]
            await asyncio.to_thread(entered.wait, 5)
            assert entered.is_set() and observed[0]() is not None
            assert workspace.pending_generation
            frame = task.get_coro().cr_frame
            assert all(frame.f_locals[key] is None for key in ('candidate', 'plan', 'scope', 'evidence', 'ticket', 'accepted', 'workspace'))
            assert workspace.study_plan is None
            if operation == "end":
                await store.end(reg.session_handle)
            else:
                await store.invalidate_study_requests()
            gc.collect()
            assert not workspace.pending_generation
            if operation == "end":
                assert workspace.preparation.scope is None
            assert observed[0]() is None
            assert store._heavy is not None and not task.done()
            release.set()
            await task
            assert store._heavy is None and budget.snapshot['known'] == 1_000_000
            assert workspace.summary is None
            if operation == "configuration":
                assert workspace.attempt.code == "stale"
        finally:
            release.set()
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())


def test_total_deadline_stops_indefinitely_pending_body_and_keeps_unknown_hold(tmp_path, monkeypatch):
    # Scale the one production timeout, preserving its complete admission scope.
    timeout = asyncio.timeout
    monkeypatch.setattr(sessions.asyncio, 'timeout', lambda delay: timeout(min(delay, 0.05)))
    async def scenario():
        entered = asyncio.Event()
        class Never(Stream):
            async def __aiter__(self):
                entered.set()
                await asyncio.Event().wait()
                yield b''
        stream, calls = Never([]), []
        def handler(request):
            calls.append(request)
            return httpx.Response(200, stream=stream)
        store, reg, workspace, budget = await setup(tmp_path, handler)
        try:
            await run(store, reg, workspace)
            assert entered.is_set() and len(calls) == 1 and stream.closed
            assert workspace.attempt.code == 'timeout' and workspace.summary is None
            assert store._heavy is None and budget.snapshot['held'] == [CONDITIONAL_SEED]
        finally:
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())


@pytest.mark.parametrize('kind', ['stale-source-attempt', 'cross-session'])
def test_late_response_isolation_and_normal_close_within_release_target(tmp_path, kind):
    from backend.app.contracts import AttemptState
    from backend.app.pdf_ipc import PdfRequest
    from backend.app.sessions import RELEASE_TARGET_SECONDS
    from backend.tests.test_preflight_sessions import accepted
    async def scenario():
        entered, release = asyncio.Event(), asyncio.Event()
        class Late(Stream):
            async def __aiter__(self):
                entered.set()
                # Model a local completion which races invalidation/cancellation.
                try:
                    await release.wait()
                except asyncio.CancelledError:
                    await release.wait()
                yield self.chunks[0]
        stream = Late([json.dumps(envelope(candidate())).encode()])
        store, reg, workspace, budget = await setup(tmp_path, lambda _: httpx.Response(200, stream=stream))
        try:
            _, other = await accepted(store)
            target = workspace if kind == 'stale-source-attempt' else other
            previous_result = object()
            current_attempt = AttemptState(id='n' * 43, status='accepted')
            started = await store.start_generation(reg.session_handle, 'summary', intent(reg, workspace))
            task = workspace.tasks[started.attempt_id]
            await entered.wait()
            if kind == 'stale-source-attempt':
                workspace.preparation.request = PdfRequest(reg.session_handle, 's' * 43)
            else:
                await store.end(reg.session_handle)
            target.summary, target.attempt = previous_result, current_attempt
            started_release = asyncio.get_running_loop().time()
            release.set()
            await asyncio.wait_for(asyncio.shield(task), RELEASE_TARGET_SECONDS)
            assert asyncio.get_running_loop().time() - started_release < RELEASE_TARGET_SECONDS
            assert task.done() and stream.closed and store._heavy is None
            assert target.summary is previous_result and target.attempt is current_attempt
            assert not target.pending_generation
            assert budget.snapshot['known'] == 1_000_000 and not budget.snapshot['held']
        finally:
            release.set()
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())
