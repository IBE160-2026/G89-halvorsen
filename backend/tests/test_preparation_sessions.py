"""Same-authority lifecycle tests using only generated, owned PDF bytes."""
import asyncio
import hashlib
import io

import pytest
from pypdf import PdfWriter
from backend.app import sessions
from backend.app.contracts import PreparationRegistration, CreateSessionRequest
from backend.app.pdf_ipc import MAX_INPUT_BYTES, PdfResult, PhysicalPage
from backend.app.sessions import SessionStore, LEASE_SECONDS


def owned_pdf(size=None):
    writer, stream = PdfWriter(), io.BytesIO()
    from pypdf.generic import DictionaryObject, NameObject, DecodedStreamObject
    page = writer.add_blank_page(width=100, height=100)
    font = DictionaryObject({NameObject("/Type"): NameObject("/Font"), NameObject("/Subtype"): NameObject("/Type1"), NameObject("/BaseFont"): NameObject("/Helvetica")})
    page[NameObject("/Resources")] = DictionaryObject({NameObject("/Font"): DictionaryObject({NameObject("/F1"): writer._add_object(font)})})
    content = DecodedStreamObject()
    content.set_data(b"BT /F1 12 Tf 10 60 Td (Owned useful text.) Tj ET")
    page[NameObject("/Contents")] = writer._add_object(content)
    writer.write(stream)
    raw = stream.getvalue()
    return raw + b"\n" * (size - len(raw)) if size else raw


def registration(raw, **changes):
    return PreparationRegistration.model_validate({"sourceSha256": hashlib.sha256(raw).hexdigest(), "language": "nb", "detail": "brief", "acknowledged": True, **changes})


def receiver(raw, *, chunk=65536, disconnect=False):
    offset = 0
    async def receive():
        nonlocal offset
        await asyncio.sleep(0)
        if disconnect and offset >= len(raw):
            return {"type": "http.disconnect"}
        value = raw[offset:offset + chunk]
        offset += len(value)
        return {"type": "http.request", "body": value, "more_body": offset < len(raw) or disconnect}
    return receive


async def settle(store, handle):
    while handle in store._workspaces and store._workspaces[handle].tasks:
        await asyncio.gather(*list(store._workspaces[handle].tasks.values()), return_exceptions=True)
        await asyncio.sleep(0)


@pytest.mark.parametrize("size", [None, MAX_INPUT_BYTES])
def test_owned_copy_handoff_private_candidate_and_request_teardown(tmp_path, size):
    async def scenario():
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        raw = owned_pdf(size)
        try:
            ticket = await store.register_preparation(registration(raw))
            outcome = await store.upload_preparation(ticket.session_handle, ticket.attempt_id, [], receiver(raw))
            assert outcome.phase == "extracting"
            await settle(store, ticket.session_handle)
            workspace = store._workspaces[ticket.session_handle]
            assert workspace.preparation.candidate is None
            assert workspace.preparation.scope.pages[0].text == "Owned useful text."
            assert store._heavy is None and not store._pdf_pending and not list((tmp_path / "scratch").iterdir())
            status = await store.preparation_status(ticket.session_handle, ticket.attempt_id)
            assert status.phase == "source-ready" and status.page_count == 1
            assert "pages" not in status.model_dump() and "text" not in str(status.model_dump())
            assert (await store.read(ticket.session_handle)).status == "active"
            # SourceReady observation exposes intents but cannot dispatch by itself.
            assert workspace.attempt is None and workspace.summary is None
            assert (await store.start_summary(ticket.session_handle)).status == "rejected"
            assert (await store.start_flashcard(ticket.session_handle)).status == "rejected"
            assert (await store.upload_preparation(ticket.session_handle, ticket.attempt_id, [], receiver(raw))).code == "unavailable"
            assert (await store.register_preparation(registration(raw), ticket.session_handle)).code == "unavailable"
            await store.preparation_status(ticket.session_handle, ticket.attempt_id, cancel=True)
            assert workspace.preparation.candidate is None
            assert (await store.register_preparation(registration(raw), ticket.session_handle)).code == "unavailable"
        finally:
            await store.shutdown()
    asyncio.run(scenario())


@pytest.mark.parametrize("kind", ["over", "false-short", "false-long", "disconnect", "digest", "empty", "metadata", "encoding", "duplicate-length", "huge-length"])
def test_receipt_rejected_whole_and_manual_retry_only(tmp_path, kind):
    async def scenario():
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        raw, headers = owned_pdf(), []
        if kind == "over": raw = owned_pdf(MAX_INPUT_BYTES + 1)
        expected = raw
        if kind == "false-short": headers = [(b"content-length", b"1")]
        if kind == "false-long": headers = [(b"content-length", str(len(raw) + 1).encode())]
        if kind == "digest": expected = b"different owned bytes"
        if kind == "empty": raw = expected = b""
        if kind == "metadata": headers = [(b"x-owned", b"x" * 8192)]
        if kind == "encoding": headers = [(b"content-encoding", b"gzip")]
        if kind == "huge-length": headers = [(b"content-length", b"9" * 5000)]
        if kind == "duplicate-length": headers = [(b"content-length", b"1")] * 2
        try:
            fixed = registration(expected)
            ticket = await store.register_preparation(fixed)
            outcome = await store.upload_preparation(ticket.session_handle, ticket.attempt_id, headers, receiver(raw, disconnect=kind == "disconnect"))
            codes = {"over": "input-limit", "false-short": "incomplete", "false-long": "incomplete",
                     "disconnect": "incomplete", "digest": "source-mismatch", "empty": "unsupported",
                     "metadata": "invalid-request", "encoding": "invalid-request",
                     "duplicate-length": "invalid-request", "huge-length": "invalid-request"}
            copied = MAX_INPUT_BYTES if kind == "over" else len(raw) if kind in ("false-long", "disconnect", "digest") else 0
            assert outcome.status == "failed" and outcome.code == codes[kind]
            await settle(store, ticket.session_handle)
            assert store._heavy is None and not store._pdf_pending and not list((tmp_path / "scratch").iterdir())
            workspace = store._workspaces[ticket.session_handle]
            assert workspace.preparation.candidate is None
            status = await store.preparation_status(ticket.session_handle, ticket.attempt_id)
            assert status.phase == "failed" and status.code == codes[kind]
            assert status.received_bytes == copied and status.page_count is None
            changed = await store.register_preparation(registration(expected, language="en"), ticket.session_handle)
            assert changed.code == "unavailable"
            retry = await store.register_preparation(fixed, ticket.session_handle)
            assert retry.status == "registered" and retry.attempt_id != ticket.attempt_id
            assert (await store.upload_preparation(ticket.session_handle, ticket.attempt_id, [], receiver(raw))).code == "unavailable"
        finally: await store.shutdown()
    asyncio.run(scenario())


def test_prebody_and_slow_receipt_share_admission_deadline(tmp_path, monkeypatch):
    async def scenario():
        monkeypatch.setattr(sessions, "PDF_REGISTRATION_SECONDS", .08)
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        raw = owned_pdf()
        try:
            abandoned = await store.register_preparation(registration(raw))
            await asyncio.sleep(.1)
            assert store._heavy is None
            assert (await store.preparation_status(abandoned.session_handle, abandoned.attempt_id)).code == "unavailable"
            ticket = await store.register_preparation(registration(raw))
            await asyncio.sleep(.04)
            async def slow():
                await asyncio.sleep(.1)
                return {"type": "http.request", "body": raw, "more_body": False}
            outcome = await store.upload_preparation(ticket.session_handle, ticket.attempt_id, [], slow)
            assert outcome.code == "timeout"
            await settle(store, ticket.session_handle)
            assert not store._pdf_pending and store._heavy is None
        finally: await store.shutdown()
    asyncio.run(scenario())


def test_controls_hold_capacity_through_reap_and_do_not_repeat_work(tmp_path, monkeypatch):
    async def scenario():
        entered, release, cleanup = asyncio.Event(), asyncio.Event(), asyncio.Event()
        calls = []
        async def extraction(directory, request, *, invalidate):
            calls.append(request)
            entered.set()
            assert (directory / "input.pdf").exists()
            try: await asyncio.Event().wait()
            except asyncio.CancelledError:
                cleanup.set()
                await release.wait()
                return PdfResult(request.session, request.attempt, (PhysicalPage(1, "late data"),))
        monkeypatch.setattr(sessions, "extract_pdf", extraction)
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        raw = owned_pdf()
        try:
            ticket = await store.register_preparation(registration(raw))
            await store.upload_preparation(ticket.session_handle, ticket.attempt_id, [], receiver(raw))
            await entered.wait()
            other = await store.create(CreateSessionRequest(documentId="strategisk-ledelse-v2", language="nb", detail="brief", acknowledged=True))
            assert other.status == "created"
            for _ in range(3):
                assert (await store.preparation_status(ticket.session_handle, ticket.attempt_id)).phase == "extracting"
                assert (await store.heartbeat(other.session_handle)).status == "renewed"
            assert len(calls) == 1
            assert (await store.preparation_status(other.session_handle, ticket.attempt_id)).code == "unavailable"
            await store.end(ticket.session_handle)
            await cleanup.wait()
            assert store._heavy is not None and len(store._workspaces) == 2
            assert (await store.register_preparation(registration(raw))).code == "busy"
            release.set()
            await settle(store, ticket.session_handle)
            await store.sweep()
            assert ticket.session_handle not in store._workspaces and store._heavy is None
            assert not list((tmp_path / "scratch").iterdir())
        finally:
            release.set()
            await store.shutdown()
    asyncio.run(scenario())


def test_expired_contact_never_renews_and_restart_never_restores(tmp_path):
    async def scenario():
        now = [0.0]
        store = SessionStore(clock=lambda: now[0], pdf_scratch=tmp_path / "scratch")
        await store.start()
        ticket = await store.register_preparation(registration(owned_pdf()))
        now[0] = LEASE_SECONDS
        assert (await store.preparation_status(ticket.session_handle, ticket.attempt_id)).code == "unavailable"
        await store.shutdown()
        restarted = SessionStore(pdf_scratch=tmp_path / "scratch")
        await restarted.start()
        try:
            assert (await restarted.preparation_status(ticket.session_handle, ticket.attempt_id)).code == "unavailable"
            assert (await restarted.register_preparation(registration(owned_pdf()), ticket.session_handle)).code == "unavailable"
        finally: await restarted.shutdown()
    asyncio.run(scenario())


def test_repeated_caller_cancel_under_lock_finishes_receipt_cleanup(tmp_path):
    async def scenario():
        entered = asyncio.Event()
        async def slow():
            entered.set()
            await asyncio.Event().wait()
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        try:
            ticket = await store.register_preparation(registration(owned_pdf()))
            caller = asyncio.create_task(store.upload_preparation(ticket.session_handle, ticket.attempt_id, [], slow))
            await entered.wait()
            assert (await store.preparation_status(ticket.session_handle, ticket.attempt_id)).phase == "checking"
            assert (await store.heartbeat(ticket.session_handle)).status == "renewed"
            await store._lock.acquire()
            try:
                caller.cancel()
                await asyncio.sleep(0)
                caller.cancel()
                await asyncio.sleep(0)
                assert not caller.done() and store._heavy is not None
            finally: store._lock.release()
            with pytest.raises(asyncio.CancelledError): await caller
            await settle(store, ticket.session_handle)
            assert store._heavy is None and not store._pdf_pending
            assert not list((tmp_path / "scratch").iterdir())
        finally: await store.shutdown()
    asyncio.run(scenario())


def test_cancel_before_extraction_parent_first_instruction_releases_owned_input(tmp_path, monkeypatch):
    async def scenario():
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        original = asyncio.create_task
        def cancel_parent(coroutine, *args, **kwargs):
            task = original(coroutine, *args, **kwargs)
            if coroutine.cr_code.co_name == "_extract_preparation":
                task.cancel()
            return task
        monkeypatch.setattr(asyncio, "create_task", cancel_parent)
        try:
            raw = owned_pdf()
            ticket = await store.register_preparation(registration(raw))
            await store.upload_preparation(ticket.session_handle, ticket.attempt_id, [], receiver(raw))
            await asyncio.sleep(.02)
            await store.sweep()
            assert store._heavy is None and not store._pdf_pending
            assert not list((tmp_path / "scratch").iterdir())
            assert store._workspaces[ticket.session_handle].preparation.candidate is None
        finally: await store.shutdown()
    asyncio.run(scenario())


def test_upload_and_child_deadlines_are_distinct(tmp_path, monkeypatch):
    from backend.app import pdf_jobs
    async def scenario():
        worker = tmp_path / "owned-hang.py"
        worker.write_text("import time; time.sleep(60)")
        monkeypatch.setattr(pdf_jobs, "WORKER", worker)
        monkeypatch.setattr(pdf_jobs, "LIFETIME_SECONDS", .15)
        monkeypatch.setattr(sessions, "PDF_REGISTRATION_SECONDS", .1)
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        try:
            raw = owned_pdf()
            ticket = await store.register_preparation(registration(raw))
            await asyncio.sleep(.05)
            started = asyncio.get_running_loop().time()
            assert (await store.upload_preparation(ticket.session_handle, ticket.attempt_id, [], receiver(raw))).phase == "extracting"
            await asyncio.sleep(.07)
            assert (await store.preparation_status(ticket.session_handle, ticket.attempt_id)).phase == "extracting"
            await settle(store, ticket.session_handle)
            assert asyncio.get_running_loop().time() - started >= .15
            status = await store.preparation_status(ticket.session_handle, ticket.attempt_id)
            assert status.phase == "failed" and status.code == "timeout"
            assert store._heavy is None and not list((tmp_path / "scratch").iterdir())
        finally: await store.shutdown()
    asyncio.run(scenario())


def test_two_abandoned_protocol_workspaces_do_not_exhaust_session_capacity(tmp_path, monkeypatch):
    async def scenario():
        monkeypatch.setattr(sessions, "PDF_REGISTRATION_SECONDS", .025)
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        try:
            tickets = []
            for _ in range(2):
                ticket = await store.register_preparation(registration(owned_pdf()))
                assert ticket.status == "registered"
                tickets.append(ticket)
                await asyncio.sleep(.04)
            await store.sweep()
            assert not store._workspaces and store._heavy is None
            assert (await store.register_preparation(registration(owned_pdf()))).status == "registered"
            for old in tickets:
                assert (await store.preparation_status(old.session_handle, old.attempt_id)).code == "unavailable"
        finally: await store.shutdown()
    asyncio.run(scenario())


def test_receipt_conditional_cancel_is_atomic_against_handoff(tmp_path):
    async def scenario():
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        body_ready, finish_body, receipt_stopped = asyncio.Event(), asyncio.Event(), asyncio.Event()
        raw = owned_pdf()
        async def receive():
            body_ready.set()
            try:
                await finish_body.wait()
                return {"type": "http.request", "body": raw, "more_body": False}
            finally: receipt_stopped.set()
        original_lock, helper_task = store._lock, None
        class InterleavedLock:
            async def __aenter__(self): await original_lock.acquire()
            async def __aexit__(self, *_):
                original_lock.release()
                if asyncio.current_task() is helper_task:
                    # Give the final body frame a chance to hand off immediately
                    # after the conditional receipt check releases its lock.
                    finish_body.set()
                    await receipt_stopped.wait()
                    await asyncio.sleep(0)
        try:
            ticket = await store.register_preparation(registration(raw))
            caller = asyncio.create_task(store.upload_preparation(ticket.session_handle, ticket.attempt_id, [], receive))
            await body_ready.wait()
            preparation = store._workspaces[ticket.session_handle].preparation
            receipt = preparation.owner_task
            store._lock = InterleavedLock()
            helper_task = asyncio.create_task(store._cancel_upload_if_incomplete(preparation.request, preparation, receipt))
            await helper_task
            assert (await caller).code == "cancelled"
            assert preparation.state == "invalidated" and preparation.candidate is None
            assert preparation.owner_task is None or preparation.owner_task is receipt
            assert store._heavy is None and not store._pdf_pending
        finally:
            store._lock = original_lock
            finish_body.set()
            await store.shutdown()
    asyncio.run(scenario())


def test_cancelled_parent_callback_survives_task_reap_and_old_receipt_callback(tmp_path, monkeypatch):
    async def scenario():
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        callbacks, entered, release = [], asyncio.Event(), asyncio.Event()
        original_done = store._pdf_done
        async def defer_done(request, preparation, task):
            callbacks.append((request, preparation, task))
        monkeypatch.setattr(store, "_pdf_done", defer_done)
        original_create = asyncio.create_task
        def cancel_parent(coro, *args, **kwargs):
            task = original_create(coro, *args, **kwargs)
            if coro.cr_code.co_name == "_extract_preparation": task.cancel()
            return task
        monkeypatch.setattr(asyncio, "create_task", cancel_parent)
        try:
            raw = owned_pdf()
            ticket = await store.register_preparation(registration(raw))
            await store.upload_preparation(ticket.session_handle, ticket.attempt_id, [], receiver(raw))
            await asyncio.sleep(0)
            await asyncio.sleep(0)
            workspace = store._workspaces[ticket.session_handle]
            parent = workspace.preparation.owner_task
            assert parent.cancelled()
            store._reap()
            assert ticket.attempt_id not in workspace.tasks
            receipt_callback = next(args for args in callbacks if args[2] is not parent)
            await original_done(*receipt_callback)
            assert workspace.preparation.state == "running"  # superseded receipt cannot kill parent
            await original_done(workspace.preparation.request, workspace.preparation, parent)
            status = await store.preparation_status(ticket.session_handle, ticket.attempt_id)
            assert status.phase == "cancelled" and status.code == "cancelled"
            await store.sweep()
            assert store._heavy is None and not store._pdf_pending
        finally: await store.shutdown()
    asyncio.run(scenario())


@pytest.mark.parametrize("control", ["cancel", "end"])
def test_large_coalesced_body_yields_for_controls_and_holds_capacity(tmp_path, monkeypatch, control):
    from backend.app import preparation as transport
    async def scenario():
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        raw = owned_pdf(MAX_INPUT_BYTES)
        units, handles, release, cleaning = [], set(), asyncio.Event(), asyncio.Event()
        write = transport.write_chunk
        async def bounded_delayed_write(output, unit):
            units.append(len(unit))
            handles.add(id(output))
            await asyncio.sleep(.002)
            await write(output, unit)
        monkeypatch.setattr(transport, "write_chunk", bounded_delayed_write)
        original_release = store._release_upload
        async def delayed_release(request, directory):
            cleaning.set()
            await release.wait()
            return await original_release(request, directory)
        monkeypatch.setattr(store, "_release_upload", delayed_release)
        try:
            ticket = await store.register_preparation(registration(raw))
            caller = asyncio.create_task(store.upload_preparation(ticket.session_handle, ticket.attempt_id, [], receiver(raw, chunk=len(raw))))
            async with asyncio.timeout(1):
                while store._workspaces[ticket.session_handle].preparation.received_bytes == 0:
                    await asyncio.sleep(.001)
            status, heartbeat = await asyncio.wait_for(asyncio.gather(
                store.preparation_status(ticket.session_handle, ticket.attempt_id), store.heartbeat(ticket.session_handle)), .1)
            assert status.phase == "checking" and 0 < status.received_bytes < len(raw)
            assert heartbeat.status == "renewed"
            if control == "cancel":
                cancelled = await asyncio.wait_for(store.preparation_status(ticket.session_handle, ticket.attempt_id, cancel=True), .1)
                assert cancelled.phase == "cancelled" and cancelled.code == "cancelled"
            else:
                assert (await asyncio.wait_for(store.end(ticket.session_handle), .1)).status == "ended"
            await asyncio.wait_for(cleaning.wait(), .1)
            assert store._heavy is not None and store._pdf_pending
            assert (await store.register_preparation(registration(raw))).code == "busy"
            assert max(units) <= transport.WRITE_UNIT_BYTES and len(handles) == 1
            release.set()
            assert (await caller).code == "cancelled"
            await store.sweep()
            assert store._heavy is None and not store._pdf_pending
            assert not list((tmp_path / "scratch").iterdir())
        finally:
            release.set()
            await store.shutdown()
    asyncio.run(scenario())


def test_partial_receipt_cleanup_failure_retains_capacity_preserves_other_content(tmp_path, monkeypatch):
    async def scenario():
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        fail = [True]
        release = store._pdf_scratch.release
        def failed_delete(directory):
            if fail[0]: raise PermissionError("owned fixture deletion failure")
            release(directory)
        raw = owned_pdf()
        entered, finish = asyncio.Event(), asyncio.Event()
        calls = 0
        async def partial():
            nonlocal calls
            calls += 1
            if calls == 1: return {"type": "http.request", "body": raw[:10], "more_body": True}
            entered.set()
            await finish.wait()
            return {"type": "http.disconnect"}
        try:
            other = await store.create(CreateSessionRequest(documentId="strategisk-ledelse-v2", language="nb", detail="brief", acknowledged=True))
            await store.start_summary(other.session_handle)
            await settle(store, other.session_handle)
            accepted = store._workspaces[other.session_handle].summary.model_dump()
            ticket = await store.register_preparation(registration(raw))
            caller = asyncio.create_task(store.upload_preparation(ticket.session_handle, ticket.attempt_id, [], partial))
            await entered.wait()
            assert (await store.preparation_status(ticket.session_handle, ticket.attempt_id)).received_bytes == 10
            monkeypatch.setattr(store._pdf_scratch, "release", failed_delete)
            finish.set()
            assert (await caller).code == "cleanup"
            await settle(store, ticket.session_handle)
            status = await store.preparation_status(ticket.session_handle, ticket.attempt_id)
            assert status.phase == "failed" and status.code == "cleanup" and status.received_bytes == 10
            request = store._workspaces[ticket.session_handle].preparation.request
            assert store._heavy == request and request in store._pdf_pending
            assert (store._pdf_pending[request] / "input.pdf").read_bytes() == raw[:10]
            await store.end(ticket.session_handle)
            await store.sweep()
            assert ticket.session_handle in store._workspaces and len(store._workspaces) == 2
            assert (await store.register_preparation(registration(raw))).code == "busy"
            assert store._workspaces[other.session_handle].summary.model_dump() == accepted
            fail[0] = False
            await store.sweep()
            assert store._heavy is None and not store._pdf_pending and ticket.session_handle not in store._workspaces
            assert store._workspaces[other.session_handle].summary.model_dump() == accepted
            assert (await store.register_preparation(registration(raw))).status == "registered"
        finally:
            fail[0] = False
            finish.set()
            await store.shutdown()
    asyncio.run(scenario())


def test_complete_candidate_metadata_publish_together_after_cleanup(tmp_path, monkeypatch):
    async def scenario():
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        release = store._pdf_scratch.release
        observed = []
        ticket = None
        def inspect_release(directory):
            preparation = store._workspaces[ticket.session_handle].preparation
            observed.append((preparation.state, preparation.candidate, store._heavy))
            release(directory)
        monkeypatch.setattr(store._pdf_scratch, "release", inspect_release)
        try:
            raw = owned_pdf()
            ticket = await store.register_preparation(registration(raw))
            await store.upload_preparation(ticket.session_handle, ticket.attempt_id, [], receiver(raw))
            await settle(store, ticket.session_handle)
            preparation = store._workspaces[ticket.session_handle].preparation
            assert observed == [("assessing", None, preparation.request)]
            status = await store.preparation_status(ticket.session_handle, ticket.attempt_id)
            assert status.phase == "source-ready" and status.page_count == len(preparation.scope.pages) == 1
            assert status.received_bytes == len(raw) and status.code is None
            assert store._heavy is None and not store._pdf_pending
        finally: await store.shutdown()
    asyncio.run(scenario())


def test_request_cancel_after_handoff_preserves_independent_parent(tmp_path, monkeypatch):
    async def scenario():
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        handoff, request_return, parent_entered, parent_release = (asyncio.Event() for _ in range(4))
        original = store._receive_preparation
        async def delayed_return(*args):
            result = await original(*args)
            handoff.set()
            await request_return.wait()
            return result
        async def extraction(directory, request, *, invalidate):
            parent_entered.set()
            await parent_release.wait()
            return PdfResult(request.session, request.attempt, (PhysicalPage(1, "Useful text"),))
        monkeypatch.setattr(store, "_receive_preparation", delayed_return)
        monkeypatch.setattr(sessions, "extract_pdf", extraction)
        try:
            raw = owned_pdf()
            ticket = await store.register_preparation(registration(raw))
            caller = asyncio.create_task(store.upload_preparation(ticket.session_handle, ticket.attempt_id, [], receiver(raw)))
            await handoff.wait()
            await parent_entered.wait()
            preparation = store._workspaces[ticket.session_handle].preparation
            parent = preparation.owner_task
            caller.cancel()
            with pytest.raises(asyncio.CancelledError): await caller
            assert not parent.done() and not parent.cancelling() and preparation.state == "running"
            # An old receipt wrapper can itself be cancelled after transfer. Its
            # delayed callback must not invalidate the replacement parent.
            receipt = next(task for task in asyncio.all_tasks()
                           if task.get_coro().cr_code.co_name == "delayed_return")
            receipt.cancel()
            await asyncio.gather(receipt, return_exceptions=True)
            await store._pdf_done(preparation.request, preparation, receipt)
            assert preparation.owner_task is parent and preparation.state == "running"
            request_return.set()
            parent_release.set()
            await settle(store, ticket.session_handle)
            assert preparation.scope is not None and preparation.state == "source-ready"
        finally:
            request_return.set()
            parent_release.set()
            await store.shutdown()
    asyncio.run(scenario())


@pytest.mark.parametrize("timeout", [False, True])
def test_coalesced_receipt_complete_metadata_and_admission_deadline(tmp_path, monkeypatch, timeout):
    from backend.app import preparation as transport
    async def scenario():
        if timeout: monkeypatch.setattr(sessions, "PDF_REGISTRATION_SECONDS", .06)
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        raw = owned_pdf(MAX_INPUT_BYTES)
        write, units, handles = transport.write_chunk, [], set()
        async def delayed_write(output, unit):
            units.append(len(unit))
            handles.add(id(output))
            await asyncio.sleep(.002)
            await write(output, unit)
        monkeypatch.setattr(transport, "write_chunk", delayed_write)
        try:
            ticket = await store.register_preparation(registration(raw))
            caller = asyncio.create_task(store.upload_preparation(ticket.session_handle, ticket.attempt_id, [], receiver(raw, chunk=len(raw))))
            samples = []
            async with asyncio.timeout(5):
                while not caller.done():
                    heartbeat, status = await asyncio.wait_for(asyncio.gather(store.heartbeat(ticket.session_handle),
                        store.preparation_status(ticket.session_handle, ticket.attempt_id)), .1)
                    assert heartbeat.status == "renewed"
                    samples.append(status.received_bytes)
                    await asyncio.sleep(.005)
            result = await caller
            await settle(store, ticket.session_handle)
            status = await store.preparation_status(ticket.session_handle, ticket.attempt_id)
            assert samples == sorted(samples) and any(0 < value < len(raw) for value in samples)
            assert max(units) == transport.WRITE_UNIT_BYTES and len(handles) == 1
            if timeout:
                assert result.code == "timeout" and status.phase == "failed" and status.code == "timeout"
                assert 0 < status.received_bytes < len(raw)
            else:
                assert result.phase == "extracting" and status.phase == "source-ready"
                assert status.received_bytes == len(raw) and status.page_count == 1
            assert store._heavy is None and not store._pdf_pending
        finally: await store.shutdown()
    asyncio.run(scenario())


@pytest.mark.parametrize("orphan_count", [1, 2])
def test_verified_startup_orphans_hold_workspace_and_heavy_capacity_until_deleted(tmp_path, monkeypatch, orphan_count):
    import json
    import psutil
    async def scenario():
        scratch = tmp_path / "scratch"
        scratch.mkdir()
        jobs = []
        for index in range(orphan_count):
            job = scratch / f"job-owned-orphan-{index}"
            job.mkdir()
            (job / "owner.json").write_text(json.dumps({"pid": psutil.Process().pid, "created": 1.0}))
            (job / "input.pdf").write_bytes(b"owned leftover synthetic bytes")
            jobs.append(job)
        store = SessionStore(pdf_scratch=scratch)
        original_delete, fail = store._pdf_scratch._delete, [True]
        def deletion(directory):
            if fail[0]: raise PermissionError("owned startup deletion failure")
            original_delete(directory)
        monkeypatch.setattr(store._pdf_scratch, "_delete", deletion)
        await store.start()
        try:
            assert store._startup_orphans() == set(jobs)
            demo_request = CreateSessionRequest(documentId="strategisk-ledelse-v2", language="nb", detail="brief", acknowledged=True)
            demo = None
            if orphan_count == 1:
                demo = await store.create(demo_request)
                assert demo.status == "created"
                assert (await store.start_summary(demo.session_handle)).code == "capacity"
            assert (await store.create(demo_request)).code == "capacity"
            assert (await store.register_preparation(registration(owned_pdf()))).code == "busy"
            await store.sweep()
            assert all((job / "input.pdf").exists() for job in jobs)
            assert store._startup_orphans() == set(jobs)
            # A current pending directory already counts via its existing
            # workspace and reservation, even if a retry set contains it too.
            request = sessions.PdfRequest("a" * 43, "b" * 43)
            store._pdf_pending[request] = jobs[0]
            assert len(store._startup_orphans()) == orphan_count - 1
            del store._pdf_pending[request]
            fail[0] = False
            await store.sweep()
            assert not store._startup_orphans() and all(not job.exists() for job in jobs)
            assert (await store.register_preparation(registration(owned_pdf()))).status == "registered"
            if demo:
                assert store._workspaces[demo.session_handle].active
        finally:
            fail[0] = False
            await store.shutdown()
    asyncio.run(scenario())
