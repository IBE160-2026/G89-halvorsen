"""Pure, whole-candidate acceptance. Location checks do not establish factual support.

Later saved-content adapters must call accept_summary before publishing anything.
No I/O, environment, logging, repair, fallback, or provider dependency belongs here.
"""
from unicodedata import combining, normalize
from hashlib import sha256

from backend.app.source_policy import SourceScope, validate_scope
from backend.app.pdf_ipc import PdfFailure

from pydantic import ValidationError

from backend.app.contracts import (
    AcceptedSummary, CandidateList, CandidateProse, HeadingBlock, PageSnapshot,
    SummaryCandidate, MAX_SOURCE_CONTEXT_CHARACTERS,
)


class SummaryRejected(ValueError):
    """Safe rejection without study content, paths, or validator input dumps."""


def normalized_spans(text: str) -> tuple[str, list[tuple[int, int]]]:
    """NFC + collapsed whitespace with provenance back to original code points.

    Canonical ordering retains provenance for reordered combining marks. Decomposing
    before recomposition also handles Hangul and multiple-code-point compositions.
    Offsets stay internal; wire records contain original text segments only.
    """
    ordered: list[tuple[str, int, int]] = []
    pending: list[tuple[str, int, int]] = []
    for i, char in enumerate(text):
        for unit in normalize("NFD", char):
            if combining(unit) == 0:
                ordered.extend(sorted(pending, key=lambda x: combining(x[0])))
                pending = []
                ordered.append((unit, i, i + 1))
            else:
                pending.append((unit, i, i + 1))
    ordered.extend(sorted(pending, key=lambda x: combining(x[0])))
    # Compose the canonically ordered units while carrying each unit's provenance.
    # A composed starter's NFD units need not be adjacent in canonical order:
    # A + acute + cedilla becomes Á + cedilla, whose NFD order is A, cedilla,
    # acute. Consuming NFD units by each NFC character's decomposition length
    # would incorrectly give the cedilla the acute's original position.
    composed: list[tuple[str, int, int]] = []
    starter: int | None = None
    previous_class = 0
    for char, start, end in ordered:
        current_class = combining(char)
        if starter is not None and (previous_class == 0 or previous_class < current_class):
            base, base_start, base_end = composed[starter]
            pair = normalize("NFC", base + char)
            if len(pair) == 1:
                composed[starter] = (pair, min(base_start, start), max(base_end, end))
                # A consumed mark does not block subsequent composition.
                continue
        if current_class == 0:
            starter = len(composed)
        composed.append((char, start, end))
        previous_class = current_class
    result: list[str] = []
    spans: list[tuple[int, int]] = []
    for char, start, end in composed:
        if char.isspace():
            if result and result[-1] == " ":
                spans[-1] = (min(spans[-1][0], start), max(spans[-1][1], end))
            else:
                result.append(" ")
                spans.append((start, end))
        else:
            result.append(char)
            spans.append((start, end))
    if result and result[-1] == " ":
        result.pop()
        spans.pop()
    if result and result[0] == " ":
        result.pop(0)
        spans.pop(0)
    return "".join(result), spans


def _occurrences(text: str, excerpt: str):
    start = 0
    while (pos := text.find(excerpt, start)) >= 0:
        yield pos, pos + len(excerpt)
        start = pos + 1


def _locate(page, excerpt: str, eligible_spans=None):
    if not excerpt.strip():
        raise SummaryRejected("Source rejected")
    excluded = [span for fragment in getattr(page, "excluded_excerpts", ()) for span in _occurrences(page.text, fragment)]

    def eligible(start, end):
        return (any(left <= start < end <= right for left, right in eligible_spans)
                if eligible_spans is not None else
                not any(start < right and end > left for left, right in excluded))

    regions = eligible_spans if eligible_spans is not None else ((0, len(page.text)),)
    for left, right in regions:
        for start, end in _occurrences(page.text[left:right], excerpt):
            if eligible(left + start, left + end):
                return left + start, left + end, "exact"
    needle, _ = normalized_spans(excerpt)
    if not needle:
        raise SummaryRejected("Source rejected")
    for region_start, region_end in regions:
        original, spans = normalized_spans(page.text[region_start:region_end])
        for start, end in _occurrences(original, needle):
            left = region_start + min(s[0] for s in spans[start:end])
            right = region_start + max(s[1] for s in spans[start:end])
            # Never include an unrequested combining character through a partial NFC span.
            if normalized_spans(page.text[left:right])[0] == needle and eligible(left, right):
                return left, right, "normalized"
    raise SummaryRejected("Source rejected")



class SourceResolver:
    """Shared bounded resolver; a failed batch never publishes sources or notices.

    Summary treats any failure as whole-result rejection. Quiz calls once per question
    and may drop a failed question without leaking even its earlier valid references.
    """

    def __init__(self, pages: PageSnapshot, file_name: str):
        self.pages = source_snapshot(pages)
        self.file_name = file_name
        self.sources = []
        self.source_ids = {}
        self.context_characters = 0
        self.normalized_match = False

    def resolve(self, references):
        sources = list(self.sources)
        source_ids = dict(self.source_ids)
        context_characters = self.context_characters
        normalized_match = self.normalized_match
        ids = []
        for reference in references:
            if reference.physical_page > len(self.pages.pages):
                raise SummaryRejected("Source rejected")
            page = self.pages.pages[reference.physical_page - 1]
            scope = self.pages if isinstance(self.pages, SourceScope) else None
            if not scope and not page.source_eligible:
                raise SummaryRejected("Source rejected")
            eligible = scope.eligible(page) if scope else None
            start, end, match = _locate(page, reference.excerpt, eligible)
            if scope:
                left, right = next((left, right) for left, right in eligible if left <= start < end <= right)
                left, right = max(left, start - 1000), min(right, end + 1000)
            else:
                # Saved snapshots retain the established whole-page presentation.
                left, right = 0, len(page.text)
            normalized_match = normalized_match or match == "normalized"
            key = (page.physical_page, start, end)
            if key in source_ids:
                ids.append(source_ids[key])
                continue
            context_characters += right - left
            if context_characters > MAX_SOURCE_CONTEXT_CHARACTERS:
                raise SummaryRejected("Source context limit exceeded")
            source_id = f"source-{len(sources) + 1}"
            segments = [
                {"text": text, "highlighted": highlight}
                for text, highlight in ((page.text[left:start], False), (page.text[start:end], True),
                                        (page.text[end:right], False)) if text
            ]
            sources.append({"id": source_id, "fileName": self.file_name,
                            "physicalPage": page.physical_page, "originalLanguage": self.pages.original_language,
                            "match": match, "segments": segments})
            source_ids[key] = source_id
            ids.append(source_id)
        self.sources = sources
        self.source_ids = source_ids
        self.context_characters = context_characters
        self.normalized_match = normalized_match
        return ids

def source_snapshot(snapshot):
    if isinstance(snapshot, SourceScope):
        try:
            return validate_scope(snapshot)
        except (ValueError, TypeError, AttributeError, PdfFailure, RecursionError):
            raise SummaryRejected("Source rejected") from None
    return PageSnapshot.model_validate(
        snapshot.model_dump(warnings=False) if isinstance(snapshot, PageSnapshot) else snapshot)


def source_document_id(pages):
    if isinstance(pages, SourceScope):
        return "own-pdf-" + sha256(pages.original.session.encode("ascii")).hexdigest()
    return pages.document_id


def limited_scope(pages):
    if isinstance(pages, SourceScope):
        return bool(pages.notices)
    return any(not p.source_eligible or p.excluded_excerpts for p in pages.pages)


def accept_summary(candidate: object, snapshot: object, *, file_name: str,
                   language: str, detail: str) -> AcceptedSummary:
    """Validate all shape first, then all references; return one atomic accepted result."""
    try:
        value = SummaryCandidate.model_validate(
            candidate.model_dump(warnings=False) if isinstance(candidate, SummaryCandidate) else candidate)
        pages = source_snapshot(snapshot)
        if (value.language, value.detail) != (language, detail):
            raise SummaryRejected("Settings rejected")
        resolver = SourceResolver(pages, file_name)
        resolve = resolver.resolve

        blocks = []
        for block in value.blocks:
            if isinstance(block, HeadingBlock):
                blocks.append(block.model_dump())
            elif isinstance(block, CandidateProse):
                blocks.append({"type": "prose", "content": [r.model_dump() for r in block.content],
                               "sourceIds": resolve(block.references)})
            elif isinstance(block, CandidateList):
                blocks.append({"type": "list", "items": [
                    {"content": [r.model_dump() for r in item.content], "sourceIds": resolve(item.references)}
                    for item in block.items
                ]})
        notices = [
            {"code": "saved-material", "text": "Prepared saved summary; no live generation or PDF extraction."},
            {"code": "location-not-factual-review", "text": "Source matches locate passages; factual review is recorded separately."},
        ]
        if isinstance(pages, SourceScope):
            notices = [n for n in notices if n["code"] != "saved-material"]
            notices.extend({"code": n.code, "text": n.text} for n in pages.notices)
        if limited_scope(pages):
            notices.append({"code": "limited-source-scope", "text": "Only the declared eligible native text is used; full-PDF coverage is not claimed."})
        if resolver.normalized_match:
            notices.append({"code": "normalized-match", "text": "Some passages match after NFC and whitespace normalization; highlights retain original text."})
        return AcceptedSummary.model_validate({
            "id": f"summary-{language}-{detail}", "documentId": source_document_id(pages),
            "language": value.language, "detail": value.detail,
            "blocks": blocks, "sources": resolver.sources, "notices": notices,
        })
    except ValidationError:
        raise SummaryRejected("Shape rejected") from None
