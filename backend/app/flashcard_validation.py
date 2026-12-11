"""Pure Flashcard acceptance. Shape precedes transactional per-card source checks.

Only original-location validity is established here. Editorial correctness/support
and human acceptance remain separately recorded review obligations.
"""
from pydantic import ValidationError
from backend.app.source_policy import SourceScope

from backend.app.contracts import AcceptedFlashcards, PageSnapshot, FlashcardCandidate, MAX_FLASHCARDS
from backend.app.summary_validation import SourceResolver, SummaryRejected, source_snapshot, limited_scope, source_document_id


class FlashcardRejected(ValueError):
    """Safe rejection, without content, input dumps or paths."""


def accept_flashcards(candidate: object, snapshot: object, *, file_name: str, language: str) -> AcceptedFlashcards:
    """Return one atomic, ordered, nonempty accepted set; never repair or refill.

    Models are revalidated from their serialized data to reject constructed/mutated
    instances. A failed reference batch contributes neither sources nor notices.
    Resource exhaustion rejects that entire card using the same transaction.
    """
    try:
        value = FlashcardCandidate.model_validate(
            candidate.model_dump(warnings=False) if isinstance(candidate, FlashcardCandidate) else candidate)
        pages = source_snapshot(snapshot)
        if value.language != language:
            raise FlashcardRejected("Settings rejected")
        resolver = SourceResolver(pages, file_name)
        cards = []
        for index, card in enumerate(value.cards):
            try:
                source_ids = resolver.resolve(card.references)
            except SummaryRejected:
                continue
            cards.append({"id": f"card-{index + 1}", "front": card.front,
                              "answer": {"text": card.answer, "sourceIds": source_ids}})
        if not cards:
            raise FlashcardRejected("No usable cards")
        notices = [
            {"code": "saved-material", "text": "Prepared saved Flashcards; no live generation or PDF extraction."},
            {"code": "location-not-factual-review", "text": "Source matches locate passages; factual review is recorded separately."},
        ]
        if isinstance(pages, SourceScope):
            notices = [n for n in notices if n["code"] != "saved-material"]
            notices.extend({"code": n.code, "text": n.text} for n in pages.notices)
        if limited_scope(pages):
            notices.append({"code": "limited-source-scope", "text": "Only the declared eligible native text is used; full-PDF coverage is not claimed."})
        if resolver.normalized_match:
            notices.append({"code": "normalized-match", "text": "Some passages match after NFC and whitespace normalization; highlights retain original text."})
        if len(cards) < MAX_FLASHCARDS:
            notices.append({"code": "reduced-set", "text": f"This {'' if isinstance(pages, SourceScope) else 'saved '}Flashcards set contains {len(cards)} usable cards; the normal target is ten. No cards were refilled."})
        return AcceptedFlashcards.model_validate({
            "version": 1, "id": f"flashcards-{language}", "documentId": source_document_id(pages),
            "language": language, "actualCount": len(cards), "cards": cards,
            "sources": resolver.sources, "notices": notices,
        })
    except (ValidationError, RecursionError, SummaryRejected):
        raise FlashcardRejected("Shape rejected") from None
