"""Owned source-policy and atomic SourceReady lifecycle fault injection."""
import asyncio
import pytest
from backend.app import sessions
from backend.app.pdf_ipc import PdfResult, PhysicalPage, PageDiagnostic
from backend.app.sessions import SessionStore, LEASE_SECONDS
from backend.tests.test_preparation_sessions import owned_pdf, registration, receiver, settle


def test_atomic_ready_after_raw_release_and_owner_task_completion(tmp_path, monkeypatch):
    async def scenario():
        entered, release = asyncio.Event(), asyncio.Event()
        original = sessions.assess_source
        async def assess(result):
            entered.set()
            await release.wait()
            return await original(result)
        async def extract(directory, request, *, invalidate):
            return PdfResult(request.session, request.attempt,
                (PhysicalPage(1, "Useful ordinary source", (PageDiagnostic("image"),)), PhysicalPage(2, "")))
        monkeypatch.setattr(sessions, "assess_source", assess)
        monkeypatch.setattr(sessions, "extract_pdf", extract)
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        try:
            raw = owned_pdf()
            ticket = await store.register_preparation(registration(raw))
            await store.upload_preparation(ticket.session_handle, ticket.attempt_id, [], receiver(raw))
            await entered.wait()
            preparation = store._workspaces[ticket.session_handle].preparation
            for _ in range(3):
                status = await store.preparation_status(ticket.session_handle, ticket.attempt_id)
                assert status.phase == "assessing" and not status.notices and not preparation.scope
            assert store._heavy == preparation.request and store._pdf_pending
            assert (await store.register_preparation(registration(raw))).code == "busy"
            release.set()
            await settle(store, ticket.session_handle)
            status = await store.preparation_status(ticket.session_handle, ticket.attempt_id)
            assert status.phase == "source-ready" and status.page_count == 2
            assert status.notices[0].code == "graphical-material"
            assert preparation.scope and preparation.owner_task is None
            assert preparation.transport_released and preparation.candidate is None
            assert not store._pdf_pending and store._heavy is None
            assert not list((tmp_path / "scratch").iterdir())
            assert "Useful ordinary source" not in str(status.model_dump())
            assert (await store.start_summary(ticket.session_handle)).status == "rejected"
            await store.end(ticket.session_handle)
            assert preparation.scope is None
        finally:
            release.set()
            await store.shutdown()
    asyncio.run(scenario())


@pytest.mark.parametrize("control", ["end", "cancel", "expiry", "settings", "deadline", "cleanup", "cleanup-deadline"])
def test_assessment_races_never_publish_or_release_early(tmp_path, monkeypatch, control):
    async def scenario():
        now = [0.0]
        entered, release, cancelling = asyncio.Event(), asyncio.Event(), asyncio.Event()
        original = sessions.assess_source
        async def assess(result):
            entered.set()
            try:
                await release.wait()
            except asyncio.CancelledError:
                cancelling.set()
                await release.wait()  # deliberately late cooperative adapter result
            return await original(result)
        async def extract(directory, request, *, invalidate):
            return PdfResult(request.session, request.attempt, (PhysicalPage(1, "Useful source"),))
        monkeypatch.setattr(sessions, "assess_source", assess)
        monkeypatch.setattr(sessions, "extract_pdf", extract)
        store = SessionStore(clock=lambda: now[0], pdf_scratch=tmp_path / "scratch")
        await store.start()
        try:
            raw = owned_pdf()
            ticket = await store.register_preparation(registration(raw))
            await store.upload_preparation(ticket.session_handle, ticket.attempt_id, [], receiver(raw))
            await entered.wait()
            workspace = store._workspaces[ticket.session_handle]
            preparation = workspace.preparation
            if control == "end": await store.end(ticket.session_handle)
            if control == "cancel": await store.preparation_status(ticket.session_handle, ticket.attempt_id, cancel=True)
            if control == "expiry":
                now[0] = LEASE_SECONDS
                await store.sweep()
            if control == "settings": workspace.language = "en"
            if control == "deadline": now[0] = 30
            if control == "cleanup-deadline":
                original_release = store._pdf_scratch.release
                def elapsed_release(directory):
                    original_release(directory)
                    now[0] = 30
                monkeypatch.setattr(store._pdf_scratch, "release", elapsed_release)
            if control == "cleanup":
                def fail(_): raise PermissionError("owned failure")
                monkeypatch.setattr(store._pdf_scratch, "release", fail)
            if control in ("end", "cancel", "expiry"):
                await cancelling.wait()
            assert not preparation.scope and store._heavy == preparation.request
            release.set()
            await settle(store, ticket.session_handle)
            assert preparation.scope is None and preparation.pending_scope is None
            assert preparation.state != "source-ready"
            if control in ("deadline", "cleanup-deadline"):
                status = await store.preparation_status(ticket.session_handle, ticket.attempt_id)
                assert status.code == "timeout" and "time limit" in status.recovery
            if control == "cleanup":
                assert store._heavy == preparation.request and store._pdf_pending
            else:
                assert store._heavy is None and not store._pdf_pending
        finally:
            release.set()
            await store.shutdown()
    asyncio.run(scenario())


@pytest.mark.parametrize("text,code", [("", "insufficient-text"), ("Figure 1", "insufficient-text"), ("a" * 100001, "retained-limit"), ("Useful", "unreliable-text")])
def test_typed_policy_stop_no_candidate_leak_and_manual_retry(tmp_path, monkeypatch, text, code):
    async def scenario():
        async def extract(directory, request, *, invalidate):
            return PdfResult(request.session, request.attempt, (PhysicalPage(1, text, (PageDiagnostic("unreliable-unlocated"),) if code == "unreliable-text" else ()),))
        monkeypatch.setattr(sessions, "extract_pdf", extract)
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        try:
            raw = owned_pdf()
            ticket = await store.register_preparation(registration(raw))
            await store.upload_preparation(ticket.session_handle, ticket.attempt_id, [], receiver(raw))
            await settle(store, ticket.session_handle)
            preparation = store._workspaces[ticket.session_handle].preparation
            status = await store.preparation_status(ticket.session_handle, ticket.attempt_id)
            assert status.phase == "failed" and status.code == code and status.recovery
            assert {"insufficient-text": "no usable ordinary source", "unreliable-text": "could not be safely isolated", "retained-limit": "100,000 character limit"}[code] in status.recovery
            assert "Try again manually" in status.recovery
            assert not preparation.scope and not preparation.pending_scope and not preparation.candidate
            assert not status.notices and not status.page_count
            assert store._heavy is None and not store._pdf_pending
            assert (await store.register_preparation(registration(raw), ticket.session_handle)).status == "registered"
        finally: await store.shutdown()
    asyncio.run(scenario())


def test_remaining_deadline_not_reset_after_extraction(tmp_path, monkeypatch):
    async def scenario():
        now = [0.0]
        async def extract(directory, request, *, invalidate):
            now[0] = 29.99
            return PdfResult(request.session, request.attempt, (PhysicalPage(1, "Useful source"),))
        async def assess(result):
            await asyncio.sleep(.1)
            raise AssertionError("assessment deadline reset")
        monkeypatch.setattr(sessions, "extract_pdf", extract)
        monkeypatch.setattr(sessions, "assess_source", assess)
        store = SessionStore(clock=lambda: now[0], pdf_scratch=tmp_path / "scratch")
        await store.start()
        try:
            raw = owned_pdf()
            ticket = await store.register_preparation(registration(raw))
            await store.upload_preparation(ticket.session_handle, ticket.attempt_id, [], receiver(raw))
            await settle(store, ticket.session_handle)
            status = await store.preparation_status(ticket.session_handle, ticket.attempt_id)
            assert status.phase == "failed" and status.code == "timeout"
            assert not store._pdf_pending and store._heavy is None
        finally: await store.shutdown()
    asyncio.run(scenario())
