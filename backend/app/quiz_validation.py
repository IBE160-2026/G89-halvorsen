"""Pure Quiz acceptance. Shape precedes transactional per-question source checks.

Only original-location validity is established here. Editorial correctness/support
and human acceptance remain separately recorded review obligations.
"""
from pydantic import ValidationError
from backend.app.source_policy import SourceScope

from backend.app.contracts import AcceptedQuiz, PageSnapshot, QuizCandidate, MAX_QUIZ_QUESTIONS
from backend.app.summary_validation import SourceResolver, SummaryRejected, source_snapshot, limited_scope, source_document_id


class QuizRejected(ValueError):
    """Safe rejection, without content, input dumps or paths."""


def accept_quiz(candidate: object, snapshot: object, *, file_name: str, language: str) -> AcceptedQuiz:
    """Return one atomic, ordered, nonempty accepted set; never repair or refill.

    Models are revalidated from their serialized data to reject constructed/mutated
    instances. A failed reference batch contributes neither sources nor notices.
    Resource exhaustion rejects that entire question using the same transaction.
    """
    try:
        value = QuizCandidate.model_validate(
            candidate.model_dump(warnings=False) if isinstance(candidate, QuizCandidate) else candidate)
        pages = source_snapshot(snapshot)
        if value.language != language:
            raise QuizRejected("Settings rejected")
        resolver = SourceResolver(pages, file_name)
        questions = []
        for index, question in enumerate(value.questions):
            try:
                source_ids = resolver.resolve(question.references)
            except SummaryRejected:
                continue
            questions.append({"id": f"question-{index + 1}", "question": question.question,
                              "options": list(question.options), "correctOptionIndex": question.correct_option_index,
                              "explanation": question.explanation, "sourceIds": source_ids})
        if not questions:
            raise QuizRejected("No usable questions")
        notices = [
            {"code": "saved-material", "text": "Prepared saved Quiz; no live generation or PDF extraction."},
            {"code": "location-not-factual-review", "text": "Source matches locate passages; factual review is recorded separately."},
        ]
        if isinstance(pages, SourceScope):
            notices = [n for n in notices if n["code"] != "saved-material"]
            notices.extend({"code": n.code, "text": n.text} for n in pages.notices)
        if limited_scope(pages):
            notices.append({"code": "limited-source-scope", "text": "Only the declared eligible native text is used; full-PDF coverage is not claimed."})
        if resolver.normalized_match:
            notices.append({"code": "normalized-match", "text": "Some passages match after NFC and whitespace normalization; highlights retain original text."})
        if len(questions) < MAX_QUIZ_QUESTIONS:
            notices.append({"code": "reduced-set", "text": f"This {'' if isinstance(pages, SourceScope) else 'saved '}Quiz contains {len(questions)} usable questions; the normal target is ten. No questions were refilled."})
        return AcceptedQuiz.model_validate({
            "version": 1, "id": f"quiz-{language}", "documentId": source_document_id(pages),
            "language": language, "actualCount": len(questions), "questions": questions,
            "sources": resolver.sources, "notices": notices,
        })
    except (ValidationError, RecursionError, SummaryRejected):
        raise QuizRejected("Shape rejected") from None
