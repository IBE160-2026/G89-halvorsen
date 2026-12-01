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
