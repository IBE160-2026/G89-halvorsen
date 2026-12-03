"""Thin local verifier. No parser, session, network, environment or cost-file access."""
import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from backend.app.demo_assets import (  # re-export verifier constants for contributors
    VARIANTS, APPROVED_PDF_SHA256, APPROVED_PAGES_SHA256, _read_json,
    verify_dataset as _verify_dataset,
)


def verify_dataset(assets: Path) -> dict[str, str]:
    return _verify_dataset(assets, read_json=_read_json)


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
