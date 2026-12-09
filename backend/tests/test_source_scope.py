"""All citation consumers share exact eligible-original span enforcement."""
import asyncio
import pytest
from backend.app.contracts import CandidateReference
from backend.app.pdf_ipc import PdfResult, PhysicalPage, PageDiagnostic
from backend.app.source_policy import assess_source
from backend.app.summary_validation import SourceResolver, SummaryRejected


def scope(text="Alpha bad Omega", excluded=(6, 10)):
    return asyncio.run(assess_source(PdfResult("a" * 43, "b" * 43,
        (PhysicalPage(1, text, (PageDiagnostic("unsafe-span", *excluded),)), PhysicalPage(2, ""))))).scope


def resolve(value, quote, page=1):
    resolver = SourceResolver(value, "owned.pdf")
    resolver.resolve([CandidateReference(physicalPage=page, excerpt=quote)])
    return resolver


@pytest.mark.parametrize("quote,page", [("bad", 1), ("Alpha bad", 1), ("Alpha Omega", 1), ("Alpha", 2)])
def test_excluded_partial_gap_and_wrong_page_rejected(quote, page):
    with pytest.raises(SummaryRejected): resolve(scope(), quote, page)


def test_context_never_crosses_excluded_boundary():
    source = resolve(scope(), "Alpha").sources[0]
    assert "".join(s["text"] for s in source["segments"]) == "Alpha "
    assert source["originalLanguage"] == "und"


def test_unicode_whitespace_original_highlights_and_exact_priority():
    value = scope("Cafe\u0301\n  ordinary words! OMIT", (23, 27))
    resolver = resolve(value, "Café ordinary")
    assert resolver.sources[0]["match"] == "normalized"
    assert [s["text"] for s in resolver.sources[0]["segments"] if s["highlighted"]] == ["Cafe\u0301\n  ordinary"]
    assert resolve(value, "ordinary").sources[0]["match"] == "exact"
    with pytest.raises(SummaryRejected): resolve(value, "café ordinary")


def test_normalized_matching_cannot_bridge_original_exclusion():
    value = scope("Useful A\n \tB more", (8, 11))
    with pytest.raises(SummaryRejected): resolve(value, "A B")


def test_forged_scope_and_mutable_nested_data_rejected():
    from dataclasses import replace
    from backend.app.source_policy import EligibleSpan
    value = scope()
    for invalid in [replace(value, spans=(EligibleSpan(1, 0, 15),)),
                    replace(value, retained_codepoints=1),
                    replace(value, notices=()), replace(value, policy_version=True),
                    replace(value, spans=list(value.spans)),
                    replace(value, original=replace(value.original, pages=list(value.original.pages)))]:
        with pytest.raises(SummaryRejected): resolve(invalid, "Alpha")


def test_large_eligible_span_has_bounded_display_context():
    value = scope("A" * 50000 + " excerpt " + "B" * 49990 + "X", (99999, 100000))
    source = resolve(value, "excerpt").sources[0]
    assert sum(len(s["text"]) for s in source["segments"]) < 3000
    assert value.retained_codepoints == 99999


def test_summary_whole_rejection_and_quiz_card_whole_item_filtering():
    from backend.app.summary_validation import accept_summary
    from backend.app.quiz_validation import accept_quiz
    from backend.app.flashcard_validation import accept_flashcards
    value = scope()
    good = {"physicalPage": 1, "excerpt": "Alpha"}
    bad = {"physicalPage": 1, "excerpt": "bad"}
    runs = [{"text": "Owned study text", "emphasis": "plain"}]
    summary = {"language": "en", "detail": "brief", "blocks": [
        {"type": "heading", "level": 2, "content": runs},
        {"type": "prose", "content": runs, "references": [good, bad]}]}
    with pytest.raises(SummaryRejected):
        accept_summary(summary, value, file_name="owned.pdf", language="en", detail="brief")
    card = {"front": "Question", "answer": "Answer", "references": [good]}
    cards = accept_flashcards({"version": 1, "language": "en", "cards": [card, card | {"references": [good, bad]}]},
                              value, file_name="owned.pdf", language="en")
    assert cards.actual_count == 1 and len(cards.sources) == 1
    question = {"question": "Question", "options": ["One", "Two", "Three", "Four"],
                "correctOptionIndex": 0, "explanation": "Explanation", "references": [good]}
    quiz = accept_quiz({"version": 1, "language": "en", "questions": [question, question | {"references": [good, bad]}]},
                      value, file_name="owned.pdf", language="en")
    assert quiz.actual_count == 1 and len(quiz.sources) == 1
    assert "saved-material" not in {n.code for n in cards.notices + quiz.notices}


def test_valid_own_summary_stable_distinct_associations_and_truthful_notices():
    from dataclasses import replace
    from backend.app.summary_validation import accept_summary
    from backend.app.quiz_validation import accept_quiz
    from backend.app.flashcard_validation import accept_flashcards
    value = scope()
    runs = [{"text": "Owned study text", "emphasis": "plain"}]
    good = {"physicalPage": 1, "excerpt": "Alpha"}
    summary = {"language": "en", "detail": "brief", "blocks": [
        {"type": "heading", "level": 2, "content": runs},
        {"type": "prose", "content": runs, "references": [good]}]}
    def accept(source):
        return accept_summary(summary, source, file_name="owned.pdf", language="en", detail="brief")
    first = accept(value)
    assert first.document_id == accept(value).document_id
    other = accept(replace(value, original=replace(value.original, session="c" * 43)))
    assert first.document_id != other.document_id
    assert value.original.session not in first.document_id
    assert first.blocks[1].source_ids == [first.sources[0].id]
    assert first.sources[0].original_language == "und"
    assert [s.text for s in first.sources[0].segments if s.highlighted] == ["Alpha"]
    assert "saved-material" not in {n.code for n in first.notices}
    cards = accept_flashcards({"version": 1, "language": "en", "cards": [{"front": "Question", "answer": "Answer", "references": [good]}]}, value, file_name="owned.pdf", language="en")
    quiz = accept_quiz({"version": 1, "language": "en", "questions": [{"question": "Question", "options": ["One", "Two", "Three", "Four"], "correctOptionIndex": 0, "explanation": "Explanation", "references": [good]}]}, value, file_name="owned.pdf", language="en")
    assert cards.document_id == quiz.document_id == first.document_id
    assert all("saved" not in n.text.lower() for n in cards.notices + quiz.notices)
