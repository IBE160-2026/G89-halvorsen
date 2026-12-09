"""Versioned observable acceptance, not a semantic/completeness detector.

Offsets are original Unicode code points. No source text is repaired or joined.
Only diagnostics produced during the admitted plain extraction pass are evidence.
"""
import asyncio
from dataclasses import dataclass

from backend.app.pdf_ipc import PhysicalPage, PdfResult, PdfFailure, PdfRequest, encode, parse_result

POLICY_VERSION = 1
MAX_RETAINED_CODEPOINTS = 100_000


@dataclass(frozen=True)
class EligibleSpan:
    physical_page: int
    start: int
    end: int


@dataclass(frozen=True)
class SourceNotice:
    code: str
    pages: tuple[int, ...]
    text: str


@dataclass(frozen=True)
class SourceScope:
    original: PdfResult
    spans: tuple[EligibleSpan, ...]
    notices: tuple[SourceNotice, ...]
    retained_codepoints: int
    policy_version: int = POLICY_VERSION
    original_language: str = "und"

    @property
    def pages(self):
        return self.original.pages

    def eligible(self, page):
        return tuple((s.start, s.end) for s in self.spans if s.physical_page == page.physical_page)


@dataclass(frozen=True)
class SourceOutcome:
    scope: SourceScope | None
    code: str | None


# Observable labels and symbols alone provide no ordinary readable source.
# No minimum word/document length: a single ordinary word is useful short text.
_LABEL_WORDS = frozenset({"fig", "figure", "figur", "table", "tabell", "page", "side", "sid", "image", "bilde", "chart", "diagram", "p", "s"})
SCAN_UNIT = 4096


class _UsefulScan:
    """Linear streaming lexical rule; no semantic/readability claim.

    Only known label words, numbers, separators and symbols are insufficient.
    Unknown ordinary words and digit/operator/digit expressions are useful.
    """
    def __init__(self):
        self.word = ""
        self.meaningful = False
        self.arithmetic = 0

    def _word_end(self):
        if self.word and self.word.lower() not in _LABEL_WORDS:
            self.meaningful = True
        self.word = ""

    def feed(self, text):
        for char in text:
            if char.isalpha():
                self.arithmetic = 0
                # Every supported label is shorter than this fixed buffer.
                if len(self.word) < 16:
                    self.word += char
                else:
                    self.meaningful = True
            else:
                self._word_end()
                if char.isdigit():
                    self.meaningful = self.meaningful or self.arithmetic == 2
                    self.arithmetic = 1
                elif char.isspace():
                    pass
                elif char in "+-*/=" and self.arithmetic == 1:
                    self.arithmetic = 2
                else:
                    self.arithmetic = 0

    def finish(self):
        self._word_end()
        return self.meaningful


def useful(text):
    scan = _UsefulScan()
    scan.feed(text)
    return scan.finish()


async def _useful_cooperatively(text, start, end):
    scan = _UsefulScan()
    for offset in range(start, end, SCAN_UNIT):
        scan.feed(text[offset:min(offset + SCAN_UNIT, end)])
        await asyncio.sleep(0)
    return scan.finish()


def _page_scope(page):
    if any(d.kind == "unreliable-unlocated" for d in page.diagnostics):
        raise ValueError("Unreliable text")
    unsafe = sorted((d.start, d.end) for d in page.diagnostics if d.kind == "unsafe-span")
    merged = []
    for start, end in unsafe:
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(end, merged[-1][1]))
        else:
            merged.append((start, end))
    spans, notices, cursor = [], [], 0
    for start, end in merged + [(len(page.text), len(page.text))]:
        if start > cursor:
            spans.append(EligibleSpan(page.physical_page, cursor, start))
        cursor = end
    if merged:
        notices.append(SourceNotice("excluded-text", (page.physical_page,),
            "Unreliable text was excluded on this physical page."))
    if any(d.kind == "image" for d in page.diagnostics):
        notices.append(SourceNotice("graphical-material", (page.physical_page,),
            "Image content on this physical page is outside the retained text scope."))
    return spans, notices


async def assess_source(result: PdfResult) -> SourceOutcome:
    """Cooperative bounded scan; caller owns the existing remaining deadline."""
    spans, notices, total, meaningful = [], [], 0, False
    for page in result.pages:
        await asyncio.sleep(0)
        try:
            page_spans, page_notices = _page_scope(page)
        except ValueError:
            return SourceOutcome(None, "unreliable-text")
        for span in page_spans:
            total += span.end - span.start
            meaningful = await _useful_cooperatively(page.text, span.start, span.end) or meaningful
        spans.extend(page_spans)
        notices.extend(page_notices)
    if not meaningful:
        return SourceOutcome(None, "insufficient-text")
    if total > MAX_RETAINED_CODEPOINTS:
        return SourceOutcome(None, "retained-limit")
    return SourceOutcome(SourceScope(result, tuple(spans), tuple(notices), total), None)


def validate_scope(scope):
    """Revalidate even internally constructed data before a citation consumer.

    Frozen records are not proof of schema validity or policy provenance. Rebuild
    the observable complement and notices; reject altered/partial accepted scope.
    """
    if (type(scope) is not SourceScope or type(scope.original) is not PdfResult
            or type(scope.original.pages) is not tuple or type(scope.spans) is not tuple
            or type(scope.notices) is not tuple or type(scope.retained_codepoints) is not int
            or type(scope.policy_version) is not int or scope.policy_version != POLICY_VERSION
            or scope.original_language != "und"):
        raise ValueError("Source scope rejected")
    original = parse_result(encode(scope.original.payload()),
                            PdfRequest(scope.original.session, scope.original.attempt))
    if original != scope.original:
        raise ValueError("Source scope rejected")
    spans, notices, total, meaningful = [], [], 0, False
    for page in original.pages:
        page_spans, page_notices = _page_scope(page)
        spans.extend(page_spans)
        notices.extend(page_notices)
        for span in page_spans:
            total += span.end - span.start
            meaningful = useful(page.text[span.start:span.end]) or meaningful
    if (not meaningful or total > MAX_RETAINED_CODEPOINTS or total != scope.retained_codepoints
            or tuple(spans) != scope.spans or tuple(notices) != scope.notices
            or any(type(s) is not EligibleSpan or type(s.start) is not int or type(s.end) is not int
                   or type(s.physical_page) is not int for s in scope.spans)):
        raise ValueError("Source scope rejected")
    return scope
