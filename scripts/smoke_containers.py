"""Actual local Docker image, parity, exclusions and bounded lifecycle evidence.

Run after docker_demo.py build, with no other service on port 8000. Uses only
owned negative copies inside disposable tmpfs. Never mounts study/cost directories.
The permanent same-process saved-container launcher denies ordinary Python
socket/DNS outbound operations. This is not a namespace firewall or arbitrary-code sandbox.
"""
import argparse
from contextlib import contextmanager
import hashlib
import json
import re
from pathlib import Path
import sys
import tarfile
import tempfile
import time
from urllib.error import URLError

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.docker_demo import (IMAGE, PLATFORM, SENTINELS, build,
                               compose, docker, local_engine, read_manifest, sentinel_preflight)
from scripts.smoke_bootstrap import KEY, available_port, fetch, running, snapshot, stopped, verify_serving
from scripts.smoke_sessions import REQUEST, contact, material, verify_variants

PORT = 8000
MARKER = "owned-tmpfs-lifecycle-marker"
CONTAINER = "study-buddy-owned-smoke"

ENTRY_IMPORT_PROBE = r'''
import builtins,json,socket,types
listener=socket.socket()
listener.bind(('127.0.0.1',0));listener.listen(1)
original_import=builtins.__import__
observed={'guardBeforeAppImport':False}
def import_probe(name,*args,**kwargs):
    if name=='backend.app.main':
        with socket.socket() as connection:
            try: connection.connect(listener.getsockname())
            except OSError as error:
                assert str(error)=='Outbound networking is unavailable in the saved demo.'
                observed['guardBeforeAppImport']=True
            else: raise AssertionError('Application import preceded network boundary')
        return types.SimpleNamespace(main=lambda:0)
    return original_import(name,*args,**kwargs)
builtins.__import__=import_probe
try:
    import backend.app.container_entry as entry
    assert entry.main()==0
    assert observed['guardBeforeAppImport']
finally:
    builtins.__import__=original_import
    listener.close()
print(json.dumps(observed))
'''


def launcher_probe(name):
    assert json.loads(execute(name, ENTRY_IMPORT_PROBE)) == {"guardBeforeAppImport": True}



def wait_ready():
    deadline = time.monotonic() + 10
    while time.monotonic() < deadline:
        try:
            if fetch(PORT, "/api/health")[0] == 200:
                return
        except (URLError, ConnectionError, TimeoutError):
            pass
        time.sleep(.1)
    raise AssertionError("Container did not publish health on host loopback within ten seconds")


def inspect(name):
    return json.loads(docker("inspect", name, capture=True).stdout)[0]


def execute(name, code):
    return docker("exec", name, "python", "-c", code, capture=True).stdout


def check_logs(name):
    output = docker("logs", name, capture=True)
    text = output.stdout + output.stderr
    for forbidden in (KEY, "runtime-network-denied", "Traceback", "sessionHandle", "5022ba76174a",
                      "owned-negative", "T1.pdf", ".local/ai-study-buddy-costs"):
        assert forbidden not in text, "Unsafe or unexpected runtime diagnostic"
    assert all(line == f"AI Study Buddy: http://127.0.0.1:{PORT} (Ctrl+C to stop)" for line in text.splitlines())


@contextmanager
def guarded_container(*, key=False):
    arguments = ["run", "-d", "--name", CONTAINER, "--platform", PLATFORM,
                 "--init", "--user", "10001:10001", "--read-only",
                 "--tmpfs", "/tmp:rw,noexec,nosuid,nodev,size=16m,mode=1777",
                 "--publish", f"127.0.0.1:{PORT}:{PORT}", "--cap-drop", "ALL",
                 "--security-opt", "no-new-privileges:true", "--pids-limit", "64", "--memory", "256m"]
    if key:
        arguments += ["--env", "OPENAI_API_KEY=" + KEY]
    command = [] if PORT == 8000 else ["python", "-m", "backend.app.container_entry", "--container-bind", "--port", str(PORT)]
    docker(*arguments, IMAGE, *command, capture=True)
    original = None
    try:
        wait_ready()
        yield CONTAINER
    except BaseException as error:
        original = error
        raise
    finally:
        try:
            cleanup_guarded_container()
        except BaseException:
            if original is None:
                raise


def cleanup_guarded_container():
    failure = None
    try:
        try:
            docker("stop", "--timeout", "10", CONTAINER, capture=True)
        except BaseException as error:
            failure = error
        try:
            check_logs(CONTAINER)
        except BaseException as error:
            if failure is None:
                failure = error
    finally:
        try:
            docker("rm", "--force", CONTAINER, capture=True)
        except BaseException as error:
            if failure is None:
                failure = error
    if failure is not None:
        raise failure


@contextmanager
def compose_service():
    original = None
    try:
        compose("up", "-d", "--no-build", "--pull", "never")
        yield
    except BaseException as error:
        original = error
        raise
    finally:
        try:
            compose("down", "--timeout", "10")
        except BaseException:
            if original is None:
                raise


def check_configuration(name):
    view = inspect(name)
    host = view["HostConfig"]
    assert view["Config"]["User"] == "10001:10001"
    assert host["ReadonlyRootfs"] and host["Init"]
    assert host["CapDrop"] == ["ALL"]
    assert host["SecurityOpt"] == ["no-new-privileges:true"]
    assert host["PidsLimit"] == 64
    assert host["Memory"] == 256 * 1024 * 1024
    assert host["PortBindings"] == {f"{PORT}/tcp": [{"HostIp": "127.0.0.1", "HostPort": str(PORT)}]}
    assert {key: value for key, value in view["NetworkSettings"]["Ports"].items() if value} == {f"{PORT}/tcp": [{"HostIp": "127.0.0.1", "HostPort": str(PORT)}]}
    assert not host["Binds"] and not host.get("Mounts")
    assert all(m["Type"] == "tmpfs" and m["Destination"] == "/tmp" for m in view["Mounts"])
    mounts = execute(name, "from pathlib import Path; print(Path('/proc/mounts').read_text())")
    scratch = next(line.split() for line in mounts.splitlines() if line.split()[1] == "/tmp")
    assert scratch[2] == "tmpfs" and "size=16384k" in scratch[3]
    assert all(flag in scratch[3].split(",") for flag in ("nosuid", "nodev", "noexec"))
    assert "size=16m" in host["Tmpfs"]["/tmp"]
    result = json.loads(execute(name, "import os,json,shutil,importlib.metadata as m; "
        "print(json.dumps({'uid':os.getuid(),'node':shutil.which('node'),'uv':shutil.which('uv'),"
        "'packages':sorted(d.metadata['Name'].lower() for d in m.distributions())}))"))
    assert result["uid"] == 10001 and result["node"] is None and result["uv"] is None
    packages = set(result["packages"])
    assert {"fastapi", "uvicorn", "pydantic", "pypdf", "psutil", "httpx2"} <= packages
    assert not packages & {"pytest", "pymupdf", "openai"}
    # Read-only root is actually enforced, not merely an inspect flag.
    execute(name, "from pathlib import Path; import errno;\ntry: Path('/app/forbidden-write').write_text('owned')\nexcept OSError as e: assert e.errno in (errno.EROFS,errno.EACCES)\nelse: raise AssertionError('Writable root')")
    processes = json.loads(execute(name, "from pathlib import Path; import json; "
        "print(json.dumps([p.joinpath('cmdline').read_bytes().replace(bytes([0]),b' ').decode() "
        "for p in Path('/proc').iterdir() if p.name.isdigit() and p.joinpath('cmdline').exists()]))"))
    assert sum(cmd.startswith("python -m backend.app.container_entry --container-bind") for cmd in processes) == 1
    assert any("docker-init" in cmd for cmd in processes)
    assert not any("node " in cmd or "--workers" in cmd or "--reload" in cmd for cmd in processes)
    # Match all app-owned final inputs and prove there are no source/test/cache extras.
    current = json.loads(execute(name, "from pathlib import Path; import hashlib,json; "
        "print(json.dumps({str(p.relative_to('/app')):hashlib.sha256(p.read_bytes()).hexdigest() "
        "for p in Path('/app').rglob('*') if p.is_file() and '.venv' not in p.parts}))"))
    files = read_manifest()
    expected = {n: value for n, value in files.items() if n.startswith(("backend/app/", "demo/assets/"))}
    expected.update({p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                     for p in (ROOT / "frontend/dist").rglob("*") if p.is_file()})
    assert current == expected, "Final image differs from approved inputs/native built assets"


def assert_no_layer_study(name):
    changes = docker("diff", name, capture=True).stdout
    # Docker Desktop29 injects init and its mountpoint into the layer metadata.
    # These observed engine-owned paths contain no application working material.
    engine_metadata = {"C /usr", "C /usr/sbin", "A /usr/sbin/docker-init"}
    assert set(changes.splitlines()) <= engine_metadata, "Runtime wrote data into the retained writable layer"


def inspect_archive(archive):
    """Stream tar inspection without extracting any image paths to the host."""
    inputs = {}
    with tarfile.open(fileobj=archive, mode="r|*") as package:
        for member in package:
            name = member.name.removeprefix("./")
            assert MARKER not in name
            assert not any(name == "app/" + sentinel or name == "build/" + sentinel for sentinel in SENTINELS)
            if not member.isfile():
                continue
            content = package.extractfile(member)
            tail = b""
            hashed = hashlib.sha256()
            while chunk := content.read(1024 * 1024):
                hashed.update(chunk)
                buffer = tail + chunk
                assert b"SYNTHETIC-PRIVATE-EXCLUSION-SENTINEL" not in buffer
                assert KEY.encode() not in buffer
                assert MARKER.encode() not in buffer
                tail = buffer[-128:]
            if (name.startswith("build/frontend/") and not name.startswith(("build/frontend/node_modules/", "build/frontend/dist/"))
                    or name.startswith("app/") and not name.startswith("app/.venv/")):
                inputs[name] = hashed.hexdigest()
    return inputs


def inspect_stages_and_layers():
    # Export both packaging stages via the same safe context, never a root context.
    for target in ("ui", "python-deps", "uv"):
        tag = IMAGE + "-" + target
        build(target, tag)
        name = "study-buddy-inspect-" + target
        docker("create", "--name", name, tag, capture=True)
        try:
            with tempfile.TemporaryFile() as output:
                docker("export", name, stdout=output, timeout=60)
                output.seek(0)
                actual = inspect_archive(output)
                files = read_manifest()
                if target == "ui":
                    expected = {"build/" + n: digest for n,digest in files.items() if n.startswith("frontend/")}
                elif target == "python-deps":
                    expected = {"app/" + n: files[n] for n in ("pyproject.toml", "uv.lock")}
                else:
                    expected = {}
                assert actual == expected, "Stage contains unapproved workspace inputs"
        finally:
            docker("rm", name, capture=True)
    # Inspect every final image layer, including files hidden by later layers.
    with tempfile.TemporaryFile() as output:
        docker("image", "save", IMAGE, stdout=output, timeout=60)
        output.seek(0)
        with tarfile.open(fileobj=output) as saved:
            manifest = json.load(saved.extractfile("manifest.json"))
            for layer in manifest[0]["Layers"]:
                inspect_archive(saved.extractfile(layer))


def negative_assets(name):
    # All variants are owned copies in tmpfs. Real shared image assets are read-only.
    code = r'''
from backend.app.container_entry import install_network_boundary
install_network_boundary()
from pathlib import Path
import asyncio, hashlib, json, shutil
from backend.app.contracts import CreateSessionRequest
from backend.app.demo_assets import load_document, load_candidate
from backend.app.sessions import SessionStore
from backend.app.quiz_assets import load_quiz
root=Path('/tmp/owned-negative')
async def check():
    for failure in ('missing','malformed','bad-source'):
        if root.exists(): shutil.rmtree(root)
        shutil.copytree('/app/demo/assets',root)
        candidate=root/'summaries/en-brief.json'
        if failure=='missing': candidate.unlink()
        else:
            value=json.loads(candidate.read_text())
            if failure=='malformed': value['unexpected']='owned-negative-private'
            else:
                # Change one real reference; authenticate fixture to reach source validation.
                def corrupt(item):
                    if isinstance(item,dict):
                        if 'excerpt' in item: item['excerpt']='owned-negative-no-source'; return True
                        return any(corrupt(v) for v in item.values())
                    if isinstance(item,list): return any(corrupt(v) for v in item)
                    return False
                assert corrupt(value)
            candidate.write_text(json.dumps(value))
            manifest=json.loads((root/'manifest.json').read_text())
            for variant in manifest['variants']:
                if variant['language']=='en' and variant['detail']=='brief':
                    variant['sha256']=hashlib.sha256(candidate.read_bytes()).hexdigest()
            (root/'manifest.json').write_text(json.dumps(manifest))
        async def loader(language,detail,*,document):
            return load_candidate(language,detail,root,document=document)
        store=SessionStore(document_loader=lambda:load_document(root),candidate_loader=loader)
        await store.start()
        try:
            created=await store.create(CreateSessionRequest(documentId='strategisk-ledelse-v2',language='en',detail='brief',acknowledged=True))
            handle=created.session_handle
            await store.start_summary(handle)
            for _ in range(20):
                await asyncio.sleep(.01)
                view=await store.read(handle)
                if view.session.attempt.status!='loading': break
            assert view.session.summary is None and view.session.attempt.status=='rejected'
        finally: await store.shutdown()
    # Owned tmpfs Quiz copies reach shape/source acceptance with matching catalogue hashes.
    for failure in ('missing', 'malformed', 'zero', 'reduced'):
        if root.exists(): shutil.rmtree(root)
        shutil.copytree('/app/demo/assets', root)
        candidate = root/'quizzes/en.json'
        if failure == 'missing': candidate.unlink()
        else:
            value = json.loads(candidate.read_text())
            if failure == 'malformed': value['questions'][-1]['options'] = ['owned-negative']
            else:
                for question in value['questions'] if failure == 'zero' else value['questions'][:1]:
                    question['references'].append({'physicalPage': 1, 'excerpt': 'owned-negative-no-source'})
            candidate.write_text(json.dumps(value))
            manifest = json.loads((root/'quiz-manifest.json').read_text())
            for variant in manifest['variants']:
                if variant['language'] == 'en': variant['sha256'] = hashlib.sha256(candidate.read_bytes()).hexdigest()
            (root/'quiz-manifest.json').write_text(json.dumps(manifest))
        outcome = load_quiz('en', assets=root).root
        if failure == 'missing': assert outcome.status == 'unavailable'
        elif failure == 'reduced': assert outcome.status == 'accepted' and outcome.quiz.actual_count == 9
        else: assert outcome.status == 'invalid'
    shutil.rmtree(root)
asyncio.run(check())
'''
    execute(name, code)


def lifecycle(name, action, old_handle):
    execute(name, f"from pathlib import Path; Path('/tmp/{MARKER}').write_text('owned synthetic scratch')")
    assert_no_layer_study(name)
    started = time.monotonic()
    if action == "kill":
        docker("kill", "--signal", "KILL", name, capture=True)
    else:
        docker("stop", "--timeout", "10", name, capture=True)
    elapsed = time.monotonic() - started
    assert elapsed < 12
    state = inspect(name)["State"]
    assert not state["Running"] and state["Pid"] == 0 and stopped(PORT)
    # Uvicorn preserves SIGTERM after orderly lifespan shutdown; init reports143.
    # Either normal0 or conventional SIGTERM143 is valid; KILL must be137.
    assert state["ExitCode"] in ((137,) if action == "kill" else (0, 143))
    assert_no_layer_study(name)
    with tempfile.TemporaryFile() as output:
        docker("export", name, stdout=output, timeout=60)
        output.seek(0)
        inspect_archive(output)
    docker("start", name, capture=True)
    wait_ready()
    execute(name, f"from pathlib import Path; assert not Path('/tmp/{MARKER}').exists()")
    assert contact(PORT, "session", handle=old_handle)[1]["code"] == "unavailable"
    check_logs(name)
    print(f"PASS: actual {action} termination {elapsed:.3f}s (exit {state['ExitCode']}), PID/port gone, no app layer/export data, tmpfs erased, old handle rejected")


def require_native_build():
    message = ("Parity smoke needs the native install/build first: uv sync --locked; "
               "npm --prefix frontend ci; npm --prefix frontend run build. "
               "Docker build/up themselves do not require host frontend/dist.")
    index = ROOT / "frontend/dist/index.html"
    if not index.is_file():
        raise SystemExit(message)
    assets = re.findall(r'(?:src|href)="(/assets/[A-Za-z0-9_-]+\.(?:js|css|svg))"', index.read_text())
    if not assets or any(not (ROOT / "frontend/dist" / asset.lstrip("/")).is_file() for asset in assets):
        raise SystemExit(message)


def main(argv=()):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--isolated-port', action='store_true',
                        help='Use an owned free port; omit fixed-port Compose lifecycle checks.')
    args = parser.parse_args(argv)
    global PORT
    PORT = available_port() if args.isolated_port else 8000
    require_native_build()
    sentinel_preflight()
    local_engine()
    assert stopped(PORT), "Stop the existing native/container service before this smoke suite"
    before_cost = snapshot()
    protected = {p: p.read_bytes() for folder in (ROOT / "demo/assets", ROOT / "demo/review")
                 for p in folder.rglob("*") if p.is_file()}
    # Native parity baseline uses the same shared assertions and denies runtime networking.
    with running(PORT):
        verify_serving(PORT)
        verify_variants(PORT)
    inspect_stages_and_layers()
    # Actual production image and default guarded command, no key and unrelated dummy key.
    for key in (False, True):
        with guarded_container(key=key) as name:
            launcher_probe(name)
            check_configuration(name)
            verify_serving(PORT)
            verify_variants(PORT)
            negative_assets(name)
            assert_no_layer_study(name)
    if not args.isolated_port:
        with compose_service():
            verify_compose_service()
    else:
        print("LIMIT: isolated-port run omits fixed-port Compose stop/kill/recreation; reuse only unchanged revision-bound lifecycle evidence or rerun with port 8000 free.")
    assert stopped(PORT)
    assert snapshot() == before_cost
    assert all(p.read_bytes() == raw for p, raw in protected.items())
    print("PASS: native/container eight-variant exact parity, safe serving, actual-image no-key/dummy-key outbound denial, owned negatives, stages/layers/runtime/process/mounts, protected bytes unchanged (Compose lifecycle runs only in fixed-port mode)")
    print("LIMIT: inherited lease tests use owned clocks; no accelerated-clock or 30-minute production-container expiry proof. Windows/manual accessibility/human factual review and Epic 4 parser/live proofs remain unverified.")


def verify_compose_service():
    try:
        wait_ready()
        name = compose_id()
        check_configuration(name)
        for action in ("stop", "kill"):
            _, view = contact(PORT, "sessions", body=REQUEST)
            handle = view["sessionHandle"]
            contact(PORT, "summary", handle=handle, body={})
            material(PORT, handle)
            lifecycle(name, action, handle)
        _, view = contact(PORT, "sessions", body=REQUEST)
        old_handle = view["sessionHandle"]
        contact(PORT, "summary", handle=old_handle, body={})
        accepted = material(PORT, old_handle)["session"]["summary"]
        assert accepted["language"] == REQUEST["language"] and accepted["detail"] == REQUEST["detail"]
        assert accepted["sources"]
        execute(name, f"from pathlib import Path; Path('/tmp/{MARKER}').write_text('owned')")
        compose("up", "-d", "--force-recreate", "--no-build", "--pull", "never")
        wait_ready()
        replacement = compose_id()
        assert replacement != name
        execute(replacement, f"from pathlib import Path; assert not Path('/tmp/{MARKER}').exists()")
        assert contact(PORT, "session", handle=old_handle)[1]["code"] == "unavailable"
        verify_variants(PORT)
        check_configuration(replacement)
        assert_no_layer_study(replacement)
        check_logs(replacement)
    except BaseException:
        current = compose_id()
        if current:
            state = inspect(current)
            print("Observed state on failure:", json.dumps({
                "running": state["State"]["Running"], "exitCode": state["State"]["ExitCode"],
                "oomKilled": state["State"]["OOMKilled"], "restartCount": state["RestartCount"],
                "memoryLimit": state["HostConfig"]["Memory"],
            }, sort_keys=True), flush=True)
            check_logs(current)
        raise


def compose_id():
    return compose("ps", "-q", "demo", capture=True).stdout.strip()


if __name__ == "__main__":
    main(sys.argv[1:])
