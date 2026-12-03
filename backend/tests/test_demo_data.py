"""Production asset identity/location checks, distinct from original-PDF claim review."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest
from scripts.verify_demo_data import VARIANTS, main, verify_dataset
from backend.app.contracts import AcceptedSummary
from backend.app.summary_validation import accept_summary

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "demo/assets"
VALID = {f"{a}-{b}": "valid" for a, b in VARIANTS}


@pytest.fixture
def assets(tmp_path):
    return Path(shutil.copytree(ASSETS, tmp_path / "approved-test-copy"))


def rewrite(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def change_candidate(assets, change, key="nb-brief"):
    path = assets / "summaries" / f"{key}.json"
    candidate = json.loads(path.read_text())
    change(candidate)
    rewrite(path, candidate)
    bind_candidate_digest(assets, key)


def bind_candidate_digest(assets, key="nb-brief"):
    path = assets / "summaries" / f"{key}.json"
    manifest_path = assets / "manifest.json"
    manifest = json.loads(manifest_path.read_text())
    for record in manifest["variants"]:
        if f'{record["language"]}-{record["detail"]}' == key:
            record["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
    rewrite(manifest_path, manifest)


def test_four_production_variants_pass_without_mutating_assets():
    before = {p: p.read_bytes() for p in ASSETS.rglob("*") if p.is_file()}
    assert verify_dataset(ASSETS) == VALID
    assert {p: p.read_bytes() for p in before} == before
    snapshot = json.loads((ASSETS / "pages.json").read_text())
    manifest = json.loads((ASSETS / "manifest.json").read_text())
    for language, detail in VARIANTS:
        candidate = json.loads((ASSETS / f"summaries/{language}-{detail}.json").read_text())
        accepted = accept_summary(candidate, snapshot, file_name=manifest["fileName"], language=language, detail=detail)
        assert isinstance(accepted, AcceptedSummary)
        assert all(s.original_language == "nb" and 2 <= s.physical_page <= 22 for s in accepted.sources)
        assert accepted.language == language and accepted.detail == detail
        assert {n.code for n in accepted.notices} >= {"limited-source-scope", "location-not-factual-review"}


@pytest.mark.parametrize("key", VALID)
def test_missing_variant_is_reported_without_fallback(assets, key):
    (assets / "summaries" / f"{key}.json").unlink()
    assert verify_dataset(assets) == {**VALID, key: "missing"}
    assert main(["--assets", str(assets)]) == 1


def test_extra_variant_rejects_set(assets):
    shutil.copyfile(assets / "summaries/nb-brief.json", assets / "summaries/fr-brief.json")
    assert set(verify_dataset(assets).values()) == {"rejected"}


@pytest.mark.parametrize("mutate", [
    lambda m: m["variants"].append(m["variants"][0]),
    lambda m: m["variants"].__setitem__(1, m["variants"][0]),
    lambda m: m.update(pdfSha256="0" * 64),
    lambda m: m.update(documentId="arbitrary-substitute"),
    lambda m: m.update(pageCount=25),
    lambda m: m.update(extra="unknown"),
])
def test_duplicate_extra_wrong_manifest_rejects(assets, mutate):
    path = assets / "manifest.json"
    value = json.loads(path.read_text())
    mutate(value)
    rewrite(path, value)
    assert set(verify_dataset(assets).values()) == {"rejected"}


@pytest.mark.parametrize("change", [
    lambda v: v.update(language="en"),
    lambda v: v.update(detail="detailed"),
    lambda v: v["blocks"][1]["items"][0]["references"][0].update(physicalPage=1),
    lambda v: v["blocks"][1]["items"][0]["references"][0].update(excerpt="not in the source"),
    lambda v: v["blocks"][1]["items"][0]["references"].append({"physicalPage": 4, "excerpt": "one bad source"}),
    lambda v: v["blocks"].append({"type": "unknown"}),
])
def test_wrong_settings_shape_or_one_bad_source_rejects_whole_variant(assets, change):
    change_candidate(assets, change)
    assert verify_dataset(assets) == {**VALID, "nb-brief": "rejected"}


@pytest.mark.parametrize("name", ["source.pdf", "pages.json", "manifest.json"])
def test_missing_or_tampered_shared_asset_rejects_all(assets, name):
    path = assets / name
    path.write_bytes(b"tampered")
    assert set(verify_dataset(assets).values()) == {"rejected"}
    path.unlink()
    assert set(verify_dataset(assets).values()) == {"rejected"}


def test_duplicate_json_fields_do_not_override_app_owned_settings(assets):
    path = assets / "summaries/nb-brief.json"
    path.write_text(path.read_text().replace('"language": "nb"', '"language": "en", "language": "nb"'))
    bind_candidate_digest(assets)
    assert verify_dataset(assets) == {**VALID, "nb-brief": "rejected"}


def test_location_is_deliberately_separate_from_factual_review(assets):
    change_candidate(assets, lambda v: v["blocks"][1]["items"][0]["content"][1].update(
        text="Owned negative test: a false claim can still cite a located passage."))
    assert verify_dataset(assets) == VALID
    # This is why demo/review/quality.md separately checks every actual production claim.


@pytest.mark.parametrize("state", ["valid", "missing", "rejected"])
def test_key_free_and_synthetic_key_same_status_denied_network_no_cost_changes(assets, state):
    if state == "missing":
        (assets / "summaries/nb-brief.json").unlink()
    elif state == "rejected":
        (assets / "summaries/nb-brief.json").write_text("invalid")
    expected = {**VALID, "nb-brief": state} if state != "valid" else VALID
    paths = [ROOT / ".local", ROOT / "demo/assets", ROOT / "demo/review", assets]
    before = {p: p.read_bytes() for parent in paths for p in parent.rglob("*") if p.is_file()}
    # A fresh interpreter denies networking before the target's first import.
    runner = '''
import runpy, socket, sys
def denied(*args, **kwargs):
    raise AssertionError("Network forbidden before verifier import")
socket.socket.connect = denied
socket.socket.connect_ex = denied
socket.create_connection = denied
socket.getaddrinfo = denied
script, assets = sys.argv[1:]
sys.argv = [script, "--assets", assets]
runpy.run_path(script, run_name="__main__")
'''
    outputs = []
    for key in (None, "synthetic-unrelated-summary-test-key"):
        env = os.environ.copy()
        env.pop("OPENAI_API_KEY", None)
        if key is not None:
            env["OPENAI_API_KEY"] = key
        result = subprocess.run([sys.executable, "-c", runner, str(ROOT / "scripts/verify_demo_data.py"), str(assets)],
                                cwd=ROOT, env=env, capture_output=True, text=True, timeout=15)
        assert result.returncode == (0 if state == "valid" else 1)
        assert result.stderr == ""
        outputs.append(result.stdout)
    assert outputs[0] == outputs[1] == "".join(f"{key}: {status}\n" for key, status in expected.items())
    after = {p: p.read_bytes() for parent in paths for p in parent.rglob("*") if p.is_file()}
    assert before == after
    assert not (ROOT / ".local/ai-study-buddy-costs").exists()


def test_failure_status_only_never_content_paths_or_tracebacks(assets, capsys):
    (assets / "summaries/nb-brief.json").write_text('{"secret-private-content":')
    assert main(["--assets", str(assets)]) == 1
    output = capsys.readouterr()
    assert output.err == ""
    assert output.out == "".join(f'{key}: {"rejected" if key == "nb-brief" else "valid"}\n' for key in VALID)
    for forbidden in ("secret-private-content", str(assets), "Traceback", "excerpt", "synthetic-unrelated"):
        assert forbidden not in output.out


def test_approved_pdf_is_sole_git_exception():
    import subprocess
    result = subprocess.run(["git", "check-ignore", "demo/assets/source.pdf"], cwd=ROOT, capture_output=True)
    assert result.returncode == 1
    result = subprocess.run(["git", "check-ignore", "private/evidence.pdf", "demo/assets/unapproved.pdf",
                             "demo/review/private/extract.txt"], cwd=ROOT, capture_output=True, text=True)
    assert set(result.stdout.splitlines()) == {"private/evidence.pdf", "demo/assets/unapproved.pdf", "demo/review/private/extract.txt"}


def test_coordinated_unapproved_pdf_and_matching_manifest_snapshot_digests_reject(assets):
    # Owned synthetic substitute: every mutable digest agrees, so rejection must
    # enforce the independently fixed approved-document identity.
    pdf = assets / "source.pdf"
    pdf.write_bytes(b"%PDF-1.4\n% owned synthetic unapproved test substitute\n%%EOF\n")
    substitute_digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
    pages_path = assets / "pages.json"
    pages = json.loads(pages_path.read_text())
    pages["pdfSha256"] = substitute_digest
    rewrite(pages_path, pages)
    manifest_path = assets / "manifest.json"
    manifest = json.loads(manifest_path.read_text())
    manifest["pdfSha256"] = substitute_digest
    manifest["pagesSha256"] = hashlib.sha256(pages_path.read_bytes()).hexdigest()
    rewrite(manifest_path, manifest)
    assert manifest["pdfSha256"] == pages["pdfSha256"] == hashlib.sha256(pdf.read_bytes()).hexdigest()
    assert manifest["pagesSha256"] == hashlib.sha256(pages_path.read_bytes()).hexdigest()
    assert set(verify_dataset(assets).values()) == {"rejected"}
    assert main(["--assets", str(assets)]) == 1


def test_valid_candidate_with_stale_reviewed_digest_is_rejected(assets):
    path = assets / "summaries/nb-brief.json"
    value = json.loads(path.read_text())
    value["blocks"][1]["items"][0]["content"][1]["text"] += " Owned unreviewed text."
    rewrite(path, value)
    assert verify_dataset(assets) == {**VALID, "nb-brief": "rejected"}
    assert main(["--assets", str(assets)]) == 1


@pytest.mark.parametrize("coordinate_manifest", [False, True])
def test_valid_but_changed_snapshot_never_replaces_frozen_original(assets, coordinate_manifest):
    path = assets / "pages.json"
    value = json.loads(path.read_text())
    value["pages"][3]["text"] += " Owned synthetic unreviewed addition."
    rewrite(path, value)
    if coordinate_manifest:
        manifest_path = assets / "manifest.json"
        manifest = json.loads(manifest_path.read_text())
        manifest["pagesSha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
        rewrite(manifest_path, manifest)
    assert set(verify_dataset(assets).values()) == {"rejected"}
    assert main(["--assets", str(assets)]) == 1


def test_file_replaced_after_parse_cannot_authenticate_other_content(monkeypatch, assets):
    import scripts.verify_demo_data as module
    path = assets / "summaries/nb-brief.json"
    reviewed_bytes = path.read_bytes()
    value = json.loads(reviewed_bytes)
    value["blocks"][1]["items"][0]["content"][1]["text"] += " Owned unreviewed alteration."
    rewrite(path, value)
    read = module._read_json
    def replacing_reader(file, limit):
        result = read(file, limit)
        if file == path:
            path.write_bytes(reviewed_bytes)
        return result
    monkeypatch.setattr(module, "_read_json", replacing_reader)
    assert verify_dataset(assets) == {**VALID, "nb-brief": "rejected"}


@pytest.mark.skipif(not hasattr(os, "mkfifo"), reason="POSIX FIFO input; native Windows remains unverified")
@pytest.mark.parametrize("name", ["source.pdf", "pages.json", "summaries/nb-brief.json"])
def test_nonregular_assets_reject_without_opening_a_fifo(assets, name):
    path = assets / name
    path.unlink()
    os.mkfifo(path)
    statuses = verify_dataset(assets)
    expected = {**VALID, "nb-brief": "rejected"} if name.startswith("summaries/") else {k: "rejected" for k in VALID}
    assert statuses == expected
    assert main(["--assets", str(assets)]) == 1
