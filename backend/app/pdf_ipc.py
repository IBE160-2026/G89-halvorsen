"""Pure v2 extraction protocol. Units: bytes, physical pages, Unicode code points.

No application imports, logging, paths, settings or semantic source acceptance.
"""
from dataclasses import dataclass
import json
import math
import re

MAX_INPUT_BYTES = 10 * 1024 * 1024
MAX_PAGES = 50
MAX_CODEPOINTS = 1_000_000
MAX_IPC_BYTES = 2 * 1024 * 1024
LIFETIME_SECONDS = 30
RSS_INTERVAL_SECONDS = .250
MAX_RSS_BYTES = 256 * 1024 * 1024
ERROR_CODES = frozenset({"input-limit", "unsupported", "protected", "damaged", "decode", "page-limit", "text-limit", "ipc", "timeout", "memory", "monitor", "worker", "cancelled", "unavailable", "busy", "capacity", "cleanup", "insufficient-text", "unreliable-text", "retained-limit"})
_ID = re.compile(r"[A-Za-z0-9_-]{43}\Z")


class PdfFailure(Exception):
    """Only an allowlisted safe code can cross the internal error boundary."""
    def __init__(self, code):
        self.code = code if code in ERROR_CODES else "worker"
        super().__init__(self.code)


def identity(value):
    if type(value) is not str or not _ID.fullmatch(value):
        raise PdfFailure("ipc")
    return value


def exact(value, keys):
    if type(value) is not dict or set(value) != set(keys):
        raise PdfFailure("ipc")


def _pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise PdfFailure("ipc")
        result[key] = value
    return result


def decode(raw, limit=MAX_IPC_BYTES):
    if len(raw) > limit:
        raise PdfFailure("ipc")
    try:
        return json.loads(raw.decode("utf-8", errors="strict"), object_pairs_hook=_pairs,
                          parse_constant=lambda _: (_ for _ in ()).throw(PdfFailure("ipc")))
    except (ValueError, UnicodeError, RecursionError):
        raise PdfFailure("ipc") from None


def encode(value):
    try:
        raw = json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")
    except (ValueError, UnicodeError):
        raise PdfFailure("ipc") from None
    if len(raw) > MAX_IPC_BYTES:
        raise PdfFailure("ipc")
    return raw


@dataclass(frozen=True)
class PdfRequest:
    session: str
    attempt: str

    def payload(self):
        identity(self.session)
        identity(self.attempt)
        return {"version": 2, "session": self.session, "attempt": self.attempt}

    @classmethod
    def parse(cls, raw):
        value = decode(raw, 512)
        exact(value, ("version", "session", "attempt"))
        if type(value["version"]) is not int or value["version"] != 2:
            raise PdfFailure("ipc")
        return cls(identity(value["session"]), identity(value["attempt"]))


@dataclass(frozen=True)
class PageDiagnostic:
    kind: str
    start: int | None = None
    end: int | None = None

    def payload(self):
        return {"kind": self.kind, "start": self.start, "end": self.end}


@dataclass(frozen=True)
class PhysicalPage:
    physical_page: int
    text: str
    diagnostics: tuple[PageDiagnostic, ...] = ()


@dataclass(frozen=True)
class PdfResult:
    session: str
    attempt: str
    pages: tuple[PhysicalPage, ...]

    def payload(self):
        return {"version": 2, "session": self.session, "attempt": self.attempt,
                "status": "complete", "pageCount": len(self.pages),
                "pages": [{"physicalPage": p.physical_page, "text": p.text, "diagnostics": [d.payload() for d in p.diagnostics]} for p in self.pages]}


def error_payload(request, code):
    if code not in ERROR_CODES:
        code = "worker"
    return {**request.payload(), "status": "error", "code": code}


def _parse_result(raw, request):
    value = decode(raw)
    if type(value) is not dict:
        raise PdfFailure("ipc")
    status = value.get("status")
    exact(value, ("version", "session", "attempt", "status", "code") if status == "error" else
          ("version", "session", "attempt", "status", "pageCount", "pages"))
    if (type(value["version"]) is not int or value["version"] != 2
            or identity(value["session"]) != request.session or identity(value["attempt"]) != request.attempt):
        raise PdfFailure("ipc")
    if status == "error":
        if type(value["code"]) is not str or value["code"] not in ERROR_CODES:
            raise PdfFailure("ipc")
        raise PdfFailure(value["code"])
    count, pages = value["pageCount"], value["pages"]
    if (status != "complete" or type(count) is not int or not 1 <= count <= MAX_PAGES
            or type(pages) is not list or len(pages) != count):
        raise PdfFailure("ipc")
    total, result = 0, []
    for index, page in enumerate(pages, 1):
        exact(page, ("physicalPage", "text", "diagnostics"))
        if type(page["physicalPage"]) is not int or page["physicalPage"] != index or type(page["text"]) is not str:
            raise PdfFailure("ipc")
        # Reject lone surrogates even when escaped in otherwise valid UTF-8 JSON.
        try:
            page["text"].encode("utf-8", errors="strict")
        except UnicodeError:
            raise PdfFailure("ipc") from None
        total += len(page["text"])
        if total > MAX_CODEPOINTS:
            raise PdfFailure("text-limit")
        diagnostics = page["diagnostics"]
        if type(diagnostics) is not list or len(diagnostics) > 128:
            raise PdfFailure("ipc")
        checked = []
        for diagnostic in diagnostics:
            exact(diagnostic, ("kind", "start", "end"))
            kind, start, end = diagnostic["kind"], diagnostic["start"], diagnostic["end"]
            if kind not in ("image", "unsafe-span", "unreliable-unlocated", "parser-warning"):
                raise PdfFailure("ipc")
            if kind == "unsafe-span":
                if type(start) is not int or type(end) is not int or not 0 <= start < end <= len(page["text"]):
                    raise PdfFailure("ipc")
            elif start is not None or end is not None:
                raise PdfFailure("ipc")
            checked.append(PageDiagnostic(kind, start, end))
        result.append(PhysicalPage(index, page["text"], tuple(checked)))
    return PdfResult(request.session, request.attempt, tuple(result))


def validate_owner(value):
    """Pure strict process identity shared by scratch and the isolated worker."""
    exact(value, ("pid", "created"))
    if (type(value["pid"]) is not int or not 0 < value["pid"] <= 2**32 - 1
            or type(value["created"]) not in (int, float)
            or not 0 < value["created"] <= 2**53 or not math.isfinite(value["created"])):
        raise PdfFailure("cleanup")
    return value


def parse_result(raw, request):
    """Failure objects never retain the received bytes or decoded map in frames."""
    try:
        return _parse_result(raw, request)
    except PdfFailure as error:
        code = error.code
    except Exception:
        code = "ipc"
    finally:
        raw = None
    # Outside the handler: `from None` alone still retains __context__.
    raise PdfFailure(code)
