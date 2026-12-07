"""Owned labelled synthetic matrix; location acceptance never proves truth."""
from copy import deepcopy
import json
from pathlib import Path

import pytest
from pydantic import ValidationError

from backend.app.contracts import AcceptedFlashcards, FlashcardCandidate
from backend.app.flashcard_validation import FlashcardRejected, accept_flashcards
from backend.app import summary_validation

FIXTURES = Path(__file__).parent / "fixtures/flashcards"


@pytest.fixture
def candidate():
    return json.loads((FIXTURES / "candidate.json").read_text())


@pytest.fixture
def snapshot():
    return json.loads((FIXTURES / "snapshot.json").read_text())


def accept(candidate, snapshot, **kwargs):
    return accept_flashcards(candidate, snapshot, file_name="Owned fixture.pdf", language="nb", **kwargs)


def test_order_fronts_counts_original_context_and_round_trip(candidate, snapshot):
    result = accept(candidate, snapshot)
    assert result.actual_count == 3
    assert [(card.front, card.answer.text) for card in result.cards] == [
        (card["front"], card["answer"]) for card in candidate["cards"]
    ]
    assert len({card["answer"] for card in candidate["cards"]}) == 3
    assert [q.id for q in result.cards] == ["card-1", "card-2", "card-3"]
    assert result.cards[2].answer.source_ids == ["source-3", "source-2"]
    assert result.sources[0].match == "normalized"
    assert [s.text for s in result.sources[0].segments if s.highlighted] == ["Cafe\u0301\t\n   strategi."]
    assert "".join(s.text for s in result.sources[0].segments) == snapshot["pages"][0]["text"]
    assert {n.code for n in result.notices} == {"saved-material", "location-not-factual-review", "limited-source-scope", "normalized-match", "reduced-set"}
    assert AcceptedFlashcards.model_validate_json(result.model_dump_json()) == result
    assert "score" not in result.model_dump_json().lower()


SHAPE_CASES = [
    ("missing-front", lambda c: c["cards"][0].pop("front")),
    ("missing-answer", lambda c: c["cards"][0].pop("answer")),
    ("blank-answer", lambda c: c["cards"][0].update(answer="  ")),
    ("answer-object", lambda c: c["cards"][0].update(answer={"text": "bad"})),
    ("front-number", lambda c: c["cards"][0].update(front=5)),
    ("quiz-key-authority", lambda c: c["cards"][0].update(correctOptionIndex=0)),
    ("quiz-options-authority", lambda c: c["cards"][0].update(options=["a"])),
    ("practice-authority", lambda c: c.update(score=10)),
    ("extra-authority", lambda c: c.update({"actualCount": 99})),
    ("card-id", lambda c: c["cards"][0].update({"id": "owned"})),
    ("version-bool", lambda c: c.update({"version": True})),
    ("version-float", lambda c: c.update({"version": 1.0})),
    ("wrong-version", lambda c: c.update({"version": 2})),
    ("unknown-language", lambda c: c.update({"language": "nn"})),
    ("empty-set", lambda c: c.update({"cards": []})),
    ("too-many", lambda c: c.update({"cards": c["cards"] * 4})),
    ("blank-front", lambda c: c["cards"][0].update({"front": "\n"})),
    ("long-front", lambda c: c["cards"][0].update({"front": "x" * 1201})),
    ("long-answer", lambda c: c["cards"][0].update({"answer": "x" * 2401})),
    ("empty-references", lambda c: c["cards"][0].update({"references": []})),
    ("too-many-references", lambda c: c["cards"][0].update({"references": c["cards"][0]["references"] * 9})),
    ("long-excerpt", lambda c: c["cards"][0]["references"][0].update({"excerpt": "x" * 4001})),
    ("page-bool", lambda c: c["cards"][0]["references"][0].update({"physicalPage": True})),
    ("page-zero", lambda c: c["cards"][0]["references"][0].update({"physicalPage": 0})),
]


@pytest.mark.parametrize("label,mutate", SHAPE_CASES, ids=[x[0] for x in SHAPE_CASES])
def test_whole_shape_rejected_before_any_source_checks(candidate, snapshot, monkeypatch, label, mutate):
    # An earlier bad source may not hide a malformed later item.
    candidate["cards"][2]["references"][0]["excerpt"] = "missing"
    mutate(candidate)
    def forbidden(*args):
        pytest.fail("source resolution ran before whole-shape rejection")
    monkeypatch.setattr(summary_validation, "_locate", forbidden)
    with pytest.raises(FlashcardRejected, match="Shape rejected"):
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
def test_bad_reference_removes_whole_card_with_no_orphan_sources(candidate, snapshot, reference):
    candidate["cards"][0]["references"].append(reference)
    result = accept(candidate, snapshot)
    assert [q.id for q in result.cards] == ["card-2", "card-3"]
    assert result.actual_count == 2
    assert [(card.front, card.answer.text) for card in result.cards] == [
        (card["front"], card["answer"]) for card in candidate["cards"][1:]
    ]
    assert not any(s.match == "normalized" for s in result.sources)
    assert "normalized-match" not in {n.code for n in result.notices}
    assert {s for q in result.cards for s in q.answer.source_ids} == {s.id for s in result.sources}


def test_zero_valid_fails_and_inputs_never_mutate(candidate, snapshot):
    for q in candidate["cards"]:
        q["references"][0]["excerpt"] = "missing"
    original = deepcopy(candidate)
    with pytest.raises(FlashcardRejected, match="No usable cards"):
        accept(candidate, snapshot)
    assert candidate == original


def test_wrong_language_and_constructed_model_revalidate(candidate, snapshot):
    candidate["language"] = "en"
    with pytest.raises(FlashcardRejected, match="Settings rejected"):
        accept(candidate, snapshot)
    candidate["language"] = "nb"
    model = FlashcardCandidate.model_validate(candidate)
    model.cards.pop()
    object.__setattr__(model.cards[0], "front", "")
    with pytest.raises(FlashcardRejected, match="Shape rejected"):
        accept(model, snapshot)


def test_duplicate_references_deduplicate_without_reordering(candidate, snapshot):
    candidate["cards"][0]["references"] *= 2
    result = accept(candidate, snapshot)
    assert result.cards[0].answer.source_ids == ["source-1", "source-1"]
    assert len(result.sources) == 3


def test_repeated_excerpt_skips_excluded_occurrence(candidate, snapshot):
    snapshot["pages"][1].update({"text": "same excluded | same", "excludedExcerpts": ["same excluded"]})
    candidate["cards"] = [candidate["cards"][0]]
    candidate["cards"][0]["references"] = [{"physicalPage": 2, "excerpt": "same"}]
    result = accept(candidate, snapshot)
    assert [s.text for s in result.sources[0].segments] == ["same excluded | ", "same"]


def test_empty_surrounding_context_is_valid(candidate, snapshot):
    snapshot["pages"][0]["text"] = "Café strategi."
    candidate["cards"] = candidate["cards"][:1]
    result = accept(candidate, snapshot)
    assert [(s.text, s.highlighted) for s in result.sources[0].segments] == [("Café strategi.", True)]


@pytest.mark.parametrize("original,excerpt", [("가", "가"), ("A\u0301\u0327", "Á\u0327"), ("å\n \t b", "å b")])
def test_unicode_original_boundaries(candidate, snapshot, original, excerpt):
    snapshot["pages"][0]["text"] = f"before {original} after"
    candidate["cards"] = candidate["cards"][:1]
    candidate["cards"][0]["references"][0]["excerpt"] = excerpt
    result = accept(candidate, snapshot)
    assert [s.text for s in result.sources[0].segments if s.highlighted] == [original]


def test_partial_combining_and_changed_numbers_are_not_fuzzy(candidate, snapshot):
    snapshot["pages"][0]["text"] = "A\u0327\u0301 42"
    for excerpt in ["Á", "A\u0301\u0327 43"]:
        candidate["cards"] = candidate["cards"][:1]
        candidate["cards"][0]["references"][0]["excerpt"] = excerpt
        with pytest.raises(FlashcardRejected):
            accept(candidate, snapshot)


def test_false_claim_and_markup_are_inert_not_semantically_verified(candidate, snapshot):
    candidate["cards"][0]["front"] = '<script>doThing()</script> 2 + 2 = 9?'
    result = accept(candidate, snapshot)
    assert result.cards[0].front == candidate["cards"][0]["front"]
    assert "location-not-factual-review" in {n.code for n in result.notices}


def test_aggregate_text_bound(candidate, snapshot):
    q = candidate["cards"][0]
    q.update(front="q" * 1200, answer="e" * 2400)
    candidate["cards"] = [deepcopy(q) for _ in range(7)]
    with pytest.raises(FlashcardRejected, match="Shape rejected"):
        accept(candidate, snapshot)


def test_aggregate_context_limit_is_transactional(candidate, snapshot):
    # Nine distinct sources on 30k pages would exceed 240k; last card drops.
    snapshot["pages"] = [{"physicalPage": i, "text": f"p{i} " + "x" * 29996,
                           "sourceEligible": True, "excludedExcerpts": []} for i in range(1, 10)]
    q = candidate["cards"][1]
    candidate["cards"] = [dict(q, references=[{"physicalPage": i, "excerpt": f"p{i}"}]) for i in range(1, 10)]
    result = accept(candidate, snapshot)
    assert result.actual_count == 8
    assert len(result.sources) == 8
    assert sum(len(s.text) for source in result.sources for s in source.segments) <= 240000


def test_accepted_count_and_orphans_are_rejected(candidate, snapshot):
    data = accept(candidate, snapshot).model_dump()
    data["actualCount"] = 9
    with pytest.raises(ValidationError):
        AcceptedFlashcards.model_validate(data)
    data["actualCount"] = 3
    data["cards"][0]["answer"]["sourceIds"] = ["missing-source"]
    with pytest.raises(ValidationError):
        AcceptedFlashcards.model_validate(data)


@pytest.mark.parametrize("excerpt", ["", "  \n\t "])
def test_empty_excerpt_is_source_failure_and_rolls_back_entire_card(candidate, snapshot, excerpt):
    candidate["cards"][0]["references"].append({"physicalPage": 1, "excerpt": excerpt})
    result = accept(candidate, snapshot)
    assert result.actual_count == 2
    assert [q.id for q in result.cards] == ["card-2", "card-3"]
    assert "normalized-match" not in {n.code for n in result.notices}
    assert all(source.match == "exact" for source in result.sources)


def test_exported_front_and_answer_schema_rejects_whitespace(candidate, snapshot):
    import re
    candidate_schema = FlashcardCandidate.model_json_schema()
    accepted_schema = AcceptedFlashcards.model_json_schema()
    fields = [candidate_schema["$defs"]["FlashcardCandidateItem"]["properties"][name]
              for name in ("front", "answer")]
    fields += [accepted_schema["$defs"]["AcceptedFlashcard"]["properties"]["front"],
               accepted_schema["$defs"]["AcceptedFlashcardAnswer"]["properties"]["text"]]
    for field in fields:
        assert not re.search(field["pattern"], " \n\t")
        assert re.search(field["pattern"], " retained text ")
