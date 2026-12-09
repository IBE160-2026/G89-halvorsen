"""Bounded raw transport primitives; SessionStore retains all lifecycle authority."""
import asyncio
import hashlib

from backend.app.pdf_ipc import MAX_INPUT_BYTES

MAX_METADATA_BYTES = 8192
WRITE_UNIT_BYTES = 65536


async def write_chunk(output, chunk):
    # One bounded synchronous filesystem call; kernel I/O is not interruptible.
    output.write(chunk)


class UploadRejected(Exception):
    def __init__(self, code):
        self.code = code
        super().__init__(code)


def content_length(headers):
    """Bound the separate header envelope; no filename, MIME or path grants trust."""
    if len(headers) > 64 or sum(len(k) + len(v) for k, v in headers) > MAX_METADATA_BYTES:
        raise UploadRejected("invalid-request")
    lengths = [v for k, v in headers if k.lower() == b"content-length"]
    encodings = [v for k, v in headers if k.lower() == b"content-encoding"]
    if encodings and encodings != [b"identity"]:
        raise UploadRejected("invalid-request")
    if len(lengths) > 1 or (lengths and (not lengths[0] or not lengths[0].isdigit())):
        raise UploadRejected("invalid-request")
    if lengths and len(lengths[0]) > 20:
        raise UploadRejected("invalid-request")
    length = int(lengths[0]) if lengths else None
    if length is not None and length > MAX_INPUT_BYTES:
        raise UploadRejected("input-limit")
    return length


async def receive_pdf(receive, output, *, expected_length, expected_digest, progress):
    digest, total, chunk, message = hashlib.sha256(), 0, None, None
    try:
        while True:
            message = await receive()
            if message["type"] == "http.disconnect":
                raise UploadRejected("incomplete")
            if message["type"] != "http.request":
                raise UploadRejected("invalid-request")
            chunk = message.get("body", b"")
            for offset in range(0, len(chunk), WRITE_UNIT_BYTES):
                # ASGI may coalesce a whole request. Bound each write/hash unit
                # and yield so deadlines, invalidation and controls can run.
                await asyncio.sleep(0)
                unit = memoryview(chunk)[offset:offset + WRITE_UNIT_BYTES]
                if total + len(unit) > MAX_INPUT_BYTES:
                    raise UploadRejected("input-limit")
                if expected_length is not None and total + len(unit) > expected_length:
                    raise UploadRejected("incomplete")
                await write_chunk(output, unit)
                digest.update(unit)
                total += len(unit)
                progress(total)
                unit = None
            more = message.get("more_body", False)
            chunk = message = None
            if not more:
                break
        if expected_length is not None and total != expected_length:
            raise UploadRejected("incomplete")
        if not total:
            raise UploadRejected("unsupported")
        if digest.hexdigest() != expected_digest:
            raise UploadRejected("source-mismatch")
        return total
    finally:
        chunk = unit = message = output = receive = None
