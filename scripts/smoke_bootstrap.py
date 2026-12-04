"""Exercise actual demo/dev processes, safe serving, shutdown and restart locally."""
from contextlib import contextmanager
import json
import os
from pathlib import Path
import re
import signal
import socket
import subprocess
import sys
import time
import tempfile
from urllib.error import HTTPError, URLError
from urllib.request import ProxyHandler, build_opener

ROOT = Path(__file__).resolve().parents[1]
KEY = "synthetic-unrelated-provider-key-bootstrap-only"
COST = ROOT / ".local/ai-study-buddy-costs"
HTTP = build_opener(ProxyHandler({}))


def snapshot():
    return (COST.exists(), {str(p.relative_to(ROOT)): p.read_bytes() for p in COST.rglob("*") if p.is_file()} if COST.exists() else {})


def available_port():
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        return listener.getsockname()[1]


def fetch(port, path):
    try:
        with HTTP.open(f"http://127.0.0.1:{port}{path}", timeout=2) as response:
            return response.status, response.read(), response.headers
    except HTTPError as error:
        return error.code, error.read(), error.headers


def stopped(port):
    with socket.socket() as connection:
        connection.settimeout(.2)
        return connection.connect_ex(("127.0.0.1", port)) != 0


@contextmanager
def running(port, *, key=False, dev=False, build=None, interrupt=False):
    environment = os.environ.copy()
    # Never send the inherited provider value to the child; test absence and a synthetic value.
    for name in list(environment):
        if any(marker in name.upper() for marker in ("API_KEY", "TOKEN", "SECRET")):
            environment.pop(name)
    if key:
        environment["OPENAI_API_KEY"] = KEY
    # Child process guard: an attempted outbound runtime connection fails this smoke check.
    guarded = (
        "import sys,socket; from pathlib import Path; "
        "socket.socket.connect=lambda *a,**k: (_ for _ in ()).throw(RuntimeError('Unexpected outbound runtime connection')); "
        "import backend.app.main as entry; "
        + (f"entry.BUILD=Path({str(build)!r}); " if build is not None else "")
        + "sys.exit(entry.main())"
    )
    command = [sys.executable, "-c", guarded, "--port", str(port)] + (["--dev"] if dev else [])
    process = subprocess.Popen(command, cwd=ROOT, env=environment, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    try:
        deadline = time.monotonic() + 10
        while time.monotonic() < deadline:
            if process.poll() is not None:
                raise AssertionError("Local server exited before becoming ready")
            try:
                if fetch(port, "/api/health")[0] == 200:
                    break
            except (URLError, ConnectionError, TimeoutError):
                time.sleep(.1)
        else:
            raise AssertionError("Local API did not start within ten seconds")
        yield process
    finally:
        if interrupt and sys.platform != "win32":
            process.send_signal(signal.SIGINT)
        else:
            process.terminate()
        try:
            output, _ = process.communicate(timeout=10)
        except subprocess.TimeoutExpired:
            process.kill()
            process.communicate()
            raise AssertionError("Server did not shut down cleanly")
        assert KEY not in output, "Synthetic credential appeared in logs"
        assert "Unexpected outbound" not in output
        if interrupt and sys.platform != "win32":
            assert process.returncode == 0, "Ctrl+C did not exit normally"
            assert "Traceback" not in output, "Ctrl+C exposed a cancellation traceback"
        assert stopped(port), "Local API port is still listening after shutdown"


def verify_serving(port):
    """Shared narrow-serving assertions for native/container adapters."""
    status, payload, _ = fetch(port, "/api/health")
    assert status == 200 and payload == b'{"status":"ok"}'
    status, html, _ = fetch(port, "/home")
    assert status == 200 and b"AI Study Buddy" in html
    assert fetch(port, "/")[0] == 200
    assets = re.findall(rb'(?:src|href)="(/assets/[^\"]+)"', html)
    assert assets
    for asset in assets:
        status, content, headers = fetch(port, asset.decode())
        assert status == 200 and KEY.encode() not in content
        assert headers["content-type"] != "text/html; charset=utf-8"
    for path in ("/api/missing", "/assets/missing.js", "/assets/%2e%2e%2f.env", "/.env", "/README.md", "/summary", "/.local/ai-study-buddy-costs/costs.json"):
        status, content, _ = fetch(port, path)
        assert status == 404 and json.loads(content) == {"detail": "Not found"}


def main():
    if not (ROOT / "frontend/dist/index.html").is_file():
        raise SystemExit("Frontend build missing. Run npm --prefix frontend run build first.")
    before = snapshot()
    port = available_port()
    for key in (False, True):
        with running(port, key=key, interrupt=not key):
            verify_serving(port)
            # The second process must fail with a safe actionable occupied-port diagnostic.
            occupied = subprocess.run([sys.executable, "-m", "backend.app.main", "--port", str(port)], cwd=ROOT, capture_output=True, text=True, timeout=10)
            assert occupied.returncode == 1 and "Stop the process" in occupied.stdout
            assert KEY not in occupied.stdout + occupied.stderr
    with tempfile.TemporaryDirectory(prefix="study-buddy-empty-build-") as temporary:
        missing_build = Path(temporary)
        missing = subprocess.run(
            [sys.executable, "-c", f"from pathlib import Path; import backend.app.main as entry; entry.BUILD=Path({temporary!r}); raise SystemExit(entry.main())"],
            cwd=ROOT, capture_output=True, text=True, timeout=10,
        )
        assert missing.returncode == 1 and "npm --prefix frontend run build" in missing.stdout
        with running(port, dev=True, build=missing_build):
            assert fetch(port, "/api/health")[1] == b'{"status":"ok"}'
            assert fetch(port, "/")[0] == 503
    assert snapshot() == before, "Cost files were created or modified"
    for path in (ROOT / "frontend/dist").rglob("*"):
        if path.is_file():
            assert KEY.encode() not in path.read_bytes()
    print("PASS: no-key/synthetic-key demo, Home/assets/API/private routes, no outbound runtime connection or cost changes, occupied port, clean stop/restart and development startup.")


if __name__ == "__main__":
    main()
