"""Export deterministic JSON Schema from the sole backend contract owner."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from pydantic.json_schema import models_json_schema
from backend.app.contracts import (
    StartupCapability, GenerationIntent, PreparationRegistration, PreparationRegistrationOutcome, PreparationControlOutcome,
    AcceptedSummary, CreateSessionOutcome, CreateSessionRequest, DemoManifest,
    EmptySessionRequest, EndSessionOutcome, HealthResponse, HeartbeatOutcome,
    PageSnapshot, ReadSessionOutcome, SummaryAttemptOutcome, SummaryCandidate,
    QuizCandidate, QuizManifest, AcceptedQuiz, QuizLoadOutcome, QuizAttemptOutcome,
    FlashcardCandidate, FlashcardManifest, AcceptedFlashcards, FlashcardLoadOutcome, FlashcardAttemptOutcome,
)


def schema_text() -> str:
    models = [StartupCapability, GenerationIntent, PreparationRegistration, PreparationRegistrationOutcome, PreparationControlOutcome, FlashcardAttemptOutcome, FlashcardCandidate, FlashcardManifest, AcceptedFlashcards, FlashcardLoadOutcome, QuizAttemptOutcome, QuizCandidate, QuizManifest, AcceptedQuiz, QuizLoadOutcome, HealthResponse, SummaryCandidate, PageSnapshot, DemoManifest, AcceptedSummary,
              CreateSessionRequest, EmptySessionRequest, CreateSessionOutcome,
              ReadSessionOutcome, HeartbeatOutcome, EndSessionOutcome, SummaryAttemptOutcome]
    inputs = {GenerationIntent, PreparationRegistration, FlashcardCandidate, FlashcardManifest, QuizCandidate, QuizManifest, SummaryCandidate, PageSnapshot, DemoManifest, CreateSessionRequest, EmptySessionRequest}
    modes = {m: "validation" if m in inputs else "serialization" for m in models}
    refs, schema = models_json_schema([(m, modes[m]) for m in models], ref_template="#/$defs/{model}")
    schema.update({"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "Contracts", "type": "object",
                   "additionalProperties": False,
                   "properties": {m.__name__: refs[(m, modes[m])] for m in models},
                   "required": [m.__name__ for m in models]})
    return json.dumps(schema, indent=2, ensure_ascii=False, sort_keys=True) + "\n"


if __name__ == "__main__":
    (ROOT / "frontend/src/api/schema.json").write_text(schema_text(), encoding="utf-8")
