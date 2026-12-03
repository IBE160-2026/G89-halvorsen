"""Fail on schema/type drift; regeneration requires an explicit contributor action."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.export_contracts import schema_text


def expected_types() -> str:
    return subprocess.run(["node", str(ROOT / "frontend/scripts/generate-contracts.mjs"), "--stdout"],
                          cwd=ROOT, check=True, capture_output=True, text=True).stdout


def check_contracts() -> None:
    if (ROOT / "frontend/src/api/schema.json").read_text(encoding="utf-8") != schema_text():
        raise ValueError("Schema drift; run the documented contract generation commands.")
    if (ROOT / "frontend/src/api/types.ts").read_text(encoding="utf-8") != expected_types():
        raise ValueError("TypeScript drift; run the documented contract generation commands.")


if __name__ == "__main__":
    try:
        check_contracts()
    except (ValueError, subprocess.CalledProcessError):
        raise SystemExit("Contract drift or generator failure; regenerate from the backend contracts.") from None
    print("Backend schema and generated TypeScript agree.")
