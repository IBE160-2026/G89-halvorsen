"""Pure, bounded wire projection; fixtures contain no external/private material."""
import json

import pytest
from pydantic import ValidationError
from backend.app.contracts import PreparationRegistration, PreparationStatus
from scripts.export_contracts import schema_text


@pytest.mark.parametrize("change", [{"acknowledged": False}, {"acknowledged": 1}, {"language": "no"},
    {"sourceSha256": "x" * 64}, {"filename": "private.pdf"}, {"detail": "full"}])
def test_registration_is_fixed_and_strict(change):
    with pytest.raises(ValidationError):
        PreparationRegistration.model_validate({"sourceSha256": "0" * 64, "language": "nb", "detail": "brief", "acknowledged": True, **change})


def test_schema_exports_only_safe_preparation_metadata():
    schema = json.loads(schema_text())
    assert {"PreparationRegistration", "PreparationRegistrationOutcome", "PreparationControlOutcome"} <= schema["properties"].keys()
    properties = schema["$defs"]["PreparationStatus"]["properties"]
    assert set(properties) == {"status", "attemptId", "phase", "receivedBytes", "pageCount", "code", "lease", "notices", "recovery"}
    assert "text" not in properties
    with pytest.raises(ValidationError):
        PreparationStatus(attemptId="a" * 43, phase="complete", receivedBytes=10485761, lease={"remainingMs": 100})


@pytest.mark.parametrize("phase,code,count", [("failed", None, None), ("complete", None, None),
    ("checking", "worker", None), ("extracting", None, 1), ("cancelled", "worker", None),
    ("failed", "cancelled", None)])
def test_terminal_status_requires_coherent_metadata(phase, code, count):
    with pytest.raises(ValidationError):
        PreparationStatus(attemptId="a" * 43, phase=phase, code=code, pageCount=count, lease={"remainingMs": 100})
