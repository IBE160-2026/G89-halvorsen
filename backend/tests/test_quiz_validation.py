"""Owned labelled synthetic matrix; location acceptance never proves truth."""
from copy import deepcopy
import json
from pathlib import Path

import pytest
from pydantic import ValidationError

from backend.app.contracts import AcceptedQuiz, QuizCandidate
from backend.app.quiz_validation import QuizRejected, accept_quiz
from backend.app import summary_validation

FIXTURES = Path(__file__).parent / "fixtures/quiz"


@pytest.fixture
def candidate():
    return json.loads((FIXTURES / "candidate.json").read_text())


@pytest.fixture
def snapshot():
    return json.loads((FIXTURES / "snapshot.json").read_text())


def accept(candidate, snapshot, **kwargs):
    return accept_quiz(candidate, snapshot, file_name="Owned fixture.pdf", language="nb", **kwargs)


def test_order_keys_counts_original_context_and_round_trip(candidate, snapshot):
    result = accept(candidate, snapshot)
    assert result.actual_count == 3
    assert [q.id for q in result.questions] == ["question-1", "question-2", "question-3"]
    assert [q.correct_option_index for q in result.questions] == [2, 0, 3]
    assert result.questions[0].options == candidate["questions"][0]["options"]
    assert result.questions[2].source_ids == ["source-3", "source-2"]
    assert result.sources[0].match == "normalized"
    assert [s.text for s in result.sources[0].segments if s.highlighted] == ["Cafe\u0301\t\n   strategi."]
    assert "".join(s.text for s in result.sources[0].segments) == snapshot["pages"][0]["text"]
    assert {n.code for n in result.notices} == {"saved-material", "location-not-factual-review", "limited-source-scope", "normalized-match", "reduced-set"}
    assert AcceptedQuiz.model_validate_json(result.model_dump_json()) == result
    assert "score" not in result.model_dump_json().lower()


SHAPE_CASES = [
    ("missing-question", lambda c: c["questions"][0].pop("question")),
    ("extra-authority", lambda c: c.update({"actualCount": 99})),
    ("question-id", lambda c: c["questions"][0].update({"id": "owned"})),
    ("version-bool", lambda c: c.update({"version": True})),
    ("version-float", lambda c: c.update({"version": 1.0})),
    ("wrong-version", lambda c: c.update({"version": 2})),
    ("unknown-language", lambda c: c.update({"language": "nn"})),
    ("empty-set", lambda c: c.update({"questions": []})),
    ("too-many", lambda c: c.update({"questions": c["questions"] * 4})),
    ("three-options", lambda c: c["questions"][0]["options"].pop()),
    ("five-options", lambda c: c["questions"][0]["options"].append("fifth")),
    ("blank-option", lambda c: c["questions"][0]["options"].__setitem__(0, "  ")),
    ("duplicate-option", lambda c: c["questions"][0]["options"].__setitem__(0, "Second")),
    ("whitespace-duplicate-option", lambda c: c["questions"][0]["options"].__setitem__(0, "Second ")),
    ("nfc-duplicate-option", lambda c: c["questions"][0].update(options=["Café", "Cafe\u0301", "Third", "Fourth"])),
    ("object-option", lambda c: c["questions"][0]["options"].__setitem__(0, {"text": "First"})),
    ("key-negative", lambda c: c["questions"][0].update({"correctOptionIndex": -1})),
    ("key-four", lambda c: c["questions"][0].update({"correctOptionIndex": 4})),
    ("key-bool", lambda c: c["questions"][0].update({"correctOptionIndex": True})),
    ("key-float", lambda c: c["questions"][0].update({"correctOptionIndex": 1.0})),
    ("key-string", lambda c: c["questions"][0].update({"correctOptionIndex": "1"})),
    ("blank-question", lambda c: c["questions"][0].update({"question": "\n"})),
    ("long-question", lambda c: c["questions"][0].update({"question": "x" * 1201})),
    ("long-option", lambda c: c["questions"][0]["options"].__setitem__(0, "x" * 601)),
    ("long-explanation", lambda c: c["questions"][0].update({"explanation": "x" * 2401})),
    ("empty-references", lambda c: c["questions"][0].update({"references": []})),
    ("too-many-references", lambda c: c["questions"][0].update({"references": c["questions"][0]["references"] * 9})),
    ("long-excerpt", lambda c: c["questions"][0]["references"][0].update({"excerpt": "x" * 4001})),
    ("page-bool", lambda c: c["questions"][0]["references"][0].update({"physicalPage": True})),
    ("page-zero", lambda c: c["questions"][0]["references"][0].update({"physicalPage": 0})),
]


@pytest.mark.parametrize("label,mutate", SHAPE_CASES, ids=[x[0] for x in SHAPE_CASES])
def test_whole_shape_rejected_before_any_source_checks(candidate, snapshot, monkeypatch, label, mutate):
    # An earlier bad source may not hide a malformed later item.
    candidate["questions"][2]["references"][0]["excerpt"] = "missing"
    mutate(candidate)
    def forbidden(*args):
        pytest.fail("source resolution ran before whole-shape rejection")
    monkeypatch.setattr(summary_validation, "_locate", forbidden)
    with pytest.raises(QuizRejected, match="Shape rejected"):
        accept(candidate, snapshot)


@pytest.mark.parametrize("reference", [
    {"physicalPage": 1, "excerpt": "not present"},
    {"physicalPage": 2, "excerpt": "Før."},
    {"physicalPage": 4, "excerpt": "Før."},
    {"physicalPage": 3, "excerpt": "Metadata not eligible."},
    {"physicalPage": 2, "excerpt": "Only excluded."},
    {"physicalPage": 1, "excerpt": "café strategi."},
    {"physicalPage": 1, "excerpt": "Café-strategi."},
    {"physicalPage": 1, "excerpt": "Café strategi!"},
], ids=["no-match", "wrong-page", "absent-page", "metadata", "excluded", "case", "hyphen", "punctuation"])
def test_bad_reference_removes_whole_question_with_no_orphan_sources(candidate, snapshot, reference):
    candidate["questions"][0]["references"].append(reference)
    result = accept(candidate, snapshot)
    assert [q.id for q in result.questions] == ["question-2", "question-3"]
    assert result.actual_count == 2
    assert not any(s.match == "normalized" for s in result.sources)
    assert "normalized-match" not in {n.code for n in result.notices}
    assert {s for q in result.questions for s in q.source_ids} == {s.id for s in result.sources}


def test_zero_valid_fails_and_inputs_never_mutate(candidate, snapshot):
    for q in candidate["questions"]:
        q["references"][0]["excerpt"] = "missing"
    original = deepcopy(candidate)
    with pytest.raises(QuizRejected, match="No usable questions"):
        accept(candidate, snapshot)
    assert candidate == original


def test_wrong_language_and_constructed_model_revalidate(candidate, snapshot):
    candidate["language"] = "en"
    with pytest.raises(QuizRejected, match="Settings rejected"):
        accept(candidate, snapshot)
    candidate["language"] = "nb"
    model = QuizCandidate.model_validate(candidate)
    model.questions[0].options.pop()
    with pytest.raises(QuizRejected, match="Shape rejected"):
        accept(model, snapshot)


def test_duplicate_references_deduplicate_without_reordering(candidate, snapshot):
    candidate["questions"][0]["references"] *= 2
    result = accept(candidate, snapshot)
    assert result.questions[0].source_ids == ["source-1", "source-1"]
    assert len(result.sources) == 3


def test_repeated_excerpt_skips_excluded_occurrence(candidate, snapshot):
    snapshot["pages"][1].update({"text": "same excluded | same", "excludedExcerpts": ["same excluded"]})
    candidate["questions"] = [candidate["questions"][0]]
    candidate["questions"][0]["references"] = [{"physicalPage": 2, "excerpt": "same"}]
    result = accept(candidate, snapshot)
    assert [s.text for s in result.sources[0].segments] == ["same excluded | ", "same"]


def test_empty_surrounding_context_is_valid(candidate, snapshot):
    snapshot["pages"][0]["text"] = "Café strategi."
    candidate["questions"] = candidate["questions"][:1]
    result = accept(candidate, snapshot)
    assert [(s.text, s.highlighted) for s in result.sources[0].segments] == [("Café strategi.", True)]


@pytest.mark.parametrize("original,excerpt", [("가", "가"), ("A\u0301\u0327", "Á\u0327"), ("å\n \t b", "å b")])
def test_unicode_original_boundaries(candidate, snapshot, original, excerpt):
    snapshot["pages"][0]["text"] = f"before {original} after"
    candidate["questions"] = candidate["questions"][:1]
    candidate["questions"][0]["references"][0]["excerpt"] = excerpt
    result = accept(candidate, snapshot)
    assert [s.text for s in result.sources[0].segments if s.highlighted] == [original]


def test_partial_combining_and_changed_numbers_are_not_fuzzy(candidate, snapshot):
    snapshot["pages"][0]["text"] = "A\u0327\u0301 42"
    for excerpt in ["Á", "A\u0301\u0327 43"]:
        candidate["questions"] = candidate["questions"][:1]
        candidate["questions"][0]["references"][0]["excerpt"] = excerpt
        with pytest.raises(QuizRejected):
            accept(candidate, snapshot)


def test_false_claim_and_markup_are_inert_not_semantically_verified(candidate, snapshot):
    candidate["questions"][0]["question"] = '<script>doThing()</script> 2 + 2 = 9?'
    result = accept(candidate, snapshot)
    assert result.questions[0].question == candidate["questions"][0]["question"]
    assert "location-not-factual-review" in {n.code for n in result.notices}


def test_aggregate_text_bound(candidate, snapshot):
    q = candidate["questions"][0]
    q.update(question="q" * 1200, explanation="e" * 2400, options=[str(i) * 600 for i in range(4)])
    candidate["questions"] = [deepcopy(q) for _ in range(5)]
    with pytest.raises(QuizRejected, match="Shape rejected"):
        accept(candidate, snapshot)


def test_aggregate_context_limit_is_transactional(candidate, snapshot):
    # Nine distinct sources on 30k pages would exceed 240k; last question drops.
    snapshot["pages"] = [{"physicalPage": i, "text": f"p{i} " + "x" * 29996,
                           "sourceEligible": True, "excludedExcerpts": []} for i in range(1, 10)]
    q = candidate["questions"][1]
    candidate["questions"] = [dict(q, references=[{"physicalPage": i, "excerpt": f"p{i}"}]) for i in range(1, 10)]
    result = accept(candidate, snapshot)
    assert result.actual_count == 8
    assert len(result.sources) == 8
    assert sum(len(s.text) for source in result.sources for s in source.segments) <= 240000


def test_accepted_count_and_orphans_are_rejected(candidate, snapshot):
    data = accept(candidate, snapshot).model_dump()
    data["actualCount"] = 9
    with pytest.raises(ValidationError):
        AcceptedQuiz.model_validate(data)
    data["actualCount"] = 3
    data["questions"][0]["sourceIds"] = ["missing-source"]
    with pytest.raises(ValidationError):
        AcceptedQuiz.model_validate(data)


@pytest.mark.parametrize("excerpt", ["", "  \n\t "])
def test_empty_excerpt_is_source_failure_and_rolls_back_entire_question(candidate, snapshot, excerpt):
    candidate["questions"][0]["references"].append({"physicalPage": 1, "excerpt": excerpt})
    result = accept(candidate, snapshot)
    assert result.actual_count == 2
    assert [q.id for q in result.questions] == ["question-2", "question-3"]
    assert "normalized-match" not in {n.code for n in result.notices}
    assert all(source.match == "exact" for source in result.sources)


@pytest.mark.parametrize("options", [
    ["First", "First ", "Third", "Fourth"],
    ["Café", "Cafe\u0301", "Third", "Fourth"],
    ["First option", " First\t\n option ", "Third", "Fourth"],
])
def test_accepted_options_share_normalized_uniqueness_check(candidate, snapshot, options):
    data = accept(candidate, snapshot).model_dump()
    data["questions"][0]["options"] = options
    with pytest.raises(ValidationError):
        AcceptedQuiz.model_validate(data)


def test_option_uniqueness_never_rewrites_serialized_text(candidate, snapshot):
    options = [" First ", "Se\tcond", "Cafe\u0301", "Fourth"]
    candidate["questions"][0]["options"] = options
    result = accept(candidate, snapshot)
    assert result.questions[0].options == options
    assert result.model_dump()["questions"][0]["options"] == options
