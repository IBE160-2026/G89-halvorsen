"""Owned mocks for delivery-smoke cleanup, prerequisites and inspections."""
from contextlib import contextmanager
from copy import deepcopy
import subprocess

import pytest

import scripts.smoke_containers as smoke


@pytest.mark.parametrize("failure", ["stop", "logs", "both"])
def test_guarded_container_always_removes_after_cleanup_failure(monkeypatch, failure):
    calls = []
    stop_error = RuntimeError("owned stop diagnostic")
    log_error = RuntimeError("owned log diagnostic")

    def docker(*args, **kwargs):
        calls.append(args)
        if args[0] == "stop" and failure in ("stop", "both"):
            raise stop_error

    def logs(_name):
        if failure in ("logs", "both"):
            raise log_error

    monkeypatch.setattr(smoke, "docker", docker)
    monkeypatch.setattr(smoke, "wait_ready", lambda: None)
    monkeypatch.setattr(smoke, "check_logs", logs)
    with pytest.raises(RuntimeError) as caught:
        with smoke.guarded_container():
            pass
    assert caught.value is (log_error if failure == "logs" else stop_error)
    assert calls[-1] == ("rm", "--force", smoke.CONTAINER)


def test_guarded_cleanup_preserves_original_body_diagnostic(monkeypatch):
    calls = []
    original = RuntimeError("owned body diagnostic")

    def docker(*args, **kwargs):
        calls.append(args)
        if args[0] == "stop":
            raise RuntimeError("owned cleanup diagnostic")

    monkeypatch.setattr(smoke, "docker", docker)
    monkeypatch.setattr(smoke, "wait_ready", lambda: None)
    monkeypatch.setattr(smoke, "check_logs", lambda _: None)
    with pytest.raises(RuntimeError) as caught:
        with smoke.guarded_container():
            raise original
    assert caught.value is original
    assert calls[-1] == ("rm", "--force", smoke.CONTAINER)


@pytest.mark.parametrize("failure", ["up-error", "up-timeout"])
def test_partial_compose_start_always_attempts_owned_down(monkeypatch, failure):
    original = (subprocess.TimeoutExpired(["owned-compose"], 1) if failure == "up-timeout"
                else RuntimeError("owned startup diagnostic"))
    calls = []

    def compose(*args, **kwargs):
        calls.append(args)
        if args[0] == "up":
            raise original
        raise RuntimeError("owned cleanup diagnostic")

    monkeypatch.setattr(smoke, "compose", compose)
    with pytest.raises(type(original)) as caught:
        with smoke.compose_service():
            pytest.fail("Partial startup must not enter service checks")
    assert caught.value is original
    assert [args[0] for args in calls] == ["up", "down"]


@pytest.mark.parametrize("missing", ["index", "asset"])
def test_missing_native_build_fails_before_any_docker_action(tmp_path, monkeypatch, missing):
    monkeypatch.setattr(smoke, "ROOT", tmp_path)
    if missing == "asset":
        build = tmp_path / "frontend/dist"
        build.mkdir(parents=True)
        (build / "index.html").write_text('<script src="/assets/missing-123.js"></script>')
    for name in ("sentinel_preflight", "local_engine", "docker", "compose"):
        monkeypatch.setattr(smoke, name, lambda *_args, **_kw: pytest.fail("No Docker/preflight action before native build prerequisite"))
    with pytest.raises(SystemExit) as caught:
        smoke.main()
    assert "uv sync --locked" in str(caught.value)
    assert "npm --prefix frontend ci" in str(caught.value)
    assert "npm --prefix frontend run build" in str(caught.value)


@pytest.mark.parametrize("mutation", [None, "CapDrop", "SecurityOpt", "PidsLimit", "Memory"])
def test_runtime_hardening_requires_actual_promised_values(monkeypatch, mutation):
    ports = {"8000/tcp": [{"HostIp": "127.0.0.1", "HostPort": "8000"}]}
    view = {"Config": {"User": "10001:10001"}, "NetworkSettings": {"Ports": ports}, "Mounts": [],
            "HostConfig": {"ReadonlyRootfs": True, "Init": True, "PortBindings": ports,
                           "Binds": [], "Mounts": [], "CapDrop": ["ALL"],
                           "SecurityOpt": ["no-new-privileges:true"], "PidsLimit": 64,
                           "Memory": 256 * 1024 * 1024}}
    if mutation:
        view["HostConfig"][mutation] = {"CapDrop": [], "SecurityOpt": [], "PidsLimit": 0, "Memory": 0}[mutation]
    monkeypatch.setattr(smoke, "inspect", lambda _: deepcopy(view))

    class ContinuedInspection(Exception):
        pass

    calls = []

    def execute(*args):
        calls.append(args)
        raise ContinuedInspection

    monkeypatch.setattr(smoke, "execute", execute)
    with pytest.raises(AssertionError if mutation else ContinuedInspection):
        smoke.check_configuration("owned-container")
    assert bool(calls) is (mutation is None)


def test_smoke_id_uses_shared_pinned_compose(monkeypatch):
    calls = []
    monkeypatch.setattr(smoke, "compose", lambda *args, **kw: calls.append((args, kw)) or subprocess.CompletedProcess([], 0, "owned-id\n", ""))
    assert smoke.compose_id() == "owned-id"
    assert calls == [(("ps", "-q", "demo"), {"capture": True})]


def test_recreate_starts_with_accepted_summary(monkeypatch):
    handles = iter(("stop-handle", "kill-handle", "recreate-handle"))
    ids = iter(("original", "replacement"))
    requested, accepted, recreated = set(), set(), []

    def contact(_port, path, *, handle=None, body=None):
        if path == "sessions":
            return 200, {"sessionHandle": next(handles)}
        if path == "summary":
            requested.add(handle)
            return 200, {"status": "loading"}
        return 200, {"code": "unavailable"}

    def material(_port, handle):
        assert handle in requested
        accepted.add(handle)
        return {"session": {"summary": {"language": smoke.REQUEST["language"],
                                         "detail": smoke.REQUEST["detail"], "sources": ["owned-source"]}}}

    def compose(*args):
        assert "--force-recreate" in args
        assert "recreate-handle" in accepted
        recreated.append(args)

    monkeypatch.setattr(smoke, "contact", contact)
    monkeypatch.setattr(smoke, "material", material)
    monkeypatch.setattr(smoke, "compose_id", lambda: next(ids))
    monkeypatch.setattr(smoke, "compose", compose)
    for name in ("wait_ready", "check_configuration", "lifecycle", "execute", "verify_variants", "assert_no_layer_study", "check_logs"):
        monkeypatch.setattr(smoke, name, lambda *_args, **_kw: None)
    smoke.verify_compose_service()
    assert len(recreated) == 1


@pytest.mark.parametrize("isolated", [False, True])
def test_default_image_launcher_probe_runs_for_no_key_and_dummy_key(tmp_path, monkeypatch, isolated):
    keys, probes, configurations, compose_calls = [], [], [], []
    monkeypatch.setattr(smoke, "PORT", 49123)
    monkeypatch.setattr(smoke, "available_port", lambda: 49124)
    monkeypatch.setattr(smoke, "ROOT", tmp_path)
    monkeypatch.setattr(smoke, "snapshot", lambda: {})
    monkeypatch.setattr(smoke, "stopped", lambda _: True)

    @contextmanager
    def native(*args, **kwargs):
        yield

    @contextmanager
    def container(*, key):
        keys.append(key)
        yield "keyed" if key else "keyless"

    monkeypatch.setattr(smoke, "running", native)
    @contextmanager
    def compose_service():
        compose_calls.append(smoke.PORT)
        yield

    monkeypatch.setattr(smoke, "compose_service", compose_service)
    monkeypatch.setattr(smoke, "guarded_container", container)
    monkeypatch.setattr(smoke, "launcher_probe", lambda name: probes.append(name))
    monkeypatch.setattr(smoke, "check_configuration", lambda name: configurations.append(name))
    for name in ("require_native_build", "sentinel_preflight", "local_engine", "verify_serving", "verify_variants",
                 "inspect_stages_and_layers", "negative_assets", "assert_no_layer_study", "verify_compose_service"):
        monkeypatch.setattr(smoke, name, lambda *_args, **_kw: None)
    smoke.main(["--isolated-port"] if isolated else [])
    assert keys == [False, True] and probes == ["keyless", "keyed"]
    assert configurations == ["keyless", "keyed"]
    assert smoke.PORT == (49124 if isolated else 8000)
    assert compose_calls == ([] if isolated else [8000])
