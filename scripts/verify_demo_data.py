"""Thin local verifier. No parser, session, network, environment or cost-file access."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from pydantic import ValidationError
from backend.app.contracts import DemoManifest, PageSnapshot
from backend.app.summary_validation import SummaryRejected, accept_summary

VARIANTS = tuple((lang, detail) for lang in ("nb", "en") for detail in ("brief", "detailed"))
APPROVED_PDF_SHA256 = "5022ba76174adabef1b7dfceaa796f27ff78179231db12ec0e2e29faa0171084"
APPROVED_PAGES_SHA256 = "4183f358829cf667d9a3598cec01c96fcffac43409b5b4bdd1b320e90586f9aa"


def _unique_object(pairs):
    value = {}
    for key, item in pairs:
        if key in value:
            raise ValueError("Duplicate JSON field")
        value[key] = item
    return value


def _read_bytes(path, limit):
    if path.is_symlink() or not path.is_file() or path.stat().st_size > limit:
        raise ValueError("Invalid asset")
    with path.open("rb") as stream:
        raw = stream.read(limit + 1)
    if len(raw) > limit:
        raise ValueError("Invalid asset")
    return raw


def _read_json(path, limit):
    raw = _read_bytes(path, limit)
    return (json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_object),
            hashlib.sha256(raw).hexdigest())


def _digest(path):
    return hashlib.sha256(_read_bytes(path, 5_000_000)).hexdigest()


def verify_dataset(assets: Path) -> dict[str, str]:
    """Report exactly four statuses. Valid means structure/location, not factual review."""
    statuses = {f"{lang}-{detail}": "rejected" for lang, detail in VARIANTS}
    try:
        manifest_data, _ = _read_json(assets / "manifest.json", 30000)
        snapshot_data, snapshot_digest = _read_json(assets / "pages.json", 5_000_000)
        manifest = DemoManifest.model_validate(manifest_data)
        snapshot = PageSnapshot.model_validate(snapshot_data)
        if (manifest.pdf_sha256 != APPROVED_PDF_SHA256
                or _digest(assets / "source.pdf") != APPROVED_PDF_SHA256
                or manifest.document_id != "strategisk-ledelse-v2"
                or snapshot.document_id != manifest.document_id
                or snapshot.pdf_sha256 != manifest.pdf_sha256
                or manifest.pages_sha256 != APPROVED_PAGES_SHA256
                or snapshot_digest != manifest.pages_sha256
                or manifest.page_count != 26 or len(snapshot.pages) != 26
                or snapshot.original_language != "nb"
                or any(p.source_eligible != (2 <= p.physical_page <= 22) for p in snapshot.pages)):
            return statuses
        directory = assets / "summaries"
        actual = {p.name for p in directory.iterdir() if p.is_file() or p.is_symlink()}
        expected = {f"{key}.json" for key in statuses}
        if actual - expected:
            return statuses
        records = {(v.language, v.detail): v for v in manifest.variants}
        for language, detail in VARIANTS:
            key = f"{language}-{detail}"
            path = directory / f"{key}.json"
            if not path.exists():
                statuses[key] = "missing"
                continue
            try:
                candidate, candidate_digest = _read_json(path, 250000)
                if candidate_digest != records[(language, detail)].sha256:
                    continue
                accept_summary(candidate, snapshot, file_name=manifest.file_name,
                               language=language, detail=detail)
                statuses[key] = "valid"
            except (OSError, ValueError, ValidationError, SummaryRejected, RecursionError):
                pass
    except (OSError, ValueError, ValidationError, RecursionError):
        pass
    return statuses


def main(argv=None):
    parser = argparse.ArgumentParser(description="Verify saved structure/source locations; see demo/review for factual review.")
    parser.add_argument("--assets", type=Path, default=ROOT / "demo/assets")
    args = parser.parse_args(argv)
    statuses = verify_dataset(args.assets)
    for key, status in statuses.items():
        print(f"{key}: {status}")
    return 0 if all(value == "valid" for value in statuses.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
