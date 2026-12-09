"""Local-only Docker delivery. The workspace is NEVER passed as a build context.

This stdlib wrapper reads an exact, hash-bound owned manifest, rejects symlinks,
verifies a disposable staged copy, then invokes the checked local Docker builder.
No inherited build args, credentials, environment files, caches or mounts are sent.
"""
import argparse
from contextlib import contextmanager
import hashlib
from html.parser import HTMLParser
from http.client import HTTPException
import json
import os
import re
import shutil
from pathlib import Path, PurePosixPath
import subprocess
import tempfile
import time
from urllib.error import URLError
from urllib.request import HTTPRedirectHandler, ProxyHandler, build_opener

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "deployment/context-files.json"
IMAGE = "ai-study-buddy-demo:story-1.6"
CONTEXT = "desktop-linux"
PROJECT = "ai-study-buddy-demo"
PLATFORM = "linux/arm64"
# Docker client configuration remains local; no host environment enters a build.
OVERRIDES = ("DOCKER_HOST", "DOCKER_CONTEXT", "DOCKER_TLS_VERIFY", "DOCKER_CERT_PATH",
             "BUILDX_BUILDER", "BUILDKIT_HOST", "DOCKER_BUILDKIT", "BUILDX_CONFIG")
SENTINELS = (".env", "private/T1.pdf", "test-data/pdfs/T2.pdf", "private/T3.pdf",
             "extracted-data/private.txt", ".local/ai-study-buddy-costs/costs.json",
             ".local/ai-study-buddy-costs/costs.json.lock", ".local/sidecar.tmp",
             ".local/ai-study-buddy-costs/budget.json",
             ".local/ai-study-buddy-costs/budget.lock",
             ".local/ai-study-buddy-costs/budget.next",
             ".local/ai-study-buddy-costs/budget.owner/0",
             ".git/config", ".logs/private.log", "_bmad-output/planning-artifacts/private.md",
             "frontend/node_modules/cache/private.txt", "frontend/dist/private.js",
             "backend/app/__pycache__/private.pyc")


class UnsafeContext(ValueError):
    pass


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read_manifest(path=MANIFEST):
    if any(p.is_symlink() for p in (path, *path.parents)) or not path.is_file():
        raise UnsafeContext("Manifest must be an owned regular file")
    def unique(pairs):
        value = {}
        for name, item in pairs:
            if name in value:
                raise UnsafeContext("Duplicate manifest field")
            value[name] = item
        return value
    value = json.loads(path.read_text(), object_pairs_hook=unique)
    files = value.get("files") if isinstance(value, dict) else None
    if not isinstance(files, dict) or not files:
        raise UnsafeContext("Empty/invalid context manifest")
    for name, expected in files.items():
        if not isinstance(name, str):
            raise UnsafeContext("Unsafe manifest entry")
        part = PurePosixPath(name)
        if (part.is_absolute() or ".." in part.parts or str(part) != name or "\\" in name
                or not isinstance(expected, str) or len(expected) != 64
                or any(c not in "0123456789abcdef" for c in expected)):
            raise UnsafeContext("Unsafe manifest entry")
    return files


def safe_read(root, name):
    root = Path(root).absolute()
    candidate = root / name
    # Do not resolve first: symlink directories, even links back inside, are rejected.
    if any(p.is_symlink() for p in (candidate, *candidate.parents)):
        raise UnsafeContext("Symlink input rejected")
    if not candidate.resolve().is_relative_to(root.resolve()) or not candidate.is_file():
        raise UnsafeContext("Missing or escaping approved input")
    return candidate.read_bytes()


def verify_context(root, files):
    actual = set()
    for path in root.rglob("*"):
        if path.is_symlink():
            raise UnsafeContext("Staged symlink rejected")
        if path.is_file():
            actual.add(path.relative_to(root).as_posix())
    if actual != set(files):
        raise UnsafeContext("Staged file set differs from exact allowlist")
    if any(digest(safe_read(root, name)) != expected for name, expected in files.items()):
        raise UnsafeContext("Staged input digest mismatch")


@contextmanager
def staged_context(root=ROOT, files=None):
    files = read_manifest() if files is None else files
    # Validate every input before making any build call or transferring context.
    data = {name: safe_read(root, name) for name in files}
    if any(digest(data[name]) != expected for name, expected in files.items()):
        raise UnsafeContext("Approved input changed; review and update the owned manifest")
    with tempfile.TemporaryDirectory(dir=Path(tempfile.gettempdir()).resolve(), prefix="study-buddy-context-") as directory:
        stage = Path(directory)
        for name, raw in data.items():
            destination = stage / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(raw)
        verify_context(stage, files)
        yield stage


def sentinel_preflight(files=None):
    """Exercise exclusions using only synthetic data; never copy private inputs."""
    files = read_manifest() if files is None else files
    with tempfile.TemporaryDirectory(dir=Path(tempfile.gettempdir()).resolve(), prefix="study-buddy-sentinel-") as directory:
        fixture = Path(directory)
        for name in files:
            path = fixture / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(safe_read(ROOT, name))
        for name in SENTINELS:
            path = fixture / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b"0\n" if name.startswith(".local/") else b"SYNTHETIC-PRIVATE-EXCLUSION-SENTINEL")
        (fixture / "private-link").symlink_to(fixture / ".env")
        with staged_context(fixture, files) as stage:
            verify_context(stage, files)
            assert not any((stage / name).exists() for name in SENTINELS)
        selected = next(iter(files))
        path = fixture / selected
        path.unlink()
        path.symlink_to(fixture / ".env")
        try:
            with staged_context(fixture, files):
                raise AssertionError("Allowlisted symlink was admitted")
        except UnsafeContext:
            pass


def local_endpoint():
    """Read only the selected context endpoint, never the host Docker config/auth."""
    if any(os.environ.get(name) for name in OVERRIDES):
        raise UnsafeContext("Unset Docker/builder overrides; only the verified local context is allowed")
    context_hash = hashlib.sha256(CONTEXT.encode()).hexdigest()
    metadata = Path.home() / ".docker/contexts/meta" / context_hash / "meta.json"
    try:
        if metadata.stat().st_size > 65536:
            raise UnsafeContext("Unexpected local context metadata")
        context = json.loads(metadata.read_text())
        endpoint = context["Endpoints"]["docker"]["Host"]
        if (context["Name"] != CONTEXT or context["Endpoints"]["docker"].get("SkipTLSVerify", False)
                or endpoint != "unix://" + str(Path.home() / ".docker/run/docker.sock")):
            raise UnsafeContext("Docker endpoint is not the approved local Desktop Unix socket")
    except (KeyError, TypeError):
        raise UnsafeContext("Unexpected local context metadata") from None
    return endpoint


@contextmanager
def controlled_client():
    endpoint = local_endpoint()
    executable = shutil.which("docker")
    if executable is None:
        raise UnsafeContext("Installed Docker CLI unavailable")
    with tempfile.TemporaryDirectory(dir=Path(tempfile.gettempdir()).resolve(), prefix="study-buddy-client-") as directory:
        owned = Path(directory)
        config = owned / ".docker"
        context_hash = hashlib.sha256(CONTEXT.encode()).hexdigest()
        metadata = config / "contexts/meta" / context_hash / "meta.json"
        metadata.parent.mkdir(parents=True)
        metadata.write_text(json.dumps({"Name": CONTEXT, "Metadata": {}, "Endpoints": {
            "docker": {"Host": endpoint, "SkipTLSVerify": False}}}))
        # Empty auth/proxy settings. Discover only the two installed CLI plugins;
        # do not copy config.json, credential helpers, TLS material or builder state.
        (config / "config.json").write_text("{}")
        plugins = config / "cli-plugins"
        plugins.mkdir()
        for name in ("docker-buildx", "docker-compose"):
            for candidate in (Path.home() / ".docker/cli-plugins" / name,
                              Path("/Applications/Docker.app/Contents/Resources/cli-plugins") / name):
                if candidate.is_file():
                    (plugins / name).symlink_to(candidate.resolve())
                    break
        environment = {"HOME": str(Path.home()), "DOCKER_CONFIG": str(config),
                       "BUILDX_CONFIG": str(config / "buildx"), "XDG_CONFIG_HOME": str(owned / "xdg"),
                       "PATH": str(Path(executable).absolute().parent) + os.pathsep + os.defpath,
                       "TMPDIR": str(owned), "LANG": "C"}
        yield [executable, "--config", str(config), "--context", CONTEXT], environment


def docker(*arguments, capture=False, timeout=120, stdout=None):
    with controlled_client() as (command, environment):
        options = {"stdout": stdout} if stdout is not None else {"capture_output": capture}
        return subprocess.run([*command, *arguments], check=True, env=environment,
                              text=True, timeout=timeout, **options)


def local_engine():
    local_endpoint()
    builder = docker("buildx", "inspect", CONTEXT, capture=True).stdout
    if (re.findall(r"^Driver:\s+([^\n]+)", builder, re.M) != ["docker"]
            or re.findall(r"^Endpoint:\s+([^\n]+)", builder, re.M) != [CONTEXT]
            or "linux/arm64" not in builder):
        raise UnsafeContext("Expected the local Docker driver with linux/arm64 support")
    engine = json.loads(docker("info", "--format", "{{json .}}", capture=True).stdout)
    if not isinstance(engine, dict) or engine.get("OSType") != "linux" or engine.get("Architecture") not in ("aarch64", "arm64"):
        raise UnsafeContext("Only the observed local linux/arm64 target is verified")


def build(target="runtime", tag=IMAGE):
    files = read_manifest()
    sentinel_preflight(files)
    local_engine()
    with staged_context(files=files) as stage:
        print(f"PASS: exact {len(files)}-file context, hashes and synthetic private exclusions", flush=True)
        docker("buildx", "build", "--builder", CONTEXT, "--platform", PLATFORM,
               "--load", "--provenance=false", "--sbom=false", "--target", target,
               "--tag", tag, str(stage), timeout=600)


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *_args, **_kwargs):
        raise UnsafeContext("Unexpected local response redirect")


LOCAL_HTTP = build_opener(ProxyHandler({}), NoRedirect())


def local_response(path, expected_type, *, limit):
    if path not in ("/", "/api/health") and not re.fullmatch(r"/assets/[A-Za-z0-9_-]+\.(?:js|css|svg)", path):
        raise UnsafeContext("Unexpected startup resource")
    with LOCAL_HTTP.open("http://127.0.0.1:8000" + path, timeout=2) as response:
        length = response.headers.get("Content-Length", "")
        if (response.status != 200 or not length.isdecimal() or not 0 < int(length) <= limit
                or response.headers.get("Content-Encoding") not in (None, "identity")
                or response.headers.get_content_type() not in expected_type):
            raise UnsafeContext("Unexpected local startup response")
        raw = response.read(limit + 1)
        if len(raw) != int(length):
            raise UnsafeContext("Incomplete local startup response")
        return raw


def runtime_assets():
    # Inspect the image's own built bytes; clean Docker checkouts need no native dist.
    name = compose("ps", "-q", "demo", capture=True).stdout.strip()
    if not re.fullmatch(r"[a-f0-9]{12,64}", name):
        raise UnsafeContext("Expected one local demo container")
    code = ("from pathlib import Path; import hashlib,json; root=Path('/app/frontend/dist'); "
            "print(json.dumps({p.relative_to(root).as_posix(): "
            "{'size':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} "
            "for p in root.rglob('*') if p.is_file()}))")
    return json.loads(docker("exec", name, "python", "-c", code, capture=True, timeout=10).stdout)


def verify_started_service():
    deadline = time.monotonic() + 10
    while True:
        try:
            ready = json.loads(local_response("/api/health", ("application/json",), limit=4096))
            if ready != {"status": "ok"}:
                raise UnsafeContext("Unexpected local health contract")
            break
        except (OSError, URLError, ValueError):
            if time.monotonic() >= deadline:
                raise UnsafeContext("Local health did not become ready") from None
            time.sleep(.1)
    files = runtime_assets()
    if not isinstance(files, dict) or "index.html" not in files or not 2 <= len(files) <= 20:
        raise UnsafeContext("Unexpected runtime frontend inventory")
    types = {".js": ("text/javascript", "application/javascript"), ".css": ("text/css",), ".svg": ("image/svg+xml",)}
    index = None
    # Every body is read exactly once. A partial/error/mismatched body fails startup.
    for name, expected in sorted(files.items()):
        if name == "index.html":
            path, media = "/", ("text/html",)
        elif re.fullmatch(r"assets/[A-Za-z0-9_-]+\.(?:js|css|svg)", name):
            path, media = "/" + name, types[Path(name).suffix]
        else:
            raise UnsafeContext("Unexpected runtime frontend inventory")
        if not isinstance(expected, dict):
            raise UnsafeContext("Unexpected runtime frontend inventory")
        raw = local_response(path, media, limit=2_000_000)
        if len(raw) != expected.get("size") or digest(raw) != expected.get("sha256"):
            raise UnsafeContext("Frontend response differs from built runtime bytes")
        if name == "index.html":
            index = raw.decode("utf-8")
    class References(HTMLParser):
        def handle_starttag(self, _tag, attributes):
            for key, value in attributes:
                if key in ("src", "href") and (not value or value.removeprefix("/") not in files
                                                or not value.startswith("/assets/")):
                    raise UnsafeContext("Unexpected startup resource reference")
    if "AI Study Buddy" not in index:
        raise UnsafeContext("Unexpected frontend entry document")
    References().feed(index)


def compose(*arguments, capture=False):
    local_endpoint()  # Cleanup needs endpoint safety, not a working Buildx builder.
    return docker("compose", "--project-name", PROJECT, "--project-directory", str(ROOT), "--env-file", os.devnull,
                  "-f", str(ROOT / "compose.yaml"), *arguments, capture=capture)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("verify-context", "build", "up", "down", "logs"))
    args = parser.parse_args()
    try:
        if args.command == "verify-context":
            sentinel_preflight()
            with staged_context() as stage:
                print(f"PASS: exact {len(read_manifest())}-file context, hashes, exclusions and rejected symlinks")
        elif args.command == "build":
            build()
        elif args.command == "up":
            compose("up", "-d", "--no-build", "--pull", "never")
            verify_started_service()
            print("AI Study Buddy: http://127.0.0.1:8000 (stop: python scripts/docker_demo.py down)")
        elif args.command == "down":
            compose("down", "--timeout", "10")
        else:
            compose("logs", "--no-log-prefix", "demo")
    except (UnsafeContext, OSError, ValueError, HTTPException, subprocess.SubprocessError):
        parser.exit(1, "Docker demo could not complete. Check the approved manifest, local Docker Desktop, linux/arm64 target and README troubleshooting. Complete host delivery was not established. Use down to stop any started demo. No remote builder or fallback is used.\n")


if __name__ == "__main__":
    main()
