"""Fixed owned synthetic native HTTP lifecycle probe; accepts no document argument.

Generated material is test-only: no personal/final-demo source, provider call,
representative-document quality or learning evidence is claimed here.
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
from pypdf.generic import DictionaryObject, NameObject, DecodedStreamObject, NumberObject
import uvicorn
from backend.app.main import create_app, SHUTDOWN_DRAIN_SECONDS
from backend.app.sessions import SessionStore


def synthetic_pdf():
    stream, writer = io.BytesIO(), PdfWriter()
    for index in range(3):
        page = writer.add_blank_page(width=100, height=100)
        font = DictionaryObject({NameObject('/Type'): NameObject('/Font'),
            NameObject('/Subtype'): NameObject('/Type1'), NameObject('/BaseFont'): NameObject('/Helvetica')})
        resources = DictionaryObject({NameObject('/Font'): DictionaryObject({NameObject('/F1'): writer._add_object(font)})})
        operations = b'BT /F1 10 Tf 5 50 Td (Cells use ATP for energy.) Tj ET' if index == 0 else b''
        if index != 1:
            image = DecodedStreamObject()
            image.set_data(bytes([0, 0, 0]))
            image.update({NameObject('/Type'): NameObject('/XObject'), NameObject('/Subtype'): NameObject('/Image'),
                NameObject('/Width'): NumberObject(1), NameObject('/Height'): NumberObject(1),
                NameObject('/ColorSpace'): NameObject('/DeviceRGB'), NameObject('/BitsPerComponent'): NumberObject(8)})
            resources[NameObject('/XObject')] = DictionaryObject({NameObject('/Im'): writer._add_object(image)})
            operations += b' q 1 0 0 1 5 5 cm /Im Do Q'
        page[NameObject('/Resources')] = resources
        content = DecodedStreamObject()
        content.set_data(operations)
        page[NameObject('/Contents')] = writer._add_object(content)
    writer.write(stream)
    return stream.getvalue()


async def verify(raw=None):
    with tempfile.TemporaryDirectory(prefix="study-buddy-upload-harness-") as temporary:
        owned = Path(temporary)
        synthetic = raw is None
        raw = synthetic_pdf() if synthetic else raw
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
                        if status["phase"] not in {"extracting", "assessing"}: break
                        await asyncio.sleep(.01)
                assert status["phase"] == "source-ready", status
                assert not any(key in status for key in ("text", "pages", "source", "scope"))
                assert source.read_bytes() == raw
                assert store._heavy is None and not store._pdf_pending and not list((owned / "scratch").iterdir())
                scope = store._workspaces[registered["sessionHandle"]].preparation.scope
                assert scope is not None
                if synthetic:
                    assert status["pageCount"] == 3
                    assert [p.physical_page for p in scope.original.pages] == [1, 2, 3]
                    assert [p.text for p in scope.original.pages] == ["Cells use ATP for energy.\n", "", ""]
                    assert [(n.code, n.pages) for n in scope.notices] == [("graphical-material", (1,)), ("graphical-material", (3,))]
                evidence = {"pageCount": len(scope.original.pages), "retainedCodepoints": scope.retained_codepoints,
                    "notices": [{"code": n.code, "pages": list(n.pages)} for n in scope.notices]}
                assert (await client.post(path + "/cancel", headers=headers, json={})).json()["phase"] == "cancelled"
                assert store._workspaces[registered["sessionHandle"]].preparation.scope is None
                assert (await client.post("/api/study/end", headers=headers, json={})).json()["status"] == "ended"
                assert (await client.get(path, headers=headers)).json()["code"] == "unavailable"
        finally:
            server.should_exit = True
            await server_task
            sock.close()
        assert not store._workspaces and not list((owned / "scratch").iterdir())
    return {"status": "pass", "fixture": "owned-synthetic-prose-graphics-empty-slots" if synthetic else "exact-approved-demo", "transport": "native-http-chunked",
            "platform": sys.platform, "loop": type(asyncio.get_running_loop()).__name__, "learningQualityClaim": False, **evidence}


if __name__ == "__main__":
    config = uvicorn.Config("unused", loop="asyncio", workers=1, reload=False)
    print(json.dumps(asyncio.run(verify(), loop_factory=config.get_loop_factory())))
