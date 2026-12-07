"""Language-specific Flashcard catalogue consistency; no sessions, environment or providers.

Every load rereads and revalidates. Mutable adjacent catalogue hashes check consistency
of the exact parsed candidate buffers; they do not independently certify editorial
review. load_document separately enforces independently pinned PDF/snapshot identity.
Semantic/editorial acceptance is recorded in demo/review, not inferred from digests
or source locations. No previously accepted model bypasses checks.
"""
from pathlib import Path

from backend.app.contracts import FlashcardAccepted, FlashcardInvalid, FlashcardLoadOutcome, FlashcardManifest, FlashcardUnavailable
from backend.app.demo_assets import ASSETS, AssetRejected, _read_json, load_document
from backend.app.flashcard_validation import accept_flashcards

LANGUAGES = ("nb", "en")


class FlashcardAssetUnavailable(ValueError):
    """Safe installation failure with no content or path."""


def load_flashcard_candidate(language: str, detail: str = "brief", assets: Path = ASSETS):
    """Bounded raw buffers shared by catalogue verification and runtime publication."""
    if language not in LANGUAGES or detail not in ("brief", "detailed"):
        raise AssetRejected("Asset rejected")
    required = [assets / name for name in ("flashcard-manifest.json", "manifest.json", "source.pdf", "pages.json")]
    required.append(assets / "flashcards" / f"{language}.json")
    if any(not p.exists() and not p.is_symlink() for p in required):
        raise FlashcardAssetUnavailable("Saved material unavailable")
    document = load_document(assets)
    raw_manifest, _ = _read_json(assets / "flashcard-manifest.json", 30000)
    manifest = FlashcardManifest.model_validate(raw_manifest)
    if (manifest.document_id != document.manifest.document_id
            or manifest.pdf_sha256 != document.manifest.pdf_sha256
            or manifest.pages_sha256 != document.manifest.pages_sha256):
        raise AssetRejected("Asset rejected")
    if {p.name for p in (assets / "flashcards").iterdir()} - {"nb.json", "en.json"}:
        raise AssetRejected("Asset rejected")
    candidate, digest = _read_json(assets / "flashcards" / f"{language}.json", 250000)
    record = next(v for v in manifest.variants if v.language == language)
    if digest != record.sha256:
        raise AssetRejected("Asset rejected")
    return candidate, document


def load_flashcards(language: str, detail: str = "brief", assets: Path = ASSETS) -> FlashcardLoadOutcome:
    """Summary detail never alters the language-selected set. No fallback or retry."""
    try:
        candidate, document = load_flashcard_candidate(language, detail, assets)
        flashcards = accept_flashcards(candidate, document.snapshot, file_name=document.manifest.file_name, language=language)
        return FlashcardLoadOutcome(FlashcardAccepted(flashcards=flashcards))
    except FlashcardAssetUnavailable:
        return FlashcardLoadOutcome(FlashcardUnavailable())
    except (OSError, ValueError, RecursionError, StopIteration):
        return FlashcardLoadOutcome(FlashcardInvalid())


def verify_dataset(assets: Path = ASSETS) -> dict[str, str]:
    """Exactly two safe language statuses, independently usable from the CLI."""
    statuses = {}
    for language in LANGUAGES:
        outcome = load_flashcards(language, assets=assets).root
        statuses[language] = "valid" if isinstance(outcome, FlashcardAccepted) else outcome.status
    return statuses
