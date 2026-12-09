import asyncio
from pathlib import Path
import secrets

import pytest

from backend.app import sessions
from backend.app.pdf_ipc import PdfFailure, PdfRequest, PdfResult, PhysicalPage
from backend.app.contracts import CreateSessionRequest
from backend.app.sessions import SessionStore, LEASE_SECONDS
from backend.tests.test_pdf_worker import pdf


def test_same_authority_registration_handoff_and_current_only(tmp_path):
    async def scenario():
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        original = tmp_path / "original.pdf"
        pdf(original, pages=2)
        before = original.read_bytes()
        try:
            request = await store.register_pdf()
            with pytest.raises(PdfFailure, match="busy"): await store.register_pdf()
            wrong = PdfRequest(secrets.token_urlsafe(32), request.attempt)
            with pytest.raises(PdfFailure, match="unavailable"): await store.run_pdf(wrong, original)
            result = await store.run_pdf(request, original)
            assert result.pages == (PhysicalPage(1, ""), PhysicalPage(2, ""))
            assert original.read_bytes() == before and store._heavy is None
            assert not list((tmp_path / "scratch").iterdir())
            assert store._workspaces[request.session].summary is None
            with pytest.raises(PdfFailure, match="unavailable"): await store.run_pdf(request, original)
            await store.end(request.session)
            with pytest.raises(PdfFailure, match="unavailable"): await store.register_pdf(request.session)
        finally: await store.shutdown()
    asyncio.run(scenario())


def test_controls_invalidation_capacity_until_actual_release(tmp_path, monkeypatch):
    async def scenario():
        started, cleanup, released = asyncio.Event(), asyncio.Event(), asyncio.Event()
        async def delayed(directory, request, *, invalidate):
            started.set()
            try: await asyncio.Event().wait()
            except asyncio.CancelledError:
                cleanup.set()
                await released.wait()
                raise
        monkeypatch.setattr(sessions, "extract_pdf", delayed)
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        source = tmp_path / "original.pdf"
        pdf(source)
        try:
            first = await store.register_pdf()
            running = asyncio.create_task(store.run_pdf(first, source))
            await started.wait()
            other = await store.create(CreateSessionRequest(documentId="strategisk-ledelse-v2", language="nb", detail="brief", acknowledged=True))
            assert other.status == "created"
            assert (await store.heartbeat(first.session)).status == "renewed"
            assert (await store.start_summary(other.session_handle)).code == "capacity"
            await store.end(first.session)
            await cleanup.wait()
            assert not store._workspaces[first.session].active
            assert store._heavy == first and len(store._workspaces) == 2
            assert (await store.heartbeat(other.session_handle)).status == "renewed"
            with pytest.raises(PdfFailure, match="busy"): await store.register_pdf()
            released.set()
            with pytest.raises(asyncio.CancelledError): await running
            await store.sweep()
            assert store._heavy is None and first.session not in store._workspaces
            assert not list((tmp_path / "scratch").iterdir()) and source.exists()
            assert (await store.start_summary(other.session_handle)).status == "loading"
        finally:
            released.set()
            await store.shutdown()
    asyncio.run(scenario())


def test_expiry_registration_and_stale_results_preserve_unrelated_state(tmp_path, monkeypatch):
    async def scenario():
        now = [0.0]
        store = SessionStore(clock=lambda: now[0], pdf_scratch=tmp_path / "scratch")
        await store.start()
        try:
            request = await store.register_pdf()
            now[0] = 30
            with pytest.raises(PdfFailure, match="unavailable"): await store.run_pdf(request, tmp_path / "never-read")
            assert store._heavy is None
            request = await store.register_pdf(request.session)
            now[0] += LEASE_SECONDS
            await store.sweep()
            assert request.session not in store._workspaces and store._heavy is None
        finally: await store.shutdown()
    asyncio.run(scenario())


def test_abandoned_registration_clock_releases(tmp_path, monkeypatch):
    async def scenario():
        monkeypatch.setattr(sessions, "PDF_REGISTRATION_SECONDS", .02)
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        try:
            request = await store.register_pdf()
            await asyncio.sleep(.04)
            assert store._heavy is None
            assert store._workspaces[request.session].preparation.state == "invalidated"
        finally: await store.shutdown()
    asyncio.run(scenario())


def test_cleanup_failure_holds_both_capacities_until_retry(tmp_path, monkeypatch):
    async def scenario():
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        source = tmp_path / "original.pdf"
        pdf(source)
        release = store._pdf_scratch.release
        failing = [True]
        def release_later(directory):
            if failing[0]: raise PermissionError("owned synthetic failure")
            release(directory)
        monkeypatch.setattr(store._pdf_scratch, "release", release_later)
        try:
            request = await store.register_pdf()
            with pytest.raises(PdfFailure, match="cleanup"): await store.run_pdf(request, source)
            await store.end(request.session)
            await store.sweep()
            assert request.session in store._workspaces and store._heavy == request
            with pytest.raises(PdfFailure, match="busy"): await store.register_pdf()
            failing[0] = False
            await store.sweep()
            assert store._heavy is None and request.session not in store._workspaces
            assert not list((tmp_path / "scratch").iterdir())
        finally:
            failing[0] = False
            await store.shutdown()
    asyncio.run(scenario())


def test_real_plain_text_unicode_whitespace_and_empty_slot(tmp_path):
    from pypdf import PdfWriter
    from pypdf.generic import DictionaryObject, NameObject, DecodedStreamObject
    async def scenario():
        source = tmp_path / "synthetic-text.pdf"
        writer = PdfWriter()
        page = writer.add_blank_page(width=300, height=300)
        font = DictionaryObject({NameObject("/Type"): NameObject("/Font"), NameObject("/Subtype"): NameObject("/Type1"),
                                 NameObject("/BaseFont"): NameObject("/Helvetica"), NameObject("/Encoding"): NameObject("/WinAnsiEncoding")})
        page[NameObject("/Resources")] = DictionaryObject({NameObject("/Font"): DictionaryObject({NameObject("/F1"): writer._add_object(font)})})
        stream = DecodedStreamObject()
        stream.set_data(b"BT /F1 12 Tf 30 250 Td (  Owned caf\\351  text  ) Tj ET")
        page[NameObject("/Contents")] = writer._add_object(stream)
        writer.add_blank_page(width=300, height=300)
        with source.open("wb") as output: writer.write(output)
        before = source.read_bytes()
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        try:
            request = await store.register_pdf()
            result = await store.run_pdf(request, source)
            assert result.pages == (PhysicalPage(1, "  Owned café  text  "), PhysicalPage(2, ""))
            assert source.read_bytes() == before and not list((tmp_path / "scratch").iterdir())
        finally: await store.shutdown()
    asyncio.run(scenario())


def test_actual_thirty_second_sweep_stops_expired_child_within_release_target(tmp_path, monkeypatch):
    """Real sweep interval + real child; lease clock advances without a 30-minute wait."""
    from backend.app import pdf_jobs
    async def scenario():
        now = [0.0]
        launched = asyncio.Event()
        children = []
        original = asyncio.create_subprocess_exec
        async def launch(*args, **kwargs):
            child = await original(*args, **kwargs)
            children.append(child)
            launched.set()
            return child
        monkeypatch.setattr(asyncio, "create_subprocess_exec", launch)
        worker = tmp_path / "owned_hang.py"
        worker.write_text("import time; time.sleep(60)")
        monkeypatch.setattr(pdf_jobs, "WORKER", worker)
        # Independent deadline is already exercised at its real fixed 30 seconds;
        # extend only this test seam so the real maintenance sweep is the stopper.
        monkeypatch.setattr(pdf_jobs, "LIFETIME_SECONDS", 60)
        store = SessionStore(clock=lambda: now[0], pdf_scratch=tmp_path / "scratch")
        await store.start()
        source = tmp_path / "original.pdf"
        pdf(source)
        started = asyncio.get_running_loop().time()
        try:
            request = await store.register_pdf()
            running = asyncio.create_task(store.run_pdf(request, source))
            await launched.wait()
            now[0] = LEASE_SECONDS
            with pytest.raises(asyncio.CancelledError):
                await asyncio.wait_for(running, timeout=35)
            elapsed = asyncio.get_running_loop().time() - started
            assert 29 <= elapsed < 35
            assert children[0].returncode is not None
            assert store._heavy is None and not list((tmp_path / "scratch").iterdir())
            assert source.exists()
            await store.sweep()
            assert request.session not in store._workspaces
        finally: await store.shutdown()
    asyncio.run(scenario())


def test_delayed_stale_completion_cannot_restore_ended_workspace(tmp_path, monkeypatch):
    async def scenario():
        started = asyncio.Event()
        async def stale(directory, request, *, invalidate):
            started.set()
            try: await asyncio.Event().wait()
            except asyncio.CancelledError:
                return PdfResult(request.session, request.attempt, (PhysicalPage(1, "owned stale text"),))
        monkeypatch.setattr(sessions, "extract_pdf", stale)
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        source = tmp_path / "original.pdf"
        pdf(source)
        try:
            request = await store.register_pdf()
            running = asyncio.create_task(store.run_pdf(request, source))
            await started.wait()
            await store.end(request.session)
            with pytest.raises((PdfFailure, asyncio.CancelledError)): await running
            await store.sweep()
            assert request.session not in store._workspaces and store._heavy is None
            assert not list((tmp_path / "scratch").iterdir())
        finally: await store.shutdown()
    asyncio.run(scenario())


def test_caller_cancel_before_owned_task_starts_releases_registration(tmp_path):
    async def scenario():
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        try:
            request = await store.register_pdf()
            running = asyncio.create_task(store.run_pdf(request, tmp_path / "never-read"))
            await asyncio.sleep(0)
            await store.cancel_pdf(request)
            with pytest.raises(asyncio.CancelledError): await running
            await asyncio.sleep(0)
            assert store._heavy is None and not store._pdf_pending
        finally: await store.shutdown()
    asyncio.run(scenario())


def test_two_caller_cancellations_under_held_lock_finish_owned_cleanup(tmp_path, monkeypatch):
    async def scenario():
        entered = asyncio.Event()
        async def hanging(directory, request, *, invalidate):
            entered.set()
            await asyncio.Event().wait()
        monkeypatch.setattr(sessions, "extract_pdf", hanging)
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        source = tmp_path / "source.pdf"
        pdf(source)
        try:
            request = await store.register_pdf()
            caller = asyncio.create_task(store.run_pdf(request, source))
            await entered.wait()
            await store._lock.acquire()
            try:
                caller.cancel()
                await asyncio.sleep(0)
                caller.cancel()
                await asyncio.sleep(0)
                assert not caller.done() and store._heavy == request
            finally: store._lock.release()
            with pytest.raises(asyncio.CancelledError): await caller
            assert store._heavy is None and not store._pdf_pending
            assert not list((tmp_path / "scratch").iterdir())
            assert store._workspaces[request.session].preparation.state == "invalidated"
        finally: await store.shutdown()
    asyncio.run(scenario())


def test_fifo_input_rejected_without_blocking_controls(tmp_path):
    import os
    if not hasattr(os, "mkfifo"): pytest.skip("POSIX FIFO; Windows nonregular behavior requires native evidence")
    async def scenario():
        source = tmp_path / "owned-fifo"
        os.mkfifo(source)
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        try:
            request = await store.register_pdf()
            running = asyncio.create_task(store.run_pdf(request, source))
            assert (await asyncio.wait_for(store.heartbeat(request.session), .5)).status == "renewed"
            with pytest.raises(PdfFailure, match="unsupported"):
                await asyncio.wait_for(running, .5)
            assert store._heavy is None and not store._pdf_pending
        finally: await store.shutdown()
    asyncio.run(scenario())


def test_marker_write_and_rollback_failure_retain_capacity_for_retry(tmp_path, monkeypatch):
    async def scenario():
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        original_release = store._pdf_scratch.release
        def marker_fails(directory): raise PermissionError("owned marker failure")
        def delete_fails(directory): raise PermissionError("owned rollback failure")
        monkeypatch.setattr(store._pdf_scratch, "write_owner", marker_fails)
        monkeypatch.setattr(store._pdf_scratch, "release", delete_fails)
        try:
            request = await store.register_pdf()
            with pytest.raises(PdfFailure, match="cleanup"):
                await store.run_pdf(request, tmp_path / "never-opened")
            await store.end(request.session)
            assert request in store._pdf_pending and store._heavy == request
            assert request.session in store._workspaces
            assert store._pdf_scratch.owned == set(store._pdf_pending.values())
            monkeypatch.setattr(store._pdf_scratch, "release", original_release)
            await store.sweep()
            assert not store._pdf_pending and store._heavy is None
            assert request.session not in store._workspaces and not list((tmp_path / "scratch").iterdir())
        finally:
            monkeypatch.setattr(store._pdf_scratch, "release", original_release)
            await store.shutdown()
    asyncio.run(scenario())


@pytest.mark.parametrize("owner", [[], None, 4, {"pid": 1, "created": True}, {"pid": 0, "created": 1},
                                  {"pid": True, "created": 1}, {"pid": 1, "created": "1"},
                                  {"pid": 1, "created": float("nan")}, {"pid": 1, "created": -1},
                                  {"pid": 1, "created": float("inf")}, {"pid": 10**100, "created": 1},
                                  {"pid": 1, "created": 10**100}, {"pid": 1},
                                  {"pid": 1, "created": 1, "extra": 2}])
def test_malformed_orphan_markers_never_authorize_deletion(tmp_path, owner):
    import json
    from backend.app.pdf_scratch import PdfScratch
    root = tmp_path / "scratch"
    job = root / "job-malformed"
    job.mkdir(parents=True)
    (job / "owner.json").write_text(json.dumps(owner))
    (job / "input.pdf").write_bytes(b"owned preservation sentinel")
    scratch = PdfScratch(root)
    scratch.start()
    scratch.retry_orphans()
    assert (job / "input.pdf").exists() and not scratch.orphans


def test_live_owner_preserved_and_partial_orphan_cleanup_survives_restart(tmp_path, monkeypatch):
    import json
    import psutil
    from backend.app.pdf_scratch import PdfScratch
    root = tmp_path / "scratch"
    scratch = PdfScratch(root)
    scratch.start()
    live = scratch.allocate()
    scratch.write_owner(live)
    (live / "input.pdf").write_bytes(b"owned live copy")
    orphan = root / "job-dead"
    orphan.mkdir()
    # Current PID with a different positive creation time is a replaced identity.
    (orphan / "owner.json").write_text(json.dumps({"pid": psutil.Process().pid, "created": 1.0}))
    (orphan / "early.bin").write_bytes(b"owned first-deleted payload")
    (orphan / "input.pdf").write_bytes(b"owned orphan copy")
    unlink = Path.unlink
    fail = [True]
    def delayed(path, *args, **kwargs):
        if path == orphan / "input.pdf" and fail[0]: raise PermissionError("owned transient deletion failure")
        return unlink(path, *args, **kwargs)
    monkeypatch.setattr(Path, "unlink", delayed)
    scratch.start()
    assert orphan in scratch.orphans and (orphan / "owner.json").exists()
    assert not (orphan / "early.bin").exists()
    assert (orphan / "input.pdf").exists() and (live / "input.pdf").exists()
    # A restarted authority can still verify the marker after partial deletion.
    restarted = PdfScratch(root)
    restarted.start()
    assert orphan in restarted.orphans
    fail[0] = False
    async def maintenance_retry():
        store = SessionStore(pdf_scratch=root)
        store._pdf_scratch = restarted
        await store.sweep()
    asyncio.run(maintenance_retry())
    assert not orphan.exists() and (live / "input.pdf").exists()
    scratch.release(live)


def test_quiz_flashcards_resume_accepted_sets_during_pdf_reservation(tmp_path):
    async def scenario():
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        try:
            created = await store.create(CreateSessionRequest(documentId="strategisk-ledelse-v2", language="nb", detail="brief", acknowledged=True))
            handle = created.session_handle
            await store.start_summary(handle)
            await asyncio.gather(*store._workspaces[handle].tasks.values())
            quiz = await store.start_quiz(handle)
            cards = await store.start_flashcard(handle)
            await asyncio.gather(*store._workspaces[handle].tasks.values())
            assert store._workspaces[handle].quiz_attempt.status == "accepted"
            assert store._workspaces[handle].flashcard_attempt.status == "accepted"
            request = await store.register_pdf()
            assert (await store.start_quiz(handle)).attempt_id == quiz.attempt_id
            assert (await store.start_flashcard(handle)).attempt_id == cards.attempt_id
            assert store._heavy == request
        finally: await store.shutdown()
    asyncio.run(scenario())


def test_failed_pdf_preserves_other_accepted_content_and_full_capacity(tmp_path):
    async def scenario():
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        try:
            other = await store.create(CreateSessionRequest(
                documentId="strategisk-ledelse-v2", language="nb", detail="brief", acknowledged=True))
            await store.start_summary(other.session_handle)
            await asyncio.gather(*store._workspaces[other.session_handle].tasks.values())
            accepted = store._workspaces[other.session_handle].summary.model_dump()
            request = await store.register_pdf()
            damaged = tmp_path / "owned-damaged.pdf"
            damaged.write_bytes(b"%PDF-1.7\nowned damaged input")
            with pytest.raises(PdfFailure, match="damaged"):
                await store.run_pdf(request, damaged)
            assert store._workspaces[other.session_handle].summary.model_dump() == accepted
            assert store._workspaces[other.session_handle].active
            assert store._heavy is None and not store._pdf_pending
            with pytest.raises(PdfFailure, match="capacity"):
                await store.register_pdf()
            assert len(store._workspaces) == 2
            await store.end(request.session)
            replacement = await store.register_pdf()
            assert replacement.session != request.session
        finally:
            await store.shutdown()
    asyncio.run(scenario())


@pytest.mark.parametrize("mode", ["malformed-map", "oversized-stdout", "noisy-stderr"])
def test_retained_failure_has_no_abandoned_raw_in_tracebacks_or_tasks(tmp_path, monkeypatch, mode):
    from backend.app import pdf_jobs
    from backend.app.pdf_ipc import MAX_IPC_BYTES
    import json
    sentinel = "OWNED_ABANDONED_RAW_SENTINEL"
    worker = tmp_path / "owned_failure.py"
    body = "import json,sys\nrequest=json.loads(sys.stdin.buffer.read())\n"
    if mode == "malformed-map":
        body += "sys.stdout.write(json.dumps({**request,'status':'complete','pageCount':2,'pages':[{'physicalPage':1,'text':" + repr(sentinel) + "}]}))"
    elif mode == "oversized-stdout":
        body += "sys.stdout.write(" + repr(sentinel) + f"*{MAX_IPC_BYTES // len(sentinel) + 1})"
    else:
        body += "sys.stderr.write(" + repr(sentinel) + "*4000);sys.stderr.flush()"
    worker.write_text(body)
    monkeypatch.setattr(pdf_jobs, "WORKER", worker)
    async def scenario():
        source = tmp_path / "source.pdf"
        pdf(source)
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        await store.start()
        retained = None
        try:
            request = await store.register_pdf()
            try: await store.run_pdf(request, source)
            except PdfFailure as failure: retained = failure
            assert retained is not None and store._heavy is None and not store._pdf_pending
            assert not list((tmp_path / "scratch").iterdir())
            seen = set()
            def inspect(value):
                if id(value) in seen: return
                seen.add(id(value))
                if isinstance(value, str): assert sentinel not in value
                elif isinstance(value, (bytes, bytearray)): assert sentinel.encode() not in value
                elif isinstance(value, BaseException):
                    inspect(value.__context__)
                    inspect(value.__cause__)
                    trace = value.__traceback__
                    while trace:
                        if "/backend/app/" in trace.tb_frame.f_code.co_filename:
                            for local in trace.tb_frame.f_locals.values(): inspect(local)
                        trace = trace.tb_next
                elif isinstance(value, dict):
                    for key, item in value.items(): inspect(key); inspect(item)
                elif isinstance(value, (tuple, list, set)):
                    for item in value: inspect(item)
                elif isinstance(value, asyncio.Task):
                    if value.done() and not value.cancelled():
                        try: item = value.result()
                        except BaseException as error: inspect(error)
                        else: inspect(item)
            inspect(retained)
            assert retained.__context__ is None and retained.__cause__ is None
            for task in store._workspaces[request.session].tasks.values(): inspect(task)
        finally: await store.shutdown()
    asyncio.run(scenario())
