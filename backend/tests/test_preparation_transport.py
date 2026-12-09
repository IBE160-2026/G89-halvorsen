"""Exercise complete ASGI routing without framework upload/body materialisation."""
import asyncio
import secrets

import pytest
from fastapi.testclient import TestClient
from backend.app.main import create_app
from backend.app.sessions import SessionStore
from backend.tests.test_preparation_sessions import owned_pdf, registration


def test_streamed_api_immediately_hands_off_and_status_has_no_text(tmp_path):
    raw = owned_pdf()
    store = SessionStore(pdf_scratch=tmp_path / "scratch")
    with TestClient(create_app(tmp_path, session_factory=lambda: store)) as client:
        registered = client.post("/api/study/preparations", json=registration(raw).model_dump()).json()
        assert registered["status"] == "registered"
        handle, attempt = registered["sessionHandle"], registered["attemptId"]
        headers = {"X-Study-Session": handle}
        uploaded = client.put(f"/api/study/preparations/{attempt}/pdf", headers=headers, content=(raw[n:n + 17] for n in range(0, len(raw), 17)))
        assert uploaded.json()["phase"] == "extracting"
        assert uploaded.headers["cache-control"] == "no-store"
        for _ in range(100):
            status = client.get(f"/api/study/preparations/{attempt}", headers=headers).json()
            if status["phase"] == "source-ready": break
            client.portal.call(asyncio.sleep, .01)
        assert status["phase"] == "source-ready" and status["pageCount"] == 1
        assert set(status) == {"status", "attemptId", "phase", "receivedBytes", "pageCount", "code", "lease", "notices", "recovery"}
        assert client.post("/api/study/summary", json={}, headers=headers).json()["status"] == "rejected"
        assert client.post(f"/api/study/preparations/{attempt}/cancel", json={}, headers=headers).json()["phase"] == "cancelled"
        assert client.post("/api/study/end", json={}, headers=headers).json()["status"] == "ended"
    assert not list((tmp_path / "scratch").iterdir())


def test_unknown_cross_session_duplicate_or_origin_rejection_never_reads_body(tmp_path):
    async def scenario():
        app = create_app(tmp_path, session_factory=lambda: SessionStore(pdf_scratch=tmp_path / "scratch"))
        async with app.router.lifespan_context(app):
            raw = owned_pdf()
            ticket = await app.state.sessions.register_preparation(registration(raw))
            path = f"/api/study/preparations/{ticket.attempt_id}/pdf"
            async def never_receive():
                raise AssertionError("rejected identity must not receive body")
            async def request(headers, target=path):
                sent = []
                async def send(message): sent.append(message)
                scope = {"type": "http", "asgi": {"version": "3.0", "spec_version": "2.4"}, "method": "PUT", "scheme": "http", "http_version": "1.1", "path": target, "raw_path": target.encode(), "query_string": b"", "root_path": "", "headers": headers, "server": ("127.0.0.1", 8000), "client": ("127.0.0.1", 1234)}
                await app(scope, never_receive, send)
                assert sent[0]["status"] in (200, 403)
                assert b"unavailable" in sent[1]["body"] or b"invalid-request" in sent[1]["body"]
            await request([])
            await request([(b"x-study-session", secrets.token_urlsafe(32).encode())])
            await request([(b"x-study-session", ticket.session_handle.encode()), (b"origin", b"https://invalid.example")])
            await request([(b"x-study-session", ticket.session_handle.encode())], f"/api/study/preparations/{secrets.token_urlsafe(32)}/pdf")
            await app.state.sessions.cancel_pdf(app.state.sessions._heavy)
            await request([(b"x-study-session", ticket.session_handle.encode())])
    asyncio.run(scenario())


def test_control_registration_body_remains_4096_bounded(tmp_path):
    with TestClient(create_app(tmp_path, session_factory=lambda: SessionStore(pdf_scratch=tmp_path / "scratch"))) as client:
        assert client.post("/api/study/preparations", content=b" " * 4097).status_code == 413
        bad = registration(owned_pdf()).model_dump()
        bad["filename"] = "client.pdf"
        assert client.post("/api/study/preparations", json=bad).status_code == 422
        assert client.post("/api/study/preparations", json={**registration(owned_pdf()).model_dump(), "acknowledged": False}).status_code == 422


def test_native_real_http_chunked_upload():
    from scripts.verify_pdf_upload import verify
    result = asyncio.run(verify())
    assert result["status"] == "pass" and result["transport"] == "native-http-chunked"


@pytest.mark.parametrize("phase", ["receipt", "accepted-child"])
def test_native_shutdown_releases_pending_receipt_and_detached_child(tmp_path, monkeypatch, phase):
    import socket
    import time
    import uvicorn
    from backend.app import pdf_jobs
    from backend.app.main import SHUTDOWN_DRAIN_SECONDS
    async def scenario():
        children = []
        if phase == "accepted-child":
            worker = tmp_path / "owned-hang.py"
            worker.write_text("import time; time.sleep(60)")
            monkeypatch.setattr(pdf_jobs, "WORKER", worker)
            original = asyncio.create_subprocess_exec
            async def launch(*args, **kwargs):
                child = await original(*args, **kwargs)
                children.append(child)
                return child
            monkeypatch.setattr(asyncio, "create_subprocess_exec", launch)
        store = SessionStore(pdf_scratch=tmp_path / "scratch")
        sock = socket.socket()
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
        server = uvicorn.Server(uvicorn.Config(create_app(tmp_path, session_factory=lambda: store),
            log_level="critical", access_log=False, timeout_graceful_shutdown=SHUTDOWN_DRAIN_SECONDS))
        server_task = asyncio.create_task(server.serve(sockets=[sock]))
        writer = None
        try:
            async with asyncio.timeout(5):
                while not server.started: await asyncio.sleep(.01)
            raw = owned_pdf()
            ticket = await store.register_preparation(registration(raw))
            reader, writer = await asyncio.open_connection("127.0.0.1", port)
            writer.write((f"PUT /api/study/preparations/{ticket.attempt_id}/pdf HTTP/1.1\r\n"
                f"Host: 127.0.0.1\r\nX-Study-Session: {ticket.session_handle}\r\n"
                f"Content-Length: {len(raw)}\r\n\r\n").encode() + (raw if phase == "accepted-child" else raw[:10]))
            await writer.drain()
            async with asyncio.timeout(5):
                if phase == "accepted-child":
                    response = await reader.readuntil(b"\r\n\r\n")
                    assert b"200 OK" in response
                    while not children: await asyncio.sleep(.01)
                else:
                    while store._workspaces[ticket.session_handle].preparation.state != "uploading":
                        await asyncio.sleep(.01)
            started = time.monotonic()
            server.should_exit = True
            await asyncio.wait_for(server_task, 5)
            assert time.monotonic() - started < 5
            assert not store._workspaces and store._heavy is None and not store._pdf_pending
            assert not list((tmp_path / "scratch").iterdir())
            assert all(child.returncode is not None for child in children)
        finally:
            server.should_exit = True
            if not server_task.done(): await server_task
            if writer:
                writer.close()
                await writer.wait_closed()
            sock.close()
    asyncio.run(scenario())


def test_all_transport_failures_match_generated_preparation_outcome(tmp_path):
    from backend.app.contracts import PreparationRegistrationOutcome, PreparationControlOutcome
    with TestClient(create_app(tmp_path, session_factory=lambda: SessionStore(pdf_scratch=tmp_path / "scratch"))) as client:
        registration_cases = [
            client.post("/api/study/preparations", json={}),
            client.post("/api/study/preparations", content=b"x" * 4097),
            client.post("/api/study/preparations", json=registration(owned_pdf()).model_dump(), headers={"Origin": "https://unrelated.invalid"}),
            client.post("/api/study/preparations", json=registration(owned_pdf()).model_dump(), headers={"X-Study-Session": "malformed"}),
        ]
        for response in registration_cases:
            failure = PreparationRegistrationOutcome.model_validate(response.json()).root
            assert failure.status == "failed" and failure.code == "invalid-request"
        response = client.put("/api/study/preparations/malformed/pdf", content=b"bounded")
        assert PreparationControlOutcome.model_validate(response.json()).root.code == "invalid-request"
        assert client.post("/api/study/heartbeat", json={}).json()["status"] == "rejected"


from contextlib import asynccontextmanager


@asynccontextmanager
async def native_api(tmp_path):
    import socket
    import uvicorn
    from backend.app.main import SHUTDOWN_DRAIN_SECONDS
    store = SessionStore(pdf_scratch=tmp_path / "scratch")
    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    server = uvicorn.Server(uvicorn.Config(create_app(tmp_path, session_factory=lambda: store),
        access_log=False, log_level="critical", timeout_graceful_shutdown=SHUTDOWN_DRAIN_SECONDS))
    task = asyncio.create_task(server.serve(sockets=[sock]))
    try:
        async with asyncio.timeout(5):
            while not server.started: await asyncio.sleep(.01)
        yield store, port
    finally:
        server.should_exit = True
        await asyncio.wait_for(task, 5)
        sock.close()


async def terminal_http_status(client, path, headers):
    async with asyncio.timeout(5):
        while True:
            status = (await client.get(path, headers=headers)).json()
            if status.get("phase") not in ("registered", "checking", "extracting"):
                return status
            await asyncio.sleep(.01)


@pytest.mark.parametrize("excess", [0, 1])
def test_native_http_exact_and_over_limit_streams(tmp_path, monkeypatch, excess):
    import httpx2
    from backend.app.pdf_ipc import MAX_INPUT_BYTES
    async def scenario():
        raw = owned_pdf(MAX_INPUT_BYTES + excess)
        async with native_api(tmp_path) as (store, port):
            calls = []
            original = store._run_pdf_owned_inner
            async def track(*args, **kwargs):
                calls.append(args[0])
                return await original(*args, **kwargs)
            monkeypatch.setattr(store, "_run_pdf_owned_inner", track)
            async with httpx2.AsyncClient(base_url=f"http://127.0.0.1:{port}", timeout=10) as client:
                ticket = (await client.post("/api/study/preparations", json=registration(raw).model_dump())).json()
                path = f"/api/study/preparations/{ticket['attemptId']}"
                headers = {"X-Study-Session": ticket["sessionHandle"]}
                async def chunks():
                    for offset in range(0, len(raw), 32768):
                        yield raw[offset:offset + 32768]
                        await asyncio.sleep(0)
                outcome = (await client.put(path + "/pdf", content=chunks(), headers=headers)).json()
                status = await terminal_http_status(client, path, headers)
                if excess:
                    assert outcome == {"status": "failed", "code": "input-limit"}
                    assert status["phase"] == "failed" and status["code"] == "input-limit"
                    assert status["receivedBytes"] == MAX_INPUT_BYTES and calls == []
                else:
                    assert outcome["phase"] == "extracting"
                    assert status["phase"] == "source-ready" and status["pageCount"] == 1
                    assert status["receivedBytes"] == MAX_INPUT_BYTES and len(calls) == 1
                    assert (await client.put(path + "/pdf", content=b"extra", headers=headers)).json()["code"] == "unavailable"
                    assert len(calls) == 1
                assert store._heavy is None and not store._pdf_pending and not list((tmp_path / "scratch").iterdir())
    asyncio.run(scenario())


def test_native_http_truncated_length_and_extra_framed_request(tmp_path, monkeypatch):
    import httpx2
    async def response(reader):
        header = await reader.readuntil(b"\r\n\r\n")
        lengths = [line.split(b":", 1)[1].strip() for line in header.split(b"\r\n") if line.lower().startswith(b"content-length:")]
        assert len(lengths) == 1
        body = await reader.readexactly(int(lengths[0]))
        import json
        return header, json.loads(body)
    async def scenario():
        raw = owned_pdf()
        async with native_api(tmp_path) as (store, port):
            calls = []
            original = store._run_pdf_owned_inner
            async def track(*args, **kwargs):
                calls.append(args[0])
                return await original(*args, **kwargs)
            monkeypatch.setattr(store, "_run_pdf_owned_inner", track)
            async with httpx2.AsyncClient(base_url=f"http://127.0.0.1:{port}", timeout=10) as client:
                ticket = (await client.post("/api/study/preparations", json=registration(raw).model_dump())).json()
                path = f"/api/study/preparations/{ticket['attemptId']}"
                headers = {"X-Study-Session": ticket["sessionHandle"]}
                reader, writer = await asyncio.open_connection("127.0.0.1", port)
                writer.write((f"PUT {path}/pdf HTTP/1.1\r\nHost: 127.0.0.1\r\nX-Study-Session: {ticket['sessionHandle']}\r\nContent-Length: {len(raw)}\r\n\r\n").encode() + raw[:10])
                await writer.drain()
                # Wait for the server to receive this partial body before TCP EOF.
                async with asyncio.timeout(5):
                    while (await client.get(path, headers=headers)).json()["receivedBytes"] != 10:
                        await asyncio.sleep(.01)
                writer.write_eof()
                await asyncio.wait_for(reader.read(), 5)
                writer.close()
                await writer.wait_closed()
                status = await terminal_http_status(client, path, headers)
                assert status["phase"] == "failed" and status["code"] == "incomplete" and status["receivedBytes"] == 10
                assert calls == [] and store._heavy is None and not store._pdf_pending
                # Retry manually. Bytes after the first Content-Length belong to
                # the next HTTP request, whose unknown attempt has no admission.
                retry = (await client.post("/api/study/preparations", json=registration(raw).model_dump(), headers=headers)).json()
                path = f"/api/study/preparations/{retry['attemptId']}"
                unknown = secrets.token_urlsafe(32)
                reader, writer = await asyncio.open_connection("127.0.0.1", port)
                def frame(target, connection="keep-alive"):
                    return (f"PUT {target}/pdf HTTP/1.1\r\nHost: 127.0.0.1\r\nX-Study-Session: {ticket['sessionHandle']}\r\nContent-Length: {len(raw)}\r\nConnection: {connection}\r\n\r\n").encode() + raw
                writer.write(frame(path) + frame(f"/api/study/preparations/{unknown}", "close"))
                await writer.drain()
                async with asyncio.timeout(5):
                    first_header, first = await response(reader)
                    second_header, second = await response(reader)
                writer.close()
                await writer.wait_closed()
                assert b"200 OK" in first_header and first["phase"] == "extracting"
                assert b"200 OK" in second_header and second == {"status": "failed", "code": "unavailable"}
                status = await terminal_http_status(client, path, headers)
                assert status["phase"] == "source-ready" and status["receivedBytes"] == len(raw)
                assert len(calls) == 1 and len(store._workspaces) == 1
                assert store._heavy is None and not store._pdf_pending and not list((tmp_path / "scratch").iterdir())
    asyncio.run(scenario())


@pytest.mark.parametrize("phase", ["receipt", "extraction"])
def test_uploaded_parent_loss_and_actual_process_restart(tmp_path, phase):
    import json
    import os
    from pathlib import Path
    import sys
    import httpx2
    import psutil
    if os.name == "nt":
        pytest.skip("Native Windows parent-loss/restart evidence remains separate")
    # Preserve the actual 4.1 worker entrypoint/guard. Only the synthetic parser
    # operation is held after the complete owned upload, keeping this reproducible.
    app_directory = Path(__file__).resolve().parents[1] / "app"
    worker = tmp_path / "owned-held-worker.py"
    worker.write_text("import sys,time,os\nfrom pathlib import Path\n"
        f"sys.path.insert(0,{str(app_directory)!r})\nimport pdf_worker as worker\n"
        "def held(request):\n Path('child-ready').write_text(str(os.getpid()))\n time.sleep(60)\n"
        "worker.extract=held\nraise SystemExit(worker.main())\n")
    launcher = r'''
import asyncio,json,socket,sys
from pathlib import Path
import uvicorn
from backend.app import pdf_jobs
from backend.app.main import create_app,SHUTDOWN_DRAIN_SECONDS
from backend.app.sessions import SessionStore
pdf_jobs.WORKER=Path(sys.argv[2])
async def serve():
 sock=socket.socket();sock.bind(('127.0.0.1',0));port=sock.getsockname()[1]
 store=SessionStore(pdf_scratch=Path(sys.argv[1]))
 server=uvicorn.Server(uvicorn.Config(create_app(Path(sys.argv[1]),session_factory=lambda:store),access_log=False,log_level='critical',timeout_graceful_shutdown=SHUTDOWN_DRAIN_SECONDS))
 task=asyncio.create_task(server.serve(sockets=[sock]))
 while not server.started: await asyncio.sleep(.01)
 print(json.dumps({'port':port}),flush=True)
 await task
asyncio.run(serve())
'''
    async def scenario():
        scratch = tmp_path / "scratch"
        processes, connection, child_identity = [], None, None
        async def start():
            parent = await asyncio.create_subprocess_exec(sys.executable, "-c", launcher, str(scratch), str(worker),
                cwd=Path(__file__).resolve().parents[2], stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.DEVNULL)
            processes.append(parent)
            line = await asyncio.wait_for(parent.stdout.readline(), 5)
            return parent, json.loads(line)["port"]
        try:
            parent, port = await start()
            raw = owned_pdf()
            async with httpx2.AsyncClient(base_url=f"http://127.0.0.1:{port}", timeout=5) as client:
                ticket = (await client.post("/api/study/preparations", json=registration(raw).model_dump())).json()
                path = f"/api/study/preparations/{ticket['attemptId']}"
                headers = {"X-Study-Session": ticket["sessionHandle"]}
                if phase == "receipt":
                    _, connection = await asyncio.open_connection("127.0.0.1", port)
                    connection.write((f"PUT {path}/pdf HTTP/1.1\r\nHost: 127.0.0.1\r\nX-Study-Session: {ticket['sessionHandle']}\r\nContent-Length: {len(raw)}\r\n\r\n").encode() + raw[:10])
                    await connection.drain()
                    async with asyncio.timeout(5):
                        while (await client.get(path, headers=headers)).json()["receivedBytes"] != 10:
                            await asyncio.sleep(.01)
                else:
                    assert (await client.put(path + "/pdf", content=raw, headers=headers)).json()["phase"] == "extracting"
                    async with asyncio.timeout(5):
                        while not list(scratch.glob("job-*/child-ready")): await asyncio.sleep(.01)
                    pid = int(next(scratch.glob("job-*/child-ready")).read_text())
                    child_identity = psutil.Process(pid)
                    child_identity.create_time()
                jobs = list(scratch.glob("job-*"))
                assert len(jobs) == 1 and (jobs[0] / "input.pdf").exists()
                unrelated = scratch / "unrelated-cost"
                unrelated.mkdir()
                (unrelated / "keep").write_text("owned preservation sentinel")
                parent.kill()
                await asyncio.wait_for(parent.wait(), 2)
                if child_identity:
                    async with asyncio.timeout(5):
                        while child_identity.is_running() and child_identity.status() != psutil.STATUS_ZOMBIE:
                            await asyncio.sleep(.02)
                    assert not (jobs[0] / "input.pdf").exists()
            if connection:
                connection.close()
                await connection.wait_closed()
                connection = None
            restarted, new_port = await start()
            assert not list(scratch.glob("job-*")) and (unrelated / "keep").exists()
            async with httpx2.AsyncClient(base_url=f"http://127.0.0.1:{new_port}", timeout=5) as client:
                assert (await client.get(path, headers=headers)).json()["code"] == "unavailable"
                assert (await client.put(path + "/pdf", headers=headers, content=raw)).json()["code"] == "unavailable"
                assert not list(scratch.glob("job-*"))
                fresh = (await client.post("/api/study/preparations", json=registration(raw).model_dump())).json()
                assert fresh["status"] == "registered" and fresh["sessionHandle"] != ticket["sessionHandle"]
                fresh_headers = {"X-Study-Session": fresh["sessionHandle"]}
                assert (await client.post("/api/study/end", headers=fresh_headers, json={})).json()["status"] == "ended"
                assert (unrelated / "keep").exists() and not list(scratch.glob("job-*"))
        finally:
            if connection:
                connection.close()
                await connection.wait_closed()
            for process in processes:
                if process.returncode is None:
                    process.terminate()
                    await asyncio.wait_for(process.wait(), 5)
            if child_identity and child_identity.is_running() and child_identity.status() != psutil.STATUS_ZOMBIE:
                child_identity.kill()
    asyncio.run(scenario())
