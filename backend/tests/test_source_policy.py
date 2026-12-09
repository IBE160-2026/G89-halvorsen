"""Owned synthetic text evidence; no representative-PDF quality claims."""
import asyncio
from dataclasses import FrozenInstanceError
import pytest
from backend.app.pdf_ipc import PdfResult, PhysicalPage, PageDiagnostic, PdfRequest, encode, parse_result, PdfFailure
from backend.app.source_policy import assess_source


def result(*pages):
    return PdfResult("a" * 43, "b" * 43, tuple(PhysicalPage(i, *p) for i, p in enumerate(pages, 1)))


def assess(*pages):
    return asyncio.run(assess_source(result(*pages)))


@pytest.mark.parametrize("text", ["", " \n", "123\n--- •", "Figure 1\nTable 2\nPage 3\nImage"])
def test_observable_insufficient_content(text):
    assert assess((text,)).code == "insufficient-text"


@pytest.mark.parametrize("text", ["2 + 2 = 4", "Water", "A", "A useful short source.", "• Read this", "Footer moved\nMeaningful text"])
def test_no_invented_minimum_or_bullet_footer_stop(text):
    scope = assess((text,)).scope
    assert scope and scope.retained_codepoints == len(text)


def test_immutable_original_slots_and_exact_exclusion_boundaries():
    original = result(("Useful.\nunsafe table\nMore text.", (PageDiagnostic("unsafe-span", 8, 21),)),
                      ("",), ("", (PageDiagnostic("image"),)))
    outcome = asyncio.run(assess_source(original))
    scope = outcome.scope
    assert scope.original is original
    assert scope.eligible(original.pages[0]) == ((0, 8), (21, 31))
    assert [p.physical_page for p in scope.pages] == [1, 2, 3]
    assert original.pages[0].text == "Useful.\nunsafe table\nMore text."
    assert [(n.code, n.pages) for n in scope.notices] == [("excluded-text", (1,)), ("graphical-material", (3,))]
    with pytest.raises(FrozenInstanceError): scope.original.pages[0].text = "changed"


def test_graphic_warning_and_empty_slots_do_not_prove_unusable_or_scan():
    scope = assess(("Useful", (PageDiagnostic("image"), PageDiagnostic("parser-warning"))), ("",)).scope
    assert scope and len(scope.notices) == 1
    assert "scan" not in str(scope.notices) and "blank" not in str(scope.notices)


def test_exact_retained_bound_independent_of_large_original():
    assert assess(("a" * 100_000,)).scope.retained_codepoints == 100_000
    assert assess(("a" * 100_001,)).code == "retained-limit"
    scope = assess(("a" * 100_000 + "x" * 200_000,
                    (PageDiagnostic("unsafe-span", 100_000, 300_000),))).scope
    assert scope.retained_codepoints == 100_000 and len(scope.pages[0].text) == 300_000


def test_no_remainder_or_unisolatable_corruption_stops():
    assert assess(("Useful", (PageDiagnostic("unsafe-span", 0, 6),))).code == "insufficient-text"
    assert assess(("Useful", (PageDiagnostic("unreliable-unlocated"),))).code == "unreliable-text"


@pytest.mark.parametrize("diagnostics", [[{"kind": "unsafe-span", "start": True, "end": 2}],
    [{"kind": "unsafe-span", "start": 1, "end": 100}],
    [{"kind": "guessed-blank", "start": None, "end": None}],
    [{"kind": "image", "start": 0, "end": 1}],
    [{"kind": "image", "start": None, "end": None}] * 129])
def test_ipc_rejects_unsupported_unbounded_or_invalid_evidence(diagnostics):
    value = result(("Useful",)).payload()
    value["pages"][0]["diagnostics"] = diagnostics
    with pytest.raises(PdfFailure):
        parse_result(encode(value), PdfRequest("a" * 43, "b" * 43))


@pytest.mark.parametrize("text", ["Side 1", "Fig. 1 / Table 2", "Side 1 / Page 2", "Figur 2; Tabell 3"])
def test_supported_combined_norwegian_english_labels_only(text):
    assert assess((text,)).code == "insufficient-text"


@pytest.mark.parametrize("text", ["Fig. 1 shows water", "Table 2: Water 4", "Side 1 forklarer vann", "2 + 2 = 4", "A"])
def test_labels_do_not_discard_ordinary_or_table_figure_text(text):
    assert assess((text,)).scope


def test_adversarial_label_whitespace_scan_is_bounded_and_cancellable():
    async def scenario():
        source = result(("Figure" + " " * 900000 + "!",))
        task = asyncio.create_task(assess_source(source))
        # The bounded first scan unit yields while the long line is incomplete.
        await asyncio.sleep(0)
        await asyncio.sleep(0)
        assert not task.done()
        task.cancel()
        with pytest.raises(asyncio.CancelledError):
            await asyncio.wait_for(task, .5)
        outcome = await asyncio.wait_for(assess_source(result(("Figure" + " " * 10000 + "!",))), .5)
        assert outcome.code == "insufficient-text"
    asyncio.run(scenario())
