"""Synthetic bootstrap tests: no real documents, credentials or provider requests."""
from pathlib import Path
import socket

from fastapi.testclient import TestClient
import pytest

from backend.app.contracts import HealthResponse
from backend.app.main import create_app
from scripts.check_contracts import expected_types


@pytest.fixture
def build(tmp_path):
    (tmp_path / "assets").mkdir()
    (tmp_path / "index.html").write_text("<!doctype html><title>Synthetic Home fixture</title>")
    (tmp_path / "assets" / "app-123.js").write_text("console.log('synthetic asset')")
    (tmp_path / ".env").write_text("private-synthetic")
    (tmp_path / "private.pdf").write_text("private-synthetic")
    return tmp_path


@pytest.mark.parametrize("with_key", [False, True])
def test_key_free_contract_and_no_network(build, monkeypatch, with_key):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    if with_key:
        monkeypatch.setenv("OPENAI_API_KEY", "synthetic-unrelated-key-never-use")
    monkeypatch.setattr(socket.socket, "connect", lambda *_: pytest.fail("Unexpected outbound connection"))
    before = sorted(build.rglob("*"))
    with TestClient(create_app(build)) as client:
        response = client.get("/api/health")
        assert response.status_code == 200
        assert response.content == b'{"status":"ok"}'
        assert HealthResponse.model_validate(response.json()).status == "ok"
        assert client.get("/").status_code == 200
        assert client.get("/home").status_code == 200
        assert client.get("/assets/app-123.js").status_code == 200
        assert "synthetic-unrelated-key-never-use" not in response.text
    assert sorted(build.rglob("*")) == before


@pytest.mark.parametrize("path", [
    "/home/", "/api/health/", "/assets/app-123.js/",
    "/api", "/api/missing", "/api/health/no", "/summary", "/flashcards", "/quiz",
    "/assets/missing.js", "/assets/missing.css", "/assets/index.html", "/assets/.env",
    "/assets/../.env", "/assets/%2e%2e/.env", "/assets/%2e%2e%2f.env",
    "/assets/app-123.js/no", "/.env", "/.git/config", "/README.md", "/backend/app/main.py",
    "/private.pdf", "/study-data/extracted.txt", "/.local/ai-study-buddy-costs/costs.json",
    "/openapi.json", "/docs", "/src/App.tsx", "/vite.svg",
])
def test_narrow_routes_never_fall_back_to_home(build, path):
    with TestClient(create_app(build)) as client:
        response = client.get(path)
        assert response.status_code == 404
        assert response.json() == {"detail": "Not found"}
        assert "private-synthetic" not in response.text


def test_symlink_assets_and_home_are_not_served(build, tmp_path):
    outside = tmp_path / "secret.txt"
    outside.write_text("synthetic-private")
    try:
        (build / "assets" / "leak.js").symlink_to(outside)
    except OSError:
        pytest.skip("OS does not permit symlinks; native symlink evidence unavailable")
    with TestClient(create_app(build)) as client:
        assert client.get("/assets/leak.js").status_code == 404
    (build / "index.html").unlink()
    (build / "index.html").symlink_to(outside)
    with TestClient(create_app(build)) as client:
        assert client.get("/").status_code == 503


def test_missing_build_does_not_block_api(tmp_path):
    with TestClient(create_app(tmp_path)) as client:
        assert client.get("/api/health").json() == {"status": "ok"}
        response = client.get("/")
        assert response.status_code == 503
        assert "npm --prefix frontend run build" in response.json()["detail"]
        assert client.post("/api/health").status_code == 405
        assert client.post("/api/health").headers["content-type"] == "application/json"


def test_origin_boundary_and_security_headers(build):
    with TestClient(create_app(build)) as client:
        assert client.get("/api/health", headers={"Origin": "https://unrelated.invalid"}).status_code == 403
        assert client.get("/api/health", headers={"Origin": "http://127.0.0.1:5173"}).status_code == 403
        response = client.get("/")
        assert response.headers["x-content-type-options"] == "nosniff"
        assert "connect-src 'self'" in response.headers["content-security-policy"]
        assert "access-control-allow-origin" not in response.headers
    with TestClient(create_app(build, development=True)) as client:
        assert client.get("/api/health", headers={"Origin": "http://127.0.0.1:5173"}).status_code == 200


def test_health_contract_projection_is_current():
    root = Path(__file__).resolve().parents[2]
    assert (root / "frontend/src/api/types.ts").read_text() == expected_types()


@pytest.mark.parametrize("container", [False, True])
def test_cli_native_and_explicit_container_binding_preserve_origins(build, monkeypatch, container):
    import sys
    import backend.app.main as entry
    captured = {}
    real_socket = entry.socket.socket

    class Socket:
        def setsockopt(self, *_):
            pass

        def bind(self, address):
            captured["bind"] = address

        def close(self):
            captured["closed"] = True

    class Server:
        started = True

        def __init__(self, config):
            captured["config"] = config

        def run(self, *, sockets):
            assert len(sockets) == 1

    monkeypatch.setattr(entry, "BUILD", build)
    monkeypatch.setattr(entry.socket, "socket", Socket)
    monkeypatch.setattr(entry.uvicorn, "Server", Server)
    monkeypatch.setattr(sys, "argv", ["study-buddy"] + (["--container-bind"] if container else []))
    assert entry.main() == 0
    assert captured["bind"] == ("0.0.0.0" if container else "127.0.0.1", 8000)
    assert captured["config"].workers == 1 and not captured["config"].access_log
    assert captured["closed"]
    monkeypatch.setattr(entry.socket, "socket", real_socket)
    # Binding never broadens the browser Origin contract.
    with TestClient(captured["config"].app) as client:
        assert client.get("/api/health", headers={"Origin": "http://127.0.0.1:8000"}).status_code == 200
        for origin in ("http://0.0.0.0:8000", "http://localhost:8000", "http://127.0.0.1:5173"):
            assert client.get("/api/health", headers={"Origin": origin}).status_code == 403


def test_container_binding_cannot_enable_dev(monkeypatch):
    import sys
    import backend.app.main as entry
    monkeypatch.setattr(sys, "argv", ["study-buddy", "--container-bind", "--dev"])
    with pytest.raises(SystemExit) as stopped:
        entry.main()
    assert stopped.value.code == 2


@pytest.mark.parametrize("with_key", [False, True])
def test_saved_quiz_runtime_never_uses_outbound_or_cost_state(build, monkeypatch, with_key):
    """Owned no-key/dummy-key runtime evidence; no semantic content approval."""
    import time
    from scripts.smoke_bootstrap import snapshot
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    if with_key:
        monkeypatch.setenv("OPENAI_API_KEY", "owned-synthetic-unused-key")
    monkeypatch.setattr(socket.socket, "connect", lambda *_: pytest.fail("Unexpected outbound connection"))
    before = snapshot()
    with TestClient(create_app(build)) as client:
        created = client.post("/api/study/sessions", json={"documentId": "strategisk-ledelse-v2",
            "language": "en", "detail": "brief", "acknowledged": True}).json()
        headers = {"X-Study-Session": created["sessionHandle"]}
        for function, attempt_name in (("summary", "attempt"), ("quiz", "quizAttempt")):
            assert client.post(f"/api/study/{function}", headers=headers, json={}).json()["status"] == "loading"
            for _ in range(50):
                view = client.get("/api/study/session", headers=headers).json()["session"]
                if view[attempt_name]["status"] != "loading": break
                time.sleep(.001)
            assert view[attempt_name]["status"] == "accepted"
        assert view["quiz"]["actualCount"] == 10
    assert snapshot() == before


def test_exported_wire_surfaces_are_required_once():
    """JSON Schema required is a unique set of declared wire surfaces."""
    import json
    from scripts.export_contracts import schema_text
    schema = json.loads(schema_text())
    assert set(schema["required"]) == set(schema["properties"])
    assert len(schema["required"]) == len(set(schema["required"]))


def test_localhost_ui_canonicalization_does_not_grant_api_origin(build):
    with TestClient(create_app(build, port=8027)) as client:
        for method, path in [('GET', '/'), ('HEAD', '/'), ('GET', '/home'), ('HEAD', '/home')]:
            response = client.request(method, 'http://localhost:8027' + path, follow_redirects=False)
            assert response.status_code == 307
            assert response.headers['location'] == 'http://127.0.0.1:8027' + path
            assert response.headers['cache-control'] == 'no-store'
            assert 'frame-ancestors' in response.headers['content-security-policy']
        assert client.get('http://localhost:8027/', headers={'Origin': 'http://malicious.invalid'}, follow_redirects=False).status_code == 403
        response = client.post('http://localhost:8027/api/study/preparations', headers={'Origin': 'http://localhost:8027'}, json={}, follow_redirects=False)
        assert response.status_code == 403
        assert response.json()['code'] == 'invalid-request'
        assert client.get('http://malicious.invalid:8027/', follow_redirects=False).status_code != 307
