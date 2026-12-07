"""Native loopback session lifecycle; no future UI or 30-minute real-time wait."""
import json
from pathlib import Path
import sys
import time
from urllib.error import HTTPError
from urllib.request import Request

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.smoke_bootstrap import HTTP, available_port, running, snapshot

REQUEST = {"documentId": "strategisk-ledelse-v2", "language": "en", "detail": "brief", "acknowledged": True}


def contact(port, path, *, handle=None, body=None):
    headers = {"X-Study-Session": handle} if handle is not None else {}
    data = None
    if body is not None:
        data = json.dumps(body).encode()
        headers["Content-Type"] = "application/json"
    request = Request(f"http://127.0.0.1:{port}/api/study/{path}", data=data, headers=headers)
    try:
        with HTTP.open(request, timeout=3) as response:
            assert response.headers["Cache-Control"] == "no-store"
            return response.status, json.loads(response.read())
    except HTTPError as error:
        return error.code, json.loads(error.read())


def material(port, handle):
    deadline = time.monotonic() + 5
    while time.monotonic() < deadline:
        _, view = contact(port, "session", handle=handle)
        if view["session"]["attempt"]["status"] != "loading":
            assert view["session"]["attempt"]["status"] == "accepted"
            assert view["session"]["summary"]["sources"]
            return view
        time.sleep(.02)
    raise AssertionError("Saved attempt did not finish within five seconds")


def verify_variants(port):
    """Identical real-service assertions for native and packaged launch adapters."""
    from backend.app.demo_assets import load_candidate, load_document
    from backend.app.summary_validation import accept_summary
    document = load_document()
    from backend.app.quiz_assets import load_quiz
    from backend.app.flashcard_assets import load_flashcards
    for language in ("nb", "en"):
        for detail in ("brief", "detailed"):
            _, admitted = contact(port, "sessions", body={**REQUEST, "language": language, "detail": detail})
            assert admitted["status"] == "created"
            handle = admitted["sessionHandle"]
            assert contact(port, "summary", handle=handle, body={})[1]["status"] == "loading"
            actual = material(port, handle)["session"]["summary"]
            expected = accept_summary(load_candidate(language, detail), document.snapshot,
                                      file_name=document.manifest.file_name,
                                      language=language, detail=detail).model_dump(by_alias=True)
            assert actual == expected, "Accepted saved variant/source bundle differs"
            assert all(any(s["highlighted"] for s in source["segments"]) for source in actual["sources"])
            # Reading/navigation alone never admits Quiz; one explicit request does.
            assert contact(port, "session", handle=handle)[1]["session"]["quiz"] is None
            admitted_quiz = contact(port, "quiz", handle=handle, body={})[1]
            assert admitted_quiz["status"] == "loading"
            assert contact(port, "quiz", handle=handle, body={})[1]["attemptId"] == admitted_quiz["attemptId"]
            deadline = time.monotonic() + 5
            while time.monotonic() < deadline:
                quiz_view = contact(port, "session", handle=handle)[1]["session"]
                if quiz_view["quizAttempt"]["status"] != "loading": break
                time.sleep(.02)
            assert quiz_view["quizAttempt"]["status"] == "accepted"
            assert quiz_view["quiz"] == load_quiz(language, detail).root.quiz.model_dump(by_alias=True)
            assert quiz_view["summary"] == actual
            assert quiz_view["flashcards"] is None
            admitted_cards = contact(port, "flashcards", handle=handle, body={})[1]
            assert admitted_cards["status"] == "loading"
            assert contact(port, "flashcards", handle=handle, body={})[1]["attemptId"] == admitted_cards["attemptId"]
            deadline = time.monotonic() + 5
            while time.monotonic() < deadline:
                card_view = contact(port, "session", handle=handle)[1]["session"]
                if card_view["flashcardAttempt"]["status"] != "loading": break
                time.sleep(.02)
            assert card_view["flashcardAttempt"]["status"] == "accepted"
            assert card_view["flashcards"] == load_flashcards(language, detail).root.flashcards.model_dump(by_alias=True)
            assert card_view["summary"] == actual and card_view["quiz"] == quiz_view["quiz"]
            assert contact(port, "flashcards", handle=handle, body={"answer": "owned-invalid"})[0] == 422
            assert contact(port, "quiz", handle=handle, body={"answer": 0})[0] == 422
            assert contact(port, "end", handle=handle, body={})[1] == {"status": "ended"}
            assert contact(port, "session", handle=handle)[1]["code"] == "unavailable"
    assert contact(port, "heartbeat", body={})[1]["code"] == "unavailable"
    assert contact(port, "sessions", body={**REQUEST, "acknowledged": False})[0] == 422


def main():
    before_cost = snapshot()
    protected = [ROOT / "demo/assets", ROOT / "demo/review"]
    before_assets = {p: p.read_bytes() for folder in protected for p in folder.rglob("*") if p.is_file()}
    port = available_port()
    prior_handle = None
    for key in (False, True):
        with running(port, key=key, interrupt=True):
            verify_variants(port)
            if prior_handle:
                assert contact(port, "session", handle=prior_handle)[1]["code"] == "unavailable"
            _, first = contact(port, "sessions", body=REQUEST)
            _, second = contact(port, "sessions", body={**REQUEST, "language": "nb", "detail": "detailed"})
            first_handle, second_handle = first["sessionHandle"], second["sessionHandle"]
            assert first_handle != second_handle
            assert first["session"]["documentInstanceId"] != second["session"]["documentInstanceId"]
            assert contact(port, "sessions", body=REQUEST)[1]["code"] == "capacity"
            assert contact(port, "session")[1]["code"] == "unavailable"
            for handle, language, detail in ((first_handle, "en", "brief"), (second_handle, "nb", "detailed")):
                assert contact(port, "summary", handle=handle, body={})[1]["status"] == "loading"
                accepted = material(port, handle)["session"]["summary"]
                assert (accepted["language"], accepted["detail"]) == (language, detail)
                assert contact(port, "heartbeat", handle=handle, body={})[1]["status"] == "renewed"
            assert contact(port, "heartbeat", handle=first_handle, body={"timestamp": 999999999}) == (
                422, {"status": "rejected", "code": "invalid-request"})
            assert contact(port, "end", handle=first_handle, body={})[1] == {"status": "ended"}
            assert contact(port, "end", handle=first_handle, body={})[1] == {"status": "ended"}
            assert contact(port, "session", handle=first_handle)[1]["code"] == "unavailable"
            assert contact(port, "session", handle=second_handle)[1]["status"] == "active"
            assert contact(port, "sessions", body=REQUEST)[1]["status"] == "created"
            prior_handle = second_handle  # an active workspace must disappear on restart
    with running(port):
        assert contact(port, "session", handle=prior_handle)[1]["code"] == "unavailable"
    assert snapshot() == before_cost
    assert before_assets == {p: p.read_bytes() for folder in protected for p in folder.rglob("*") if p.is_file()}
    print("PASS: native no-key/dummy-key session isolation, two-workspace admission, fixed saved Summary/Quiz/Flashcards variants, deduplicated Quiz/Flashcards requests, heartbeat, safe repeated ending, clean shutdown/restart; no external traffic or protected-file/cost changes.")


if __name__ == "__main__":
    main()
