"""Bounded authenticated local saved assets. No parser, provider or script imports.

Every digest authenticates the exact byte buffer subsequently parsed. Returned
models are owned by the caller; structural/location validity is not factual review.
"""
from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
from collections.abc import Callable

from backend.app.contracts import DemoManifest, PageSnapshot, SummaryCandidate
from backend.app.summary_validation import accept_summary

ASSETS = Path(__file__).resolve().parents[2] / "demo/assets"
VARIANTS = tuple((lang, detail) for lang in ("nb", "en") for detail in ("brief", "detailed"))
APPROVED_PDF_SHA256 = "5022ba76174adabef1b7dfceaa796f27ff78179231db12ec0e2e29faa0171084"
APPROVED_PAGES_SHA256 = "4183f358829cf667d9a3598cec01c96fcffac43409b5b4bdd1b320e90586f9aa"


class AssetRejected(ValueError):
    """Content-free asset failure; no underlying paths or validator dumps escape."""


def _unique_object(pairs):
    value = {}
    for key, item in pairs:
        if key in value:
            raise AssetRejected("Asset rejected")
        value[key] = item
    return value


def _read_bytes(path, limit):
    if any(p.is_symlink() for p in (path, *path.parents)) or not path.is_file() or path.stat().st_size > limit:
        raise AssetRejected("Asset rejected")
    with path.open("rb") as stream:
        raw = stream.read(limit + 1)
    if len(raw) > limit:
        raise AssetRejected("Asset rejected")
    return raw


def _read_json(path, limit):
    raw = _read_bytes(path, limit)
    return json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_object), hashlib.sha256(raw).hexdigest()


@dataclass(frozen=True)
class DemoDocument:
    manifest: DemoManifest
    snapshot: PageSnapshot


def load_document(assets: Path = ASSETS, *, read_json: Callable = _read_json) -> DemoDocument:
    try:
        manifest_data, _ = read_json(assets / "manifest.json", 30000)
        snapshot_data, snapshot_digest = read_json(assets / "pages.json", 5_000_000)
        manifest = DemoManifest.model_validate(manifest_data)
        snapshot = PageSnapshot.model_validate(snapshot_data)
        if (manifest.pdf_sha256 != APPROVED_PDF_SHA256
                or hashlib.sha256(_read_bytes(assets / "source.pdf", 5_000_000)).hexdigest() != APPROVED_PDF_SHA256
                or manifest.document_id != "strategisk-ledelse-v2"
                or snapshot.document_id != manifest.document_id
                or snapshot.pdf_sha256 != manifest.pdf_sha256
                or manifest.pages_sha256 != APPROVED_PAGES_SHA256
                or snapshot_digest != manifest.pages_sha256
                or manifest.page_count != 26 or len(snapshot.pages) != 26
                or snapshot.original_language != "nb"
                or any(p.source_eligible != (2 <= p.physical_page <= 22) for p in snapshot.pages)):
            raise AssetRejected("Asset rejected")
        expected = {f"{lang}-{detail}.json" for lang, detail in VARIANTS}
        actual = {p.name for p in (assets / "summaries").iterdir() if p.is_file() or p.is_symlink()}
        if actual - expected:
            raise AssetRejected("Asset rejected")
        return DemoDocument(manifest.model_copy(deep=True), snapshot.model_copy(deep=True))
    except (OSError, ValueError, RecursionError):
        raise AssetRejected("Asset rejected") from None


def load_candidate(language: str, detail: str, assets: Path = ASSETS, *,
                   document: DemoDocument | None = None, read_json: Callable = _read_json) -> SummaryCandidate:
    try:
        if (language, detail) not in VARIANTS:
            raise AssetRejected("Asset rejected")
        document = document or load_document(assets, read_json=read_json)
        candidate, digest = read_json(assets / "summaries" / f"{language}-{detail}.json", 250000)
        record = next(v for v in document.manifest.variants if (v.language, v.detail) == (language, detail))
        if record.sha256 != digest:
            raise AssetRejected("Asset rejected")
        return SummaryCandidate.model_validate(candidate)
    except (OSError, ValueError, RecursionError, StopIteration):
        raise AssetRejected("Asset rejected") from None


def verify_dataset(assets: Path, *, read_json: Callable = _read_json) -> dict[str, str]:
    """Exactly four statuses, preserving the verifier's existing CLI semantics."""
    statuses = {f"{lang}-{detail}": "rejected" for lang, detail in VARIANTS}
    try:
        document = load_document(assets, read_json=read_json)
        for language, detail in VARIANTS:
            key = f"{language}-{detail}"
            if not (assets / "summaries" / f"{key}.json").exists():
                statuses[key] = "missing"
                continue
            try:
                candidate = load_candidate(language, detail, assets, document=document, read_json=read_json)
                accept_summary(candidate, document.snapshot, file_name=document.manifest.file_name,
                               language=language, detail=detail)
                statuses[key] = "valid"
            except (ValueError, RecursionError):
                pass
    except AssetRejected:
        pass
    return statuses
