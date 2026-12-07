"""Independent local Flashcards verifier. Does not import the app/bootstrap or parse PDFs."""
import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from backend.app.flashcard_assets import verify_dataset


def main(argv=None):
    parser = argparse.ArgumentParser(description="Verify saved Flashcards structure/source locations; factual review is separate.")
    parser.add_argument("--assets", type=Path, default=ROOT / "demo/assets")
    args = parser.parse_args(argv)
    statuses = verify_dataset(args.assets)
    for language, status in statuses.items():
        print(f"{language}: {status}")
    return 0 if all(status == "valid" for status in statuses.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
