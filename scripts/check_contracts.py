"""Fail on drift between the sole wire contract and its TypeScript projection."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from backend.app.contracts import HealthResponse


def expected_types() -> str:
    schema = HealthResponse.model_json_schema()
    assert schema["additionalProperties"] is False
    assert schema["required"] == ["status"]
    assert set(schema["properties"]) == {"status"}
    assert schema["properties"]["status"]["const"] == "ok"
    return "// Backend-owned contract: backend/app/contracts.py; checked by scripts/check_contracts.py.\nexport interface HealthResponse {\n  status: 'ok'\n}\n"


if __name__ == "__main__":
    if (ROOT / "frontend/src/api/types.ts").read_text() != expected_types():
        raise SystemExit("Health contract drift: update the backend contract and TypeScript projection together.")
    print("Health contract agrees.")
