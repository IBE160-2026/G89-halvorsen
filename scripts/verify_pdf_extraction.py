"""Synthetic local-only mechanical harness; no arguments/private PDFs/model calls."""
import asyncio
import json
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pypdf import PdfWriter
from pypdf.generic import DictionaryObject, NameObject, DecodedStreamObject
import uvicorn
from backend.app.sessions import SessionStore


async def verify():
    with tempfile.TemporaryDirectory(prefix="study-buddy-pdf-harness-") as temporary:
        owned = Path(temporary)
        source = owned / "synthetic.pdf"
        writer = PdfWriter()
        page = writer.add_blank_page(width=300, height=300)
        font = DictionaryObject({NameObject("/Type"): NameObject("/Font"), NameObject("/Subtype"): NameObject("/Type1"),
                                 NameObject("/BaseFont"): NameObject("/Helvetica"), NameObject("/Encoding"): NameObject("/WinAnsiEncoding")})
        page[NameObject("/Resources")] = DictionaryObject({NameObject("/Font"): DictionaryObject({NameObject("/F1"): writer._add_object(font)})})
        stream = DecodedStreamObject()
        stream.set_data(b"BT /F1 12 Tf 30 250 Td (  Owned caf\\351  text  ) Tj ET")
        page[NameObject("/Contents")] = writer._add_object(stream)
        writer.add_blank_page(width=300, height=300)
        with source.open("wb") as output:
            writer.write(output)
        original = source.read_bytes()
        store = SessionStore(pdf_scratch=owned / "scratch")
        await store.start()
        try:
            ticket = await store.register_pdf()
            result = await store.run_pdf(ticket, source)
            assert [page.physical_page for page in result.pages] == [1, 2]
            assert [page.text for page in result.pages] == ["  Owned café  text  ", ""]
            assert source.read_bytes() == original
            assert not list((owned / "scratch").iterdir())
            assert store._heavy is None
            await store.end(ticket.session)
        finally:
            await store.shutdown()
        print(json.dumps({"status": "pass", "fixture": "owned-synthetic-text-and-empty-slot",
                          "loop": type(asyncio.get_running_loop()).__name__,
                          "platform": sys.platform, "semanticAcceptance": False}))


if __name__ == "__main__":
    config = uvicorn.Config("unused", loop="asyncio", workers=1, reload=False)
    asyncio.run(verify(), loop_factory=config.get_loop_factory())
