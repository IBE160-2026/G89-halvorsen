"""Fresh isolated interpreter entrypoint; never import application assembly.

Only fixed owned cwd/input.pdf and a <=512-byte versioned stdin request are used.
"""
import os
from pathlib import Path
import sys
import threading
import time

# -I deliberately excludes cwd/PYTHONPATH. Add only this app-owned code directory.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pdf_ipc import (PdfFailure, PdfRequest, PdfResult, PhysicalPage, PageDiagnostic, MAX_INPUT_BYTES,
                     MAX_PAGES, MAX_CODEPOINTS, LIFETIME_SECONDS, encode, error_payload, decode, validate_owner)


def install_boundary():
    def audit(event, _args):
        if event.startswith(("socket.", "subprocess.", "os.system", "os.exec", "os.spawn")):
            raise PermissionError("Extraction operation denied")
    sys.addaudithook(audit)


def guard(expected, started):
    # Independent of parser progress/GIL-safe blocking I/O; os._exit skips parser finally.
    import psutil
    try:
        parent, created = expected["pid"], expected["created"]
        owner = psutil.Process(parent)
        while time.monotonic() - started < LIFETIME_SECONDS:
            if os.getppid() != parent or not owner.is_running() or owner.create_time() != created:
                break
            time.sleep(.1)
    except (psutil.Error, OSError):
        pass
    # This worker owns only its fixed input copy. Startup scavenging owns the directory.
    try:
        Path("input.pdf").unlink(missing_ok=True)
    finally:
        os._exit(70)


def extract(request):
    from pypdf import PdfReader
    import logging
    # Parser messages can contain source payloads. No raw diagnostic logging.
    logging.disable(logging.CRITICAL)
    try:
        with open("input.pdf", "rb") as source:
            size = os.fstat(source.fileno()).st_size
            if size > MAX_INPUT_BYTES:
                raise PdfFailure("input-limit")
            if source.read(5) != b"%PDF-":
                raise PdfFailure("unsupported")
            source.seek(0)
            reader = PdfReader(source, strict=True)
            if reader.is_encrypted:
                raise PdfFailure("protected")
            count = len(reader.pages)
            if not 1 <= count <= MAX_PAGES:
                raise PdfFailure("page-limit")
            pages, total = [], 0
            for index, page in enumerate(reader.pages, 1):
                # Inspect only operators delivered by this same extraction pass.
                image_seen = False
                form_depth = 0
                def observe(operator, operands, cm, tm):
                    nonlocal image_seen, form_depth
                    if form_depth:
                        if operator == b"Do":
                            form_depth += 1
                        return
                    if operator == b"INLINE IMAGE":
                        image_seen = True
                    elif operator == b"Do" and operands:
                        resources = page.get("/Resources", {})
                        resources = resources.get_object() if hasattr(resources, "get_object") else resources
                        objects = resources.get("/XObject", {}).get_object() if "/XObject" in resources else {}
                        obj = objects.get(operands[0])
                        if obj is not None:
                            subtype = obj.get_object().get("/Subtype")
                            if subtype == "/Image":
                                image_seen = True
                            elif subtype == "/Form":
                                form_depth = 1
                def after(operator, operands, cm, tm):
                    nonlocal form_depth
                    # pypdf invokes after for the outer Do only after returning
                    # from recursive Form extraction. Nested Do names are ignored.
                    if operator == b"Do" and form_depth:
                        form_depth -= 1
                text = page.extract_text(extraction_mode="plain", visitor_operand_before=observe, visitor_operand_after=after)
                if type(text) is not str:
                    raise PdfFailure("decode")
                try:
                    text.encode("utf-8", errors="strict")
                except UnicodeError:
                    raise PdfFailure("decode") from None
                total += len(text)
                if total > MAX_CODEPOINTS:
                    raise PdfFailure("text-limit")
                diagnostics = [PageDiagnostic("image")] if image_seen else []
                # A NUL/control in an extracted line is concretely unreadable;
                # exclude that entire located line, never infer word repair/order.
                offset, overflow = 0, False
                for line in text.splitlines(keepends=True):
                    if any(ord(c) < 32 and not c.isspace() for c in line):
                        if len(diagnostics) < 128:
                            diagnostics.append(PageDiagnostic("unsafe-span", offset, offset + len(line)))
                        else:
                            overflow = True
                    offset += len(line)
                if overflow:
                    diagnostics = ([PageDiagnostic("image")] if image_seen else []) + [PageDiagnostic("unsafe-span", 0, len(text))]
                pages.append(PhysicalPage(index, text, tuple(diagnostics)))
            return PdfResult(request.session, request.attempt, tuple(pages)).payload()
    except PdfFailure:
        raise
    except UnicodeError:
        raise PdfFailure("decode") from None
    except Exception:
        raise PdfFailure("damaged") from None


def main():
    started = time.monotonic()
    install_boundary()
    try:
        marker = Path("owner.json")
        if marker.is_symlink() or not marker.is_file() or marker.stat().st_size > 512:
            return 70
        expected = validate_owner(decode(marker.read_bytes(), 512))
    except Exception:
        return 70
    threading.Thread(target=guard, args=(expected, started), daemon=True).start()
    try:
        request = PdfRequest.parse(sys.stdin.buffer.read(513))
    except Exception:
        return 65
    try:
        payload = encode(extract(request))
    except PdfFailure as error:
        payload = encode(error_payload(request, error.code))
    except Exception:
        payload = encode(error_payload(request, "worker"))
    try:
        sys.stdout.buffer.write(payload)
        sys.stdout.buffer.flush()
    except OSError:
        return 74
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
