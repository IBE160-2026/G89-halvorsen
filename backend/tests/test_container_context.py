"""Owned synthetic context tests. Nothing private is read or sent to Docker."""
import hashlib
import json
from pathlib import Path

import pytest

from scripts.docker_demo import (ROOT, SENTINELS, UnsafeContext, read_manifest,
                                sentinel_preflight, staged_context, verify_context)


def test_owned_manifest_complete_and_current():
    files = read_manifest()
    expected = {"Dockerfile", ".dockerignore", "pyproject.toml", "uv.lock",
                "frontend/package.json", "frontend/package-lock.json", "frontend/.npmrc",
                "frontend/index.html", "frontend/tsconfig.json", "frontend/tsconfig.app.json",
                "frontend/tsconfig.node.json", "frontend/vite.config.ts"}
    for folder in ("backend/app", "frontend/src", "demo/assets"):
        expected.update(p.relative_to(ROOT).as_posix() for p in (ROOT / folder).rglob("*")
                        if p.is_file() and "__pycache__" not in p.parts)
    # Explicit native-only composition is absent from the saved-only image.
    expected.remove("backend/app/live.py")
    assert "backend/app/live.py" not in files
    assert set(files) == expected
    assert {"backend/app/quiz_assets.py", "backend/app/quiz_validation.py", "frontend/src/components/Quiz.tsx",
            "demo/assets/quiz-manifest.json", "demo/assets/quizzes/nb.json", "demo/assets/quizzes/en.json"} <= set(files)
    assert {"backend/app/flashcard_assets.py", "backend/app/flashcard_validation.py",
            "demo/assets/flashcard-manifest.json", "demo/assets/flashcards/nb.json", "demo/assets/flashcards/en.json"} <= set(files)
    assert len([n for n in files if n.startswith("demo/assets/")]) == 13
    with staged_context() as stage:
        verify_context(stage, files)
        assert not any((stage / name).exists() for name in SENTINELS)
        assert stage != ROOT and not stage.is_relative_to(ROOT)
    assert not stage.exists()
    sentinel_preflight()


@pytest.fixture
def owned(tmp_path):
    root = tmp_path / "owned"
    root.mkdir()
    (root / "input.txt").write_bytes(b"owned synthetic fixture")
    return root, {"input.txt": hashlib.sha256(b"owned synthetic fixture").hexdigest()}


@pytest.mark.parametrize("case", ["missing", "changed", "file-link", "directory-link"])
def test_missing_changed_and_symlink_inputs_rejected(owned, tmp_path, case):
    root, files = owned
    (root / "input.txt").unlink()
    if case == "changed":
        (root / "input.txt").write_bytes(b"changed")
    elif case == "file-link":
        target = tmp_path / "outside.txt"
        target.write_bytes(b"owned synthetic fixture")
        (root / "input.txt").symlink_to(target)
    elif case == "directory-link":
        inside = root / "inside"
        inside.mkdir()
        (inside / "input.txt").write_bytes(b"owned synthetic fixture")
        (root / "link").symlink_to(inside, target_is_directory=True)
        files = {"link/input.txt": files["input.txt"]}
    with pytest.raises(UnsafeContext):
        with staged_context(root, files):
            pytest.fail("Unsafe context admitted")


@pytest.mark.parametrize("name", ["../escape", "/absolute", "a/../../escape", "a\\escape", "a//b", "./a"])
def test_manifest_rejects_noncanonical_or_escaping_paths(tmp_path, name):
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps({"files": {name: "0" * 64}}))
    with pytest.raises(UnsafeContext):
        read_manifest(manifest)


def test_staged_extras_and_mutation_rejected(owned):
    root, files = owned
    with staged_context(root, files) as stage:
        (stage / ".env").write_text("synthetic private")
        with pytest.raises(UnsafeContext):
            verify_context(stage, files)
        (stage / ".env").unlink()
        (stage / "input.txt").write_text("changed")
        with pytest.raises(UnsafeContext):
            verify_context(stage, files)


def test_manifest_default_deny_and_no_root_copy():
    files = read_manifest()
    lines = (ROOT / ".dockerignore").read_text().splitlines()
    assert next(line for line in lines if not line.startswith("#")) == "**"
    for name in files:
        assert "!/" + name in lines
    dockerfile = (ROOT / "Dockerfile").read_text()
    assert "COPY ." not in dockerfile
    compose = (ROOT / "compose.yaml").read_text()
    assert "build:" not in compose and "volumes:" not in compose
    assert '"127.0.0.1:8000:8000"' in compose


def test_container_outbound_guard_isolated_before_app_import():
    import subprocess
    import sys
    code = r'''
import socket, sys
from backend.app.container_entry import install_network_boundary
assert 'backend.app.main' not in sys.modules
install_network_boundary()
operations = [
    lambda: socket.socket().connect(('127.0.0.1', 9)),
    lambda: socket.socket().connect_ex(('127.0.0.1', 9)),
    lambda: socket.getaddrinfo('owned-private.invalid', 443),
    lambda: socket.gethostbyname('owned-private.invalid'),
    lambda: socket.gethostbyaddr('127.0.0.1'),
    lambda: socket.getnameinfo(('127.0.0.1', 9), 0),
    lambda: socket.socket(type=socket.SOCK_DGRAM).sendto(b'owned-private', ('127.0.0.1', 9)),
]
if hasattr(socket.socket, 'sendmsg'):
    operations.append(lambda: socket.socket(type=socket.SOCK_DGRAM).sendmsg([b'owned-private'], [], 0, ('127.0.0.1',9)))
for operation in operations:
    try: operation()
    except OSError as error:
        assert str(error) == 'Outbound networking is unavailable in the saved demo.'
    else: raise AssertionError('Outbound operation admitted')
# Inbound bind/listen and asyncio's local socketpair remain supported.
with socket.socket() as listener:
    listener.bind(('127.0.0.1',0))
    listener.listen()
first, second = socket.socketpair()
first.close(); second.close()
print('PASS: ordinary socket/DNS outbound operations denied before app import; local listening supported')
'''
    result = subprocess.run([sys.executable, "-c", code], cwd=ROOT, capture_output=True, text=True, timeout=10)
    assert result.returncode == 0, result.stderr
    assert "PASS:" in result.stdout
    assert "owned-private" not in result.stdout + result.stderr


def test_image_digests_match_prior_platform_baseline():
    baseline = json.loads((ROOT / "deployment/container-baseline.json").read_text())
    dockerfile = (ROOT / "Dockerfile").read_text()
    assert baseline["platform"] == "linux/arm64"
    for image in baseline["images"].values():
        assert image["digest"] in dockerfile
        assert any(item["digest"] == image["linuxArm64Manifest"]
                   and item["platform"]["os"] == "linux"
                   and item["platform"]["architecture"] == "arm64"
                   for item in image["manifest"]["manifests"])
    assert 'backend.app.container_entry' in dockerfile


def test_startup_waits_for_health_then_checks_each_runtime_body_once(tmp_path, monkeypatch):
    from collections import Counter
    import scripts.docker_demo as delivery
    files = {"index.html": b'<title>AI Study Buddy</title><script src="/assets/app-123.js"></script><link href="/assets/app-123.css">',
             "assets/app-123.js": b"owned built fixture", "assets/app-123.css": b"body {}",
             "assets/brand-123.svg": b"<svg></svg>"}
    inventory = {name: {"size": len(raw), "sha256": hashlib.sha256(raw).hexdigest()} for name, raw in files.items()}
    calls = Counter()

    def response(path, _types, *, limit):
        calls[path] += 1
        if path == "/api/health":
            if calls[path] == 1:
                raise ConnectionRefusedError
            return b'{"status":"ok"}'
        return files["index.html" if path == "/" else path[1:]]

    monkeypatch.setattr(delivery, "ROOT", tmp_path)  # no frontend/dist in this checkout
    monkeypatch.setattr(delivery, "runtime_assets", lambda: inventory)
    monkeypatch.setattr(delivery, "local_response", response)
    monkeypatch.setattr(delivery.time, "sleep", lambda _: None)
    delivery.verify_started_service()
    assert calls == {"/api/health": 2, "/": 1, "/assets/app-123.js": 1,
                     "/assets/app-123.css": 1, "/assets/brand-123.svg": 1}


def test_startup_rejects_declared_truncated_body_without_retry(monkeypatch):
    from email.message import Message
    import scripts.docker_demo as delivery
    calls = []

    class Response:
        status = 200
        headers = Message()
        headers["Content-Length"] = "100"
        headers["Content-Type"] = "text/javascript"

        def __enter__(self):
            return self

        def __exit__(self, *_):
            pass

        def read(self, _limit):
            return b"truncated"

    def open_response(url, *, timeout):
        calls.append(url)
        return Response()

    monkeypatch.setattr(delivery.LOCAL_HTTP, "open", open_response)
    with pytest.raises(UnsafeContext, match="Incomplete"):
        delivery.local_response("/assets/app-123.js", ("text/javascript",), limit=1000)
    assert calls == ["http://127.0.0.1:8000/assets/app-123.js"]


def test_startup_health_deadline_is_bounded(monkeypatch):
    import scripts.docker_demo as delivery
    times = iter((0, 11))
    monkeypatch.setattr(delivery.time, "monotonic", lambda: next(times))
    monkeypatch.setattr(delivery, "local_response", lambda *_args, **_kwargs: (_ for _ in ()).throw(ConnectionRefusedError()))
    with pytest.raises(UnsafeContext, match="did not become ready"):
        delivery.verify_started_service()


@pytest.mark.parametrize("failure", ["truncated", "missing", "bounded"])
def test_up_failure_reports_generic_nonzero_without_success_url(monkeypatch, capsys, failure):
    import sys
    from http.client import IncompleteRead
    from urllib.error import HTTPError
    import scripts.docker_demo as delivery
    started = []
    monkeypatch.setattr(sys, "argv", ["docker_demo.py", "up"])
    monkeypatch.setattr(delivery, "compose", lambda *args: started.append(args))
    error = {"truncated": IncompleteRead(b"owned-private", 99),
             "missing": HTTPError("http://127.0.0.1:8000/assets/missing.js", 404, "owned-private", None, None),
             "bounded": UnsafeContext("owned-private")} [failure]
    monkeypatch.setattr(delivery, "verify_started_service", lambda: (_ for _ in ()).throw(error))
    with pytest.raises(SystemExit) as stopped:
        delivery.main()
    assert stopped.value.code == 1
    output = capsys.readouterr()
    assert started == [("up", "-d", "--no-build", "--pull", "never")]
    assert "Complete host delivery was not established" in output.err
    assert "http://127.0.0.1:8000" not in output.out
    assert "owned-private" not in output.err + output.out


@pytest.mark.parametrize("status,length,media", [(404, "10", "text/javascript"),
    (200, None, "text/javascript"), (200, "2001", "text/javascript"), (200, "1", "text/html")])
def test_startup_rejects_error_unbounded_or_wrong_content_before_body(monkeypatch, status, length, media):
    from email.message import Message
    import scripts.docker_demo as delivery

    class Response:
        headers = Message()
        if length is not None:
            headers["Content-Length"] = length
        headers["Content-Type"] = media

        def __enter__(self):
            return self

        def __exit__(self, *_):
            pass

        def read(self, _limit):
            pytest.fail("Rejected response body must not be consumed")

    response = Response()
    response.status = status
    monkeypatch.setattr(delivery.LOCAL_HTTP, "open", lambda *_args, **_kwargs: response)
    with pytest.raises(UnsafeContext, match="Unexpected"):
        delivery.local_response("/assets/app-123.js", ("text/javascript",), limit=1000)


@pytest.fixture
def synthetic_docker(tmp_path, monkeypatch):
    import scripts.docker_demo as delivery
    home = tmp_path / "owned-home"
    metadata = home / ".docker/contexts/meta" / hashlib.sha256(delivery.CONTEXT.encode()).hexdigest() / "meta.json"
    metadata.parent.mkdir(parents=True)
    context = {"Name": delivery.CONTEXT, "Metadata": {"owned-private": "not copied"}, "Endpoints": {
        "docker": {"Host": "unix://" + str(home / ".docker/run/docker.sock"), "SkipTLSVerify": False}}}
    metadata.write_text(json.dumps(context))
    plugins = home / ".docker/cli-plugins"
    plugins.mkdir(parents=True)
    for name in ("docker-buildx", "docker-compose"):
        (plugins / name).write_text("owned synthetic executable")
    monkeypatch.setattr(Path, "home", classmethod(lambda cls: home))
    monkeypatch.setattr(delivery.shutil, "which", lambda _: "/owned/bin/docker")
    for name in delivery.OVERRIDES:
        monkeypatch.delenv(name, raising=False)
    return home, metadata, context


def test_docker_client_excludes_host_auth_proxy_and_secret_state(synthetic_docker, monkeypatch):
    import subprocess
    import scripts.docker_demo as delivery
    home, metadata, context = synthetic_docker
    host_config = home / ".docker/config.json"
    hostile = {"auths": {"registry.invalid": {"auth": "owned-private"}},
               "credsStore": "owned-helper", "credHelpers": {"registry.invalid": "owned-helper"},
               "proxies": {"default": {"httpProxy": "http://owned-private@proxy.invalid"}}}
    host_config.write_text(json.dumps(hostile))
    original_read = Path.read_text

    def no_host_auth(path, *args, **kwargs):
        assert path != host_config, "Host auth/proxy config must not even be read"
        return original_read(path, *args, **kwargs)

    monkeypatch.setattr(Path, "read_text", no_host_auth)
    for name in ("HTTP_PROXY", "http_proxy", "HTTPS_PROXY", "ALL_PROXY", "NO_PROXY",
                 "OPENAI_API_KEY", "DOCKER_AUTH_CONFIG", "COMPOSE_PROJECT_NAME", "SSH_AUTH_SOCK"):
        monkeypatch.setenv(name, "owned-private")
    monkeypatch.setenv("DOCKER_CONFIG", str(host_config.parent))
    owned_clients = []

    def run(command, **kwargs):
        config = Path(command[command.index("--config") + 1])
        owned_clients.append(config.parent)
        assert json.loads((config / "config.json").read_text()) == {}
        clean_context = json.loads((config / metadata.relative_to(home / ".docker")).read_text())
        assert clean_context == {"Name": delivery.CONTEXT, "Metadata": {}, "Endpoints": context["Endpoints"]}
        assert {p.name for p in (config / "cli-plugins").iterdir()} == {"docker-buildx", "docker-compose"}
        assert not (config / "buildx").exists() and not (config / "contexts/tls").exists()
        assert set(kwargs["env"]) == {"HOME", "DOCKER_CONFIG", "BUILDX_CONFIG", "XDG_CONFIG_HOME", "PATH", "TMPDIR", "LANG"}
        assert "owned-private" not in json.dumps(kwargs["env"])
        assert kwargs["env"]["DOCKER_CONFIG"] == str(config)
        assert kwargs["env"]["HOME"] == str(home)
        assert kwargs["env"]["BUILDX_CONFIG"] == str(config / "buildx")
        assert kwargs["env"]["XDG_CONFIG_HOME"] == str(config.parent / "xdg")
        return subprocess.CompletedProcess(command, 0, "{}", "")

    monkeypatch.setattr(delivery.subprocess, "run", run)
    delivery.docker("info", capture=True)
    assert all(not owned.exists() for owned in owned_clients)
    assert json.loads(original_read(host_config)) == hostile


@pytest.mark.parametrize("operation", ["up", "down", "ps"])
def test_compose_pins_owned_project_despite_inherited_override(synthetic_docker, monkeypatch, operation):
    import subprocess
    import scripts.docker_demo as delivery
    monkeypatch.setenv("COMPOSE_PROJECT_NAME", "unrelated-owned-fixture")
    commands = []

    def run(command, **kwargs):
        commands.append(command)
        assert command[command.index("--project-name") + 1] == delivery.PROJECT
        assert "COMPOSE_PROJECT_NAME" not in kwargs["env"]
        return subprocess.CompletedProcess(command, 0, "", "")

    monkeypatch.setattr(delivery.subprocess, "run", run)
    delivery.compose(operation)
    assert len(commands) == 1


def test_runtime_inventory_uses_pinned_compose_query(monkeypatch):
    import subprocess
    import scripts.docker_demo as delivery
    calls = []
    monkeypatch.setattr(delivery, "compose", lambda *args, **kw: calls.append(args) or subprocess.CompletedProcess([], 0, "a" * 64, ""))
    monkeypatch.setattr(delivery, "docker", lambda *args, **kw: subprocess.CompletedProcess([], 0, "{}", ""))
    assert delivery.runtime_assets() == {}
    assert calls == [("ps", "-q", "demo")]


def test_owned_down_does_not_require_builder(synthetic_docker, monkeypatch):
    import subprocess
    import sys
    import scripts.docker_demo as delivery
    commands = []
    monkeypatch.setattr(sys, "argv", ["docker_demo.py", "down"])
    monkeypatch.setattr(delivery, "local_engine", lambda: pytest.fail("Cleanup must not inspect Buildx"))

    def run(command, **kwargs):
        commands.append(command)
        assert "buildx" not in command
        return subprocess.CompletedProcess(command, 0, "", "")

    monkeypatch.setattr(delivery.subprocess, "run", run)
    delivery.main()
    assert len(commands) == 1 and "down" in commands[0]


@pytest.mark.parametrize("scenario", ["tcp-endpoint", "ssh-endpoint", "wrong-unix", "wrong-context",
    "builder-driver", "builder-endpoint", "builder-platform", "builder-missing", "engine-os", "engine-cpu",
    "DOCKER_HOST", "DOCKER_CONTEXT", "DOCKER_TLS_VERIFY", "DOCKER_CERT_PATH", "BUILDX_BUILDER",
    "BUILDKIT_HOST", "DOCKER_BUILDKIT", "BUILDX_CONFIG"])
def test_build_cli_rejects_unsafe_prerequisites_before_context_transfer(synthetic_docker, monkeypatch, capsys, scenario):
    import subprocess
    import sys
    import scripts.docker_demo as delivery
    home, metadata, context = synthetic_docker
    endpoint = {"tcp-endpoint": "tcp://owned-private.invalid:2375", "ssh-endpoint": "ssh://owned-private.invalid",
                "wrong-unix": "unix:///tmp/owned-private.sock"}
    if scenario in endpoint:
        context["Endpoints"]["docker"]["Host"] = endpoint[scenario]
    if scenario == "wrong-context":
        context["Name"] = "owned-private"
    metadata.write_text(json.dumps(context))
    if scenario in delivery.OVERRIDES:
        monkeypatch.setenv(scenario, "owned-private")
    monkeypatch.setattr(sys, "argv", ["docker_demo.py", "build"])
    monkeypatch.setattr(delivery, "sentinel_preflight", lambda *_: None)
    monkeypatch.setattr(delivery, "staged_context", lambda **_: pytest.fail("No staged context/build transfer before prerequisite acceptance"))
    commands = []

    def run(command, **kwargs):
        commands.append(command)
        assert "build" not in command, "Unsafe prerequisites reached actual context transfer"
        if "buildx" in command:
            if scenario == "builder-missing":
                raise subprocess.CalledProcessError(1, command)
            driver = "remote" if scenario == "builder-driver" else "docker"
            target = "owned-private" if scenario == "builder-endpoint" else delivery.CONTEXT
            platform = "linux/amd64" if scenario == "builder-platform" else "linux/arm64"
            output = f"Driver: {driver}\nEndpoint: {target}\nPlatforms: {platform}\n"
        else:
            output = json.dumps({"OSType": "windows" if scenario == "engine-os" else "linux",
                                 "Architecture": "amd64" if scenario == "engine-cpu" else "aarch64"})
        return subprocess.CompletedProcess(command, 0, output, "")

    monkeypatch.setattr(delivery.subprocess, "run", run)
    with pytest.raises(SystemExit) as stopped:
        delivery.main()
    assert stopped.value.code == 1
    output = capsys.readouterr()
    assert "Docker demo could not complete" in output.err
    assert "owned-private" not in output.err + output.out
    if scenario in endpoint or scenario == "wrong-context" or scenario in delivery.OVERRIDES:
        assert not commands


def test_owned_down_still_rejects_remote_endpoint(synthetic_docker, monkeypatch, capsys):
    import sys
    import scripts.docker_demo as delivery
    _, metadata, context = synthetic_docker
    context["Endpoints"]["docker"]["Host"] = "ssh://owned-private.invalid"
    metadata.write_text(json.dumps(context))
    monkeypatch.setattr(sys, "argv", ["docker_demo.py", "down"])
    monkeypatch.setattr(delivery.subprocess, "run", lambda *_args, **_kw: pytest.fail("Remote cleanup must not execute"))
    with pytest.raises(SystemExit) as stopped:
        delivery.main()
    assert stopped.value.code == 1
    assert "owned-private" not in capsys.readouterr().err


def test_staged_flashcards_import_loading_and_private_exclusions():
    """Changed COPY inputs work from the isolated exact context without repo fallback."""
    import os
    import subprocess
    import sys
    with staged_context() as stage:
        env = os.environ.copy()
        env["PYTHONPATH"] = str(stage)
        code = '''
import socket, sys
from pathlib import Path

def denied(*args, **kwargs):
    raise AssertionError("network unavailable")
socket.socket.connect = denied
socket.getaddrinfo = denied
from backend.app.flashcard_assets import verify_dataset
assert verify_dataset(Path("demo/assets")) == {"nb": "valid", "en": "valid"}
assert "backend.app.main" not in sys.modules
assert "backend.app.sessions" not in sys.modules
assert not any(name.startswith(("openai", "pypdf")) for name in sys.modules)
assert not Path("demo/review").exists()
assert not Path("backend/tests").exists()
assert not Path(".logs").exists()
print("valid staged Flashcards")
'''
        result = subprocess.run([sys.executable, "-c", code], cwd=stage, env=env,
                                capture_output=True, text=True, timeout=10)
        assert result.returncode == 0, result.stderr
        assert result.stdout == "valid staged Flashcards\n"


def test_accounting_directory_and_all_sidecars_excluded_before_transfer():
    from scripts.docker_demo import SENTINELS
    files = read_manifest()
    assert 'backend/app/budget.py' in files
    assert not any(name.startswith('.local/') for name in files)
    for name in ('budget.json', 'budget.lock', 'budget.next', 'budget.owner/0'):
        assert '.local/ai-study-buddy-costs/' + name in SENTINELS
    lines = (ROOT / '.dockerignore').read_text().splitlines()
    assert '/.local/' in lines and '/.local/**' in lines
    sentinel_preflight(files)


def test_staged_preflight_has_no_network_or_ledger_permission():
    """Exact delivered sources run locally; no image/real verification is implied."""
    import subprocess
    import sys
    code = r'''
import sys
sys.path.insert(0, sys.argv[1])
def denied(event, args):
    if event.startswith('socket.'):
        raise AssertionError('Network forbidden in local request harness')
    if event == 'open' and args and 'ai-study-buddy-costs' in str(args[0]):
        raise AssertionError('Ledger forbidden in local request harness')
sys.addaudithook(denied)
from backend.app.main import create_app
assert 'backend.app.preflight' not in sys.modules
assert 'backend.app.budget' not in sys.modules
from backend.app.preflight import Configuration, build, check
from backend.app.source_policy import SourceScope, EligibleSpan
from backend.app.pdf_ipc import PdfResult, PhysicalPage
text='Owned synthetic source.'
scope=SourceScope(PdfResult('a'*43,'b'*43,(PhysicalPage(1,text),)),
    (EligibleSpan(1,0,len(text)),),(),len(text))
plan=build(scope,'summary','nb','brief',Configuration(),admitted_at=0,deadline=120)
assert check(plan,Configuration(),None,now=1).code=='setup-required'
assert b'Owned synthetic source.' in plan.body
assert b'a'*43 not in plan.body
print('PASS: staged request builder; real defaults blocked; no network or ledger')
'''
    with staged_context() as stage:
        result = subprocess.run([sys.executable, '-I', '-B', '-c', code, str(stage)],
                                cwd=stage, capture_output=True, text=True, timeout=10)
        assert result.returncode == 0, result.stderr
        assert result.stdout == 'PASS: staged request builder; real defaults blocked; no network or ledger\n'
