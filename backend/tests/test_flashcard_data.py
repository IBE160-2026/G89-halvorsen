"""Language-specific authenticated saved-data checks, separate from editorial review."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

from backend.app.contracts import FlashcardAccepted, FlashcardInvalid, FlashcardUnavailable
from backend.app.demo_assets import _read_json
from backend.app.flashcard_assets import load_flashcard_candidate, load_flashcards, verify_dataset
from scripts.verify_flashcard_data import main

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "demo/assets"
VALID = {"nb": "valid", "en": "valid"}


@pytest.fixture
def assets(tmp_path):
    return Path(shutil.copytree(ASSETS, tmp_path / "owned-approved-test-copy"))


def rewrite(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def bind_digest(assets, language="nb"):
    path = assets / "flashcard-manifest.json"
    manifest = json.loads(path.read_text())
    for v in manifest["variants"]:
        if v["language"] == language:
            v["sha256"] = hashlib.sha256((assets / "flashcards" / f"{language}.json").read_bytes()).hexdigest()
    rewrite(path, manifest)


def mutate(assets, change, language="nb"):
    path = assets / "flashcards" / f"{language}.json"
    candidate = json.loads(path.read_text())
    change(candidate)
    rewrite(path, candidate)
    bind_digest(assets, language)


def test_production_both_languages_both_summary_details_and_no_mutation():
    before = {p: p.read_bytes() for p in ASSETS.rglob("*") if p.is_file()}
    assert verify_dataset(ASSETS) == VALID
    for language in VALID:
        brief = load_flashcards(language, "brief").root
        detailed = load_flashcards(language, "detailed").root
        assert isinstance(brief, FlashcardAccepted)
        assert brief == detailed
        assert brief.flashcards.language == language
        assert brief.flashcards.actual_count == 10
        assert len(brief.flashcards.sources) == 11
        assert all(s.original_language == "nb" for s in brief.flashcards.sources)
        assert len(brief.flashcards.cards[8].answer.source_ids) == 2
        assert "reduced-set" not in {n.code for n in brief.flashcards.notices}
    assert {p: p.read_bytes() for p in before} == before


def test_selected_missing_has_no_fallback_and_nonzero_cli(assets, capsys):
    (assets / "flashcards/nb.json").unlink()
    assert isinstance(load_flashcards("nb", assets=assets).root, FlashcardUnavailable)
    assert verify_dataset(assets) == {"nb": "unavailable", "en": "valid"}
    assert main(["--assets", str(assets)]) == 1
    assert capsys.readouterr().out == "nb: unavailable\nen: valid\n"


@pytest.mark.parametrize("language,detail", [("nn", "brief"), ("../../private", "brief"), ("en", "unknown")])
def test_invalid_selector_is_typed_invalid(assets, language, detail):
    assert isinstance(load_flashcards(language, detail, assets).root, FlashcardInvalid)


@pytest.mark.parametrize("name", ["source.pdf", "pages.json", "manifest.json", "flashcard-manifest.json"])
def test_missing_tampered_shared_assets_reject_both(assets, name):
    p = assets / name
    p.write_bytes(b"owned tampered data")
    assert verify_dataset(assets) == {"nb": "invalid", "en": "invalid"}
    p.unlink()
    assert verify_dataset(assets) == {"nb": "unavailable", "en": "unavailable"}


def test_wrong_language_rejects_selected_only(assets):
    mutate(assets, lambda c: c.update(language="en"))
    assert verify_dataset(assets) == {"nb": "invalid", "en": "valid"}


def test_bad_reference_filters_whole_card_and_zero_usable_fails(assets):
    mutate(assets, lambda c: c["cards"][0]["references"].append({"physicalPage": 4, "excerpt": "missing owned reference"}))
    result = load_flashcards("nb", assets=assets).root
    assert isinstance(result, FlashcardAccepted)
    assert result.flashcards.actual_count == 9
    assert result.flashcards.cards[0].id == "card-2"
    assert "reduced-set" in {n.code for n in result.flashcards.notices}
    notice = next(n for n in result.flashcards.notices if n.code == "reduced-set")
    assert "9 usable cards" in notice.text
    def make_unusable(c):
        for q in c["cards"]:
            q["references"][0]["excerpt"] = "owned nonmatching"
    mutate(assets, make_unusable)
    assert verify_dataset(assets) == {"nb": "invalid", "en": "valid"}


@pytest.mark.parametrize("duplicate", ["root", "card", "reference", "manifest"])
def test_duplicate_json_keys_reject_before_filtering(assets, duplicate):
    p = assets / ("flashcard-manifest.json" if duplicate == "manifest" else "flashcards/nb.json")
    text = p.read_text()
    if duplicate == "root":
        text = text.replace('"language": "nb"', '"language": "en", "language": "nb"', 1)
    elif duplicate == "card":
        text = text.replace('"front":', '"front": "duplicate", "front":', 1)
    elif duplicate == "reference":
        text = text.replace('"physicalPage": 4', '"physicalPage": 1, "physicalPage": 4', 1)
    else:
        text = text.replace('"version": 1', '"version": 2, "version": 1', 1)
    p.write_text(text)
    if duplicate != "manifest":
        bind_digest(assets)
    assert verify_dataset(assets) == ({"nb": "invalid", "en": "invalid"} if duplicate == "manifest" else {"nb": "invalid", "en": "valid"})


def test_same_buffer_digest_and_parse(tmp_path):
    path = tmp_path / "owned.json"
    raw = b'{"a":1}'
    path.write_bytes(raw)
    value, digest = _read_json(path, 100)
    path.write_text('{"a":2}')
    assert value == {"a": 1}
    assert digest == hashlib.sha256(raw).hexdigest()


def test_loader_authenticates_same_buffer_and_revalidates_every_load(assets, monkeypatch):
    import backend.app.flashcard_assets as module
    original = module._read_json
    selected = assets / "flashcards/nb.json"
    def replace_after_read(path, limit):
        value, digest = original(path, limit)
        if path == selected:
            selected.write_text("owned unreviewed replacement")
        return value, digest
    monkeypatch.setattr(module, "_read_json", replace_after_read)
    assert isinstance(load_flashcards("nb", assets=assets).root, FlashcardAccepted)
    assert isinstance(load_flashcards("nb", assets=assets).root, FlashcardInvalid)


def test_stale_review_digest_never_accepts_changed_valid_content(assets):
    path = assets / "flashcards/nb.json"
    data = json.loads(path.read_text())
    data["cards"][0]["answer"] += " Owned unreviewed addition."
    rewrite(path, data)
    assert verify_dataset(assets) == {"nb": "invalid", "en": "valid"}


def test_coordinated_changed_snapshot_cannot_replace_pinned_original(assets):
    path = assets / "pages.json"
    data = json.loads(path.read_text()); data["pages"][3]["text"] += " owned unreviewed"
    rewrite(path, data)
    for name in ("manifest.json", "flashcard-manifest.json"):
        path = assets / name
        data = json.loads(path.read_text()); data["pagesSha256"] = hashlib.sha256((assets / "pages.json").read_bytes()).hexdigest()
        rewrite(path, data)
    assert verify_dataset(assets) == {"nb": "invalid", "en": "invalid"}


@pytest.mark.parametrize("kind", ["file-link", "dangling-link", "dir-link", "fifo", "directory", "oversized", "extra"])
def test_links_special_files_oversize_and_extra_catalogue_entries_reject(assets, tmp_path, kind):
    path = assets / "flashcards/nb.json"
    if kind == "extra":
        (assets / "flashcards/unapproved.json").write_text("owned")
    elif kind == "dir-link":
        directory = assets / "flashcards"; directory.rename(assets / "held")
        directory.symlink_to(assets / "held", target_is_directory=True)
    else:
        path.unlink()
        if kind == "file-link":
            path.symlink_to(assets / "flashcards/en.json")
        elif kind == "dangling-link":
            path.symlink_to(tmp_path / "absent")
        elif kind == "fifo":
            os.mkfifo(path)
        elif kind == "directory":
            path.mkdir()
        elif kind == "oversized":
            path.write_bytes(b" " * 250001)
    assert isinstance(load_flashcards("nb", assets=assets).root, FlashcardInvalid)


def test_bounded_bad_utf8_nested_json_and_nonobject_fail_safely(assets):
    path = assets / "flashcards/nb.json"
    for raw in (b'\xff', b'[' * 2000 + b']' * 2000, b'[]', b'null'):
        path.write_bytes(raw)
        bind_digest(assets)
        assert isinstance(load_flashcards("nb", assets=assets).root, FlashcardInvalid)


def test_location_is_not_factual_acceptance(assets):
    mutate(assets, lambda c: c["cards"][0].update(answer="Owned false claim: two plus two is nine."))
    assert verify_dataset(assets) == VALID


def test_safe_failure_privacy(assets, capsys):
    (assets / "flashcards/nb.json").write_text('{"secret-private-study-content":')
    assert main(["--assets", str(assets)]) == 1
    output = capsys.readouterr()
    assert output.out == "nb: invalid\nen: valid\n"
    assert output.err == ""
    for forbidden in ("secret-private-study-content", str(assets), "Traceback", "excerpt", "synthetic-unrelated"):
        assert forbidden not in output.out


@pytest.mark.parametrize("state", ["valid", "unavailable", "invalid"])
def test_fresh_process_no_key_synthetic_key_denied_network_and_cost_isolation(assets, tmp_path, state):
    if state == "unavailable":
        (assets / "flashcards/nb.json").unlink()
    elif state == "invalid":
        (assets / "flashcards/nb.json").write_text("owned invalid")
    cost = tmp_path / "owned-costs.json"
    cost.write_bytes(b"owned cost sentinel must not be read or changed")
    paths = [ROOT / ".local", ROOT / "demo/assets", ROOT / "demo/review", assets]
    before = {p: p.read_bytes() for parent in paths for p in parent.rglob("*") if p.is_file()}
    runner = r'''
import builtins, os, runpy, socket, sys
script, assets, cost = sys.argv[1:]
def denied(*args, **kwargs):
    raise AssertionError("Network forbidden before verifier import")
socket.socket.connect = denied
socket.socket.connect_ex = denied
socket.create_connection = denied
socket.getaddrinfo = denied
# Detect even read-only cost access; no provider/service/bootstrap import is allowed.
def audit(event, args):
    if event == 'open' and isinstance(args[0], (str, bytes, os.PathLike)):
        path = os.fsdecode(args[0])
        if path == cost or 'ai-study-buddy-costs' in path:
            raise AssertionError('Cost access forbidden')
sys.addaudithook(audit)
sys.argv = [script, '--assets', assets]
try:
    runpy.run_path(script, run_name='__main__')
finally:
    assert 'backend.app.main' not in sys.modules
    assert 'backend.app.sessions' not in sys.modules
    assert not any(name.startswith(('openai', 'pypdf', 'pdfplumber')) for name in sys.modules)
'''
    outputs = []
    for key in (None, "synthetic-unrelated-flashcard-test-key"):
        env = os.environ.copy(); env.pop("OPENAI_API_KEY", None)
        env["AI_STUDY_BUDDY_COST_FILE"] = str(cost)
        if key:
            env["OPENAI_API_KEY"] = key
        result = subprocess.run([sys.executable, "-c", runner, str(ROOT / "scripts/verify_flashcard_data.py"), str(assets), str(cost)], cwd=ROOT, env=env, capture_output=True, text=True, timeout=15)
        assert result.returncode == (0 if state == "valid" else 1), result.stderr
        assert result.stderr == ""
        outputs.append(result.stdout)
    assert outputs[0] == outputs[1] == f"nb: {state}\nen: valid\n"
    assert {p: p.read_bytes() for parent in paths for p in parent.rglob("*") if p.is_file()} == before
    assert cost.read_bytes() == b"owned cost sentinel must not be read or changed"
    assert not (ROOT / ".local/ai-study-buddy-costs").exists()


def test_candidate_helper_cannot_bypass_pinned_document_validation(assets):
    from backend.app.demo_assets import AssetRejected, load_document
    previously_loaded = load_document(assets)
    (assets / "pages.json").write_text("owned tampered snapshot")
    with pytest.raises(AssetRejected):
        load_flashcard_candidate("nb", assets=assets)
    with pytest.raises(TypeError, match="document"):
        load_flashcard_candidate("nb", assets=assets, document=previously_loaded)
