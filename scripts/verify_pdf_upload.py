"""Fixed owned synthetic native HTTP lifecycle probe; accepts no document argument.

Generated material is test-only: no personal/final-demo source, provider call,
semantic source acceptance or retained evaluation evidence is authorized here.
"""
import asyncio
import hashlib
import io
import json
from pathlib import Path
import socket
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import httpx2 as httpx
from pypdf import PdfWriter
import uvicorn
from backend.app.main import create_app, SHUTDOWN_DRAIN_SECONDS
from backend.app.sessions import SessionStore


async def verify():
    with tempfile.TemporaryDirectory(prefix="study-buddy-upload-harness-") as temporary:
        owned = Path(temporary)
        stream, writer = io.BytesIO(), PdfWriter()
        writer.add_blank_page(width=100, height=100)
        writer.add_blank_page(width=100, height=100)
        writer.write(stream)
        raw = stream.getvalue()
        source = owned / "owned-synthetic.pdf"
        source.write_bytes(raw)
        store = SessionStore(pdf_scratch=owned / "scratch")
        sock = socket.socket()
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
        server = uvicorn.Server(uvicorn.Config(create_app(owned, port=port, session_factory=lambda: store),
            host="127.0.0.1", port=port, loop="asyncio", workers=1, reload=False, access_log=False, log_level="error", timeout_graceful_shutdown=SHUTDOWN_DRAIN_SECONDS))
        server_task = asyncio.create_task(server.serve(sockets=[sock]))
        try:
            async with asyncio.timeout(10):
                while not server.started:
                    if server_task.done(): await server_task
                    await asyncio.sleep(.01)
            async with httpx.AsyncClient(base_url=f"http://127.0.0.1:{port}", timeout=10) as client:
                registered = (await client.post("/api/study/preparations", json={"sourceSha256": hashlib.sha256(raw).hexdigest(), "language": "nb", "detail": "brief", "acknowledged": True})).json()
                assert registered["status"] == "registered"
                headers = {"X-Study-Session": registered["sessionHandle"]}
                path = "/api/study/preparations/" + registered["attemptId"]
                async def chunks():
                    for n in range(0, len(raw), 31):
                        yield raw[n:n + 31]
                        await asyncio.sleep(0)
                uploaded = (await client.put(path + "/pdf", headers=headers, content=chunks())).json()
                assert uploaded["phase"] == "extracting"
                async with asyncio.timeout(10):
                    while True:
                        status = (await client.get(path, headers=headers)).json()
                        if status["phase"] != "extracting": break
                        await asyncio.sleep(.01)
                assert status["phase"] == "complete" and status["pageCount"] == 2
                assert source.read_bytes() == raw
                assert store._heavy is None and not store._pdf_pending and not list((owned / "scratch").iterdir())
                candidate = store._workspaces[registered["sessionHandle"]].preparation.candidate
                assert [p.physical_page for p in candidate.pages] == [1, 2]
                assert [p.text for p in candidate.pages] == ["", ""]
                assert (await client.post(path + "/cancel", headers=headers, json={})).json()["phase"] == "cancelled"
                assert store._workspaces[registered["sessionHandle"]].preparation.candidate is None
                assert (await client.post("/api/study/end", headers=headers, json={})).json()["status"] == "ended"
                assert (await client.get(path, headers=headers)).json()["code"] == "unavailable"
        finally:
            server.should_exit = True
            await server_task
            sock.close()
        assert not store._workspaces and not list((owned / "scratch").iterdir())
    return {"status": "pass", "fixture": "owned-synthetic-two-empty-pages", "transport": "native-http-chunked",
            "platform": sys.platform, "loop": type(asyncio.get_running_loop()).__name__, "semanticAcceptance": False}


if __name__ == "__main__":
    config = uvicorn.Config("unused", loop="asyncio", workers=1, reload=False)
    print(json.dumps(asyncio.run(verify(), loop_factory=config.get_loop_factory())))
