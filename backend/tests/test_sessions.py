"""Independent owned-clock/session checks; no browser UI or factual-review claim."""
import asyncio
from copy import deepcopy
from functools import partial
import gc
import hashlib
import json
import os
from pathlib import Path
import secrets
import shutil
import subprocess
import sys
import weakref

from fastapi.testclient import TestClient
import pytest

from backend.app.contracts import CreateSessionRequest, SessionCreated, SessionFailure
from backend.app.demo_assets import load_candidate
from backend.app.main import create_app
from backend.app.sessions import LEASE_SECONDS, SessionStore

ROOT = Path(__file__).resolve().parents[2]
REQUEST = {"documentId": "strategisk-ledelse-v2", "language": "en", "detail": "brief", "acknowledged": True}
INVALID = json.loads((Path(__file__).parent / "fixtures/sessions/invalid-candidate.json").read_text())


class Clock:
    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now

    def advance(self, seconds):
        self.now += seconds


def request(**changes):
    return CreateSessionRequest.model_validate({**REQUEST, **changes})


async def ticks():
    for _ in range(8):
        await asyncio.sleep(0)


class DelayedLoader:
    """An owned adapter that acknowledges cancellation but delays actual release."""
    def __init__(self):
        self.started = asyncio.Event()
        self.cancelled = asyncio.Event()
        self.release = asyncio.Event()
        self.calls = []

    async def __call__(self, language, detail):
        self.calls.append((language, detail))
        self.started.set()
        try:
            await self.release.wait()
        except asyncio.CancelledError:
            self.cancelled.set()
            await self.release.wait()
        return load_candidate(language, detail)


@pytest.mark.parametrize("changes", [
    {"language": None}, {"detail": None}, {"documentId": "private-file"},
    {"acknowledged": False}, {"acknowledged": 1}, {"acknowledged": "true"},
    {"language": "en", "detail": "brief", "timestamp": 1800000},
    {"sessionHandle": "borrowed"}, {"fileName": "/private/secret.pdf"},
])
def test_create_rejects_missing_choices_ack_and_client_authority(changes):
    with TestClient(create_app()) as client:
        first = client.post("/api/study/sessions", json=REQUEST).json()
        response = client.post("/api/study/sessions", json={**REQUEST, **changes})
        assert response.status_code == 422
        assert response.json() == {"status": "rejected", "code": "invalid-request"}
        current = client.get("/api/study/session", headers={"X-Study-Session": first["sessionHandle"]}).json()
        assert current["session"]["language"] == "en"
        assert current["session"]["acknowledged"] is True


@pytest.mark.parametrize("missing", list(REQUEST))
def test_no_create_fields_are_implicitly_borrowed(missing):
    body = {key: value for key, value in REQUEST.items() if key != missing}
    with TestClient(create_app()) as client:
        assert client.post("/api/study/sessions", json=body).status_code == 422


def test_independent_clients_explicit_handles_fixed_choices_and_owned_responses():
    app = create_app()
    with TestClient(app) as first:
        # Two distinct HTTP clients use the one authority; neither gets a cookie.
        from httpx2 import Client
        # The TestClient's transport can be shared without shared header/cookie state.
        with Client(transport=first._transport, base_url="http://testserver") as second:
            one = first.post("/api/study/sessions", json=REQUEST)
            two = second.post("/api/study/sessions", json={**REQUEST, "language": "nb", "detail": "detailed"})
            assert "set-cookie" not in one.headers and "set-cookie" not in two.headers
            a, b = one.json(), two.json()
            assert a["sessionHandle"] != b["sessionHandle"]
            assert a["session"]["documentInstanceId"] != b["session"]["documentInstanceId"]
            assert second.get("/api/study/session").json() == {"status": "rejected", "code": "unavailable"}
            assert first.post("/api/study/sessions", json=REQUEST).json()["code"] == "capacity"
            a["session"]["language"] = "nb"
            a["session"]["acknowledged"] = False
            headers = {"X-Study-Session": one.json()["sessionHandle"]}
            assert first.get("/api/study/session", headers=headers).json()["session"]["language"] == "en"
            assert second.get("/api/study/session", headers={"X-Study-Session": b["sessionHandle"]}).json()["session"]["language"] == "nb"
            assert first.get("/api/study/session", headers=headers).headers["cache-control"] == "no-store"


def test_atomic_admission_up_to_two_without_eviction_or_queue():
    async def scenario():
        store = SessionStore()
        values = await asyncio.gather(*(store.create(request()) for _ in range(3)))
        assert sum(isinstance(v, SessionCreated) for v in values) == 2
        assert sum(isinstance(v, SessionFailure) and v.code == "capacity" for v in values) == 1
        for value in values:
            if isinstance(value, SessionCreated):
                assert (await store.read(value.session_handle)).status == "active"
        await store.shutdown()
    asyncio.run(scenario())


@pytest.mark.parametrize("operation", ["read", "heartbeat", "start_summary"])
def test_lease_exact_boundary_checked_before_every_contact(operation):
    async def scenario():
        clock = Clock()
        store = SessionStore(clock=clock)
        admitted = await store.create(request())
        assert admitted.session.lease.remaining_ms == 1800000
        assert admitted.session.lease.heartbeat_interval_ms == 60000
        clock.advance(1799.999)
        assert (await getattr(store, operation)(admitted.session_handle)).status != "rejected"
        clock.advance(1800)
        assert (await getattr(store, operation)(admitted.session_handle)).code == "unavailable"
        assert (await store.heartbeat(admitted.session_handle)).code == "unavailable"
        assert (await store.read(secrets.token_urlsafe(32))).code == "unavailable"
        await store.shutdown()
    asyncio.run(scenario())


def test_quiet_reading_heartbeat_no_absolute_cutoff_and_wrong_handle_no_renewal():
    async def scenario():
        clock = Clock()
        store = SessionStore(clock=clock)
        first, other = await store.create(request()), await store.create(request(language="nb"))
        # Five hours of explicit text-free accepted contacts are still valid.
        for _ in range(300):
            clock.advance(60)
            assert (await store.heartbeat(first.session_handle)).lease.remaining_ms == 1800000
        assert (await store.heartbeat(other.session_handle)).code == "unavailable"
        assert (await store.heartbeat(secrets.token_urlsafe(32))).code == "unavailable"
        clock.advance(1800)
        assert (await store.read(first.session_handle)).code == "unavailable"  # wake revalidation
        await store.shutdown()
    asyncio.run(scenario())


def test_server_work_never_renews_and_expired_publication_cannot_recreate():
    async def scenario():
        clock, loader = Clock(), DelayedLoader()
        store = SessionStore(clock=clock, candidate_loader=loader)
        admitted = await store.create(request())
        started = await store.start_summary(admitted.session_handle)
        await loader.started.wait()
        clock.advance(1800)
        loader.release.set()
        await ticks()
        assert (await store.read(admitted.session_handle)).code == "unavailable"
        assert not await store.publish(admitted.session_handle, started.attempt_id, load_candidate("en", "brief"))
        await store.sweep()
        assert not store._workspaces
        await store.shutdown()
    asyncio.run(scenario())


def test_publication_rechecks_lease_after_validation(monkeypatch):
    import backend.app.sessions as module
    async def scenario():
        clock, loader = Clock(), DelayedLoader()
        store = SessionStore(clock=clock, candidate_loader=loader)
        admitted = await store.create(request())
        started = await store.start_summary(admitted.session_handle)
        original = module.accept_summary
        def delayed_accept(*args, **kwargs):
            accepted = original(*args, **kwargs)
            clock.advance(1800)
            return accepted
        monkeypatch.setattr(module, "accept_summary", delayed_accept)
        assert not await store.publish(admitted.session_handle, started.attempt_id, load_candidate("en", "brief"))
        assert (await store.read(admitted.session_handle)).code == "unavailable"
        loader.release.set()
        await store.shutdown()
    asyncio.run(scenario())


def test_atomic_acceptance_mutation_boundaries_failure_preservation_manual_retry():
    async def scenario():
        loader = DelayedLoader()
        store = SessionStore(candidate_loader=loader)
        admitted = await store.create(request())
        handle = admitted.session_handle
        initial = await store.start_summary(handle)
        candidate = load_candidate("en", "brief")
        assert await store.publish(handle, initial.attempt_id, candidate)
        current = (await store.read(handle)).session
        baseline = current.summary.model_dump()
        # Both adapter-owned input and returned nested lists are detached.
        candidate.blocks.clear()
        current.summary.blocks.clear()
        current.summary.sources[0].segments.clear()
        current.summary.notices.clear()
        assert (await store.read(handle)).session.summary.model_dump() == baseline
        assert not await store.publish(handle, initial.attempt_id, load_candidate("en", "brief"))
        loader.release.set()
        await ticks()  # publishing a DTO is not the same as releasing its owned task
        for bad in (deepcopy(INVALID), {**deepcopy(INVALID), "blocks": []}, load_candidate("nb", "brief")):
            fresh = await store.start_summary(handle)
            assert fresh.attempt_id != initial.attempt_id
            assert not await store.publish(handle, fresh.attempt_id, bad)
            view = (await store.read(handle)).session
            assert view.attempt.status == "rejected"
            assert view.summary.model_dump() == baseline
            await ticks()
        # No fallback or retry appeared. Only the explicit start operation made attempts.
        calls_before = len(loader.calls)
        await ticks()
        assert len(loader.calls) == calls_before
        last = await store.start_summary(handle)
        assert await store.publish(handle, last.attempt_id, load_candidate("en", "brief"))
        assert (await store.read(handle)).session.attempt.status == "accepted"
        loader.release.set()
        await store.shutdown()
    asyncio.run(scenario())


def test_wrong_session_older_duplicate_and_ended_results_are_stale():
    async def scenario():
        loader = DelayedLoader()
        store = SessionStore(candidate_loader=loader)
        a, b = await store.create(request()), await store.create(request())
        old = await store.start_summary(a.session_handle)
        await loader.started.wait()
        newer = await store.start_summary(a.session_handle)
        theirs = await store.start_summary(b.session_handle)
        candidate = load_candidate("en", "brief")
        assert not await store.publish(b.session_handle, newer.attempt_id, candidate)
        assert not await store.publish(a.session_handle, old.attempt_id, candidate)
        assert not await store.publish(a.session_handle, theirs.attempt_id, candidate)
        assert await store.publish(a.session_handle, newer.attempt_id, candidate)
        assert not await store.publish(a.session_handle, newer.attempt_id, candidate)
        assert (await store.read(b.session_handle)).session.summary is None
        await store.end(a.session_handle)
        assert not await store.publish(a.session_handle, newer.attempt_id, candidate)
        loader.release.set()
        await store.shutdown()
    asyncio.run(scenario())


def test_confirmed_end_invalidates_before_delayed_cancellation_and_holds_slot():
    async def scenario():
        loader = DelayedLoader()
        store = SessionStore(candidate_loader=loader)
        await store.start()
        first, second = await store.create(request()), await store.create(request())
        started = await store.start_summary(first.session_handle)
        await loader.started.wait()
        # Cancelling confirmation means no call: accepted state is still present.
        before = (await store.read(first.session_handle)).session
        assert (await store.read(first.session_handle)).session.document_instance_id == before.document_instance_id
        ended = await store.end(first.session_handle)
        assert ended.status == "ended"
        assert (await store.read(first.session_handle)).code == "unavailable"
        assert (await store.heartbeat(first.session_handle)).code == "unavailable"
        assert (await store.end(first.session_handle)).status == "ended"
        assert (await store.end(secrets.token_urlsafe(32))).status == "ended"
        await loader.cancelled.wait()
        assert (await store.create(request())).code == "capacity"
        assert (await store.read(second.session_handle)).status == "active"
        assert not await store.publish(first.session_handle, started.attempt_id, load_candidate("en", "brief"))
        loader.release.set()
        await ticks()
        await store.sweep()
        assert first.session_handle not in store._workspaces
        assert (await store.create(request())).status == "created"
        await store.shutdown()
    asyncio.run(scenario())


def test_operating_sweep_releases_actual_task_snapshot_and_summary_references():
    async def scenario():
        clock = Clock()
        store = SessionStore(clock=clock)
        admitted = await store.create(request())
        handle = admitted.session_handle
        await store.start_summary(handle)
        await ticks()
        workspace = store._workspaces[handle]
        assert workspace.summary is not None
        snapshot_ref, summary_ref = weakref.ref(workspace.document.snapshot), weakref.ref(workspace.summary)
        task_refs = [weakref.ref(task) for task in workspace.tasks.values()]
        clock.advance(1830)  # worst next 30-second sweep after lease expiry
        await store.sweep()
        await ticks()
        gc.collect()
        assert handle not in store._workspaces
        assert workspace.document is None and workspace.summary is None and not workspace.tasks
        assert snapshot_ref() is None and summary_ref() is None
        assert all(ref() is None for ref in task_refs)
        assert clock.now < 1860  # within 31 minutes; default release is immediate
        await store.shutdown()
    asyncio.run(scenario())


def test_running_maintenance_releases_orphans_without_further_client_contacts(monkeypatch):
    import backend.app.sessions as module
    async def scenario():
        clock = Clock()
        monkeypatch.setattr(module, "SWEEP_SECONDS", .01)
        store = SessionStore(clock=clock)
        await store.start()
        admitted = await store.create(request())
        await store.start_summary(admitted.session_handle)
        await ticks()
        assert store._workspaces[admitted.session_handle].summary is not None
        clock.advance(1800)
        start = asyncio.get_running_loop().time()
        async def released():
            while store._workspaces:
                await asyncio.sleep(.001)
        await asyncio.wait_for(released(), timeout=1)
        assert asyncio.get_running_loop().time() - start < module.RELEASE_TARGET_SECONDS
        await store.shutdown()
    asyncio.run(scenario())


def test_admission_owns_snapshot_and_cancel_confirmation_preserves_accepted_material():
    from backend.app.demo_assets import load_document
    async def scenario():
        original = load_document()
        loader = DelayedLoader()
        store = SessionStore(document_loader=lambda: original, candidate_loader=loader)
        admitted = await store.create(request())
        # An adapter-retained DTO must not hold a writable session snapshot.
        original.snapshot.pages.clear()
        original.manifest.variants.clear()
        started = await store.start_summary(admitted.session_handle)
        assert await store.publish(admitted.session_handle, started.attempt_id, load_candidate("en", "brief"))
        before = (await store.read(admitted.session_handle)).session.model_dump(exclude={"lease"})
        # Cancellation is the absence of an end intent; the service changes nothing.
        after = (await store.read(admitted.session_handle)).session.model_dump(exclude={"lease"})
        assert after == before
        loader.release.set()
        await store.shutdown()
    asyncio.run(scenario())


def test_shutdown_joins_owned_tasks_and_sweep_restart_restores_nothing():
    async def scenario():
        loader = DelayedLoader()
        store = SessionStore(candidate_loader=loader)
        await store.start()
        admitted = await store.create(request())
        await store.start_summary(admitted.session_handle)
        await loader.started.wait()
        maintenance = store._maintenance
        shutdown = asyncio.create_task(store.shutdown())
        await loader.cancelled.wait()
        assert not shutdown.done()  # cannot claim release before adapter exits
        loader.release.set()
        await shutdown
        assert maintenance.done() and not store._workspaces and store._maintenance is None
        replacement = SessionStore()
        assert (await replacement.read(admitted.session_handle)).code == "unavailable"
        assert (await replacement.create(request())).status == "created"
        await replacement.shutdown()
    asyncio.run(scenario())


@pytest.mark.parametrize("path", ["heartbeat", "end", "summary"])
def test_controls_are_text_free_no_body_completion_or_time_authority(path):
    with TestClient(create_app()) as client:
        admitted = client.post("/api/study/sessions", json=REQUEST).json()
        headers = {"X-Study-Session": admitted["sessionHandle"]}
        for body in ({"timestamp": 99999999999}, {"language": "nb"}, {"attemptId": "borrowed", "candidate": INVALID}):
            response = client.post(f"/api/study/{path}", headers=headers, json=body)
            assert response.status_code == 422
            assert response.json() == {"status": "rejected", "code": "invalid-request"}
        assert client.post("/api/study/publish", headers=headers, json=INVALID).status_code == 404
        assert client.get("/api/study/session", headers=headers).json()["status"] == "active"


def test_privacy_failures_and_logs_never_echo_raw_input_header_or_paths(caplog, capsys):
    secret = "owned-private-key-excerpt-/private/person.pdf"
    with TestClient(create_app()) as client:
        invalids = [
            client.post("/api/study/sessions", json={**REQUEST, "documentId": secret}),
            client.post("/api/study/sessions", content='{"private":' + secret, headers={"Content-Type": "application/json"}),
            client.get("/api/study/session", headers={"X-Study-Session": secret}),
            client.post("/api/study/summary", json={"excerpt": secret}),
        ]
        for response in invalids:
            assert response.json() == {"status": "rejected", "code": "invalid-request"}
            assert secret not in response.text
        assert client.get("/api/study/session", headers={"X-Study-Session": secrets.token_urlsafe(32)}).json()["code"] == "unavailable"
    output = capsys.readouterr()
    assert secret not in caplog.text + output.out + output.err


def test_internal_loader_failure_is_safe_no_automatic_retry(caplog):
    async def scenario():
        calls = []
        async def failure(*args):
            calls.append(args)
            raise ValueError("owned-secret /private/path content excerpt")
        store = SessionStore(candidate_loader=failure)
        admitted = await store.create(request())
        await store.start_summary(admitted.session_handle)
        await ticks()
        view = (await store.read(admitted.session_handle)).session
        assert view.summary is None and view.attempt.status == "rejected"
        await ticks()
        assert len(calls) == 1
        await store.shutdown()
    asyncio.run(scenario())
    assert "owned-secret" not in caplog.text


def test_admission_asset_failure_safe_does_not_hold_capacity():
    async def scenario():
        def broken():
            raise ValueError("owned-secret /private/source.pdf")
        store = SessionStore(document_loader=broken)
        for _ in range(3):
            assert (await store.create(request())).code == "saved-unavailable"
        assert not store._workspaces
        await store.shutdown()
    asyncio.run(scenario())


@pytest.mark.parametrize("dummy_key", [False, True])
@pytest.mark.parametrize("result_state", ["accepted", "source-rejected", "shape-rejected"])
def test_fresh_process_network_denied_key_independence_and_protected_files(dummy_key, result_state):
    watched = [ROOT / "demo/assets", ROOT / "demo/review", ROOT / ".local"]
    before = {p: p.read_bytes() for folder in watched for p in folder.rglob("*") if p.is_file()}
    code = '''
import socket, sys

def denied(*args, **kwargs):
    raise AssertionError("External traffic forbidden before app import")
socket.socket.connect = denied
socket.socket.connect_ex = denied
socket.create_connection = denied
socket.getaddrinfo = denied
from fastapi.testclient import TestClient
from backend.app.main import create_app
from backend.app.sessions import SessionStore
from backend.app.demo_assets import load_candidate
result_state = sys.argv[1]
async def candidate(language, detail):
    value = load_candidate(language, detail).model_dump()
    if result_state == "source-rejected":
        value["blocks"][1]["items"][0]["references"][0]["excerpt"] = "owned-secret-excerpt-not-in-original"
    elif result_state == "shape-rejected":
        value["blocks"] = []
    return value
request = {"documentId":"strategisk-ledelse-v2","language":"en","detail":"brief","acknowledged":True}
app = create_app(session_factory=lambda: SessionStore(candidate_loader=candidate))
with TestClient(app) as client:
    assert client.get("/api/health").json() == {"status":"ok"}
    created = client.post("/api/study/sessions", json=request).json()
    headers = {"X-Study-Session": created["sessionHandle"]}
    assert client.post("/api/study/summary", headers=headers, json={}).json()["status"] == "loading"
    for _ in range(100):
        view = client.get("/api/study/session", headers=headers).json()
        if view["session"]["attempt"]["status"] != "loading":
            break
    expected = "accepted" if result_state == "accepted" else "rejected"
    assert view["session"]["attempt"]["status"] == expected
    assert (view["session"]["summary"] is not None) == (expected == "accepted")
    bad = client.post("/api/study/heartbeat", headers=headers, json={"excerpt":"owned-private-input"})
    assert bad.json() == {"status":"rejected", "code":"invalid-request"}
    assert client.post("/api/study/heartbeat", headers=headers, json={}).json()["status"] == "renewed"
    assert client.post("/api/study/end", headers=headers, json={}).json() == {"status":"ended"}
    assert client.get("/api/study/session", headers=headers).json()["code"] == "unavailable"
with TestClient(app) as restarted:
    assert restarted.get("/api/study/session", headers=headers).json()["code"] == "unavailable"
print("PASS: key-independent local session lifecycle")
'''
    environment = os.environ.copy()
    for name in list(environment):
        if any(marker in name.upper() for marker in ("API_KEY", "TOKEN", "SECRET")):
            environment.pop(name)
    if dummy_key:
        environment["OPENAI_API_KEY"] = "owned-unrelated-session-dummy-key"
    result = subprocess.run([sys.executable, "-c", code, result_state], cwd=ROOT, env=environment, capture_output=True, text=True, timeout=15)
    assert result.returncode == 0, result.stderr
    assert result.stdout == "PASS: key-independent local session lifecycle\n"
    assert result.stderr == ""
    assert before == {p: p.read_bytes() for folder in watched for p in folder.rglob("*") if p.is_file()}
    assert not (ROOT / ".local/ai-study-buddy-costs").exists()


def test_default_loader_binds_candidate_to_admitted_manifest(monkeypatch, tmp_path):
    import backend.app.sessions as module
    from backend.app.demo_assets import load_document
    assets = Path(shutil.copytree(ROOT / "demo/assets", tmp_path / "disposable-assets"))
    monkeypatch.setattr(module, "load_candidate", partial(load_candidate, assets=assets))

    async def scenario():
        store = SessionStore(document_loader=partial(load_document, assets))
        admitted = await store.create(request())
        candidate_path, manifest_path = assets / "summaries/en-brief.json", assets / "manifest.json"
        candidate = json.loads(candidate_path.read_text())
        candidate["blocks"][1]["items"][0]["content"][1]["text"] += " Owned unreviewed test alteration."
        candidate_path.write_text(json.dumps(candidate), encoding="utf-8")
        manifest = json.loads(manifest_path.read_text())
        for record in manifest["variants"]:
            if (record["language"], record["detail"]) == ("en", "brief"):
                record["sha256"] = hashlib.sha256(candidate_path.read_bytes()).hexdigest()
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        # The mutable replacement agrees with itself but is not the admitted identity.
        assert load_candidate("en", "brief", assets=assets)
        await store.start_summary(admitted.session_handle)
        await ticks()
        view = (await store.read(admitted.session_handle)).session
        assert view.attempt.status == "rejected" and view.summary is None
        await store.shutdown()
    asyncio.run(scenario())


def test_superseded_owned_attempts_are_bounded_until_actual_release():
    async def scenario():
        clock, delayed = Clock(), DelayedLoader()
        calls = 0
        async def loader(language, detail):
            nonlocal calls
            calls += 1
            return load_candidate(language, detail) if calls == 1 else await delayed(language, detail)
        store = SessionStore(clock=clock, candidate_loader=loader)
        admitted = await store.create(request())
        handle = admitted.session_handle
        await store.start_summary(handle)
        await ticks()
        baseline = (await store.read(handle)).session.summary.model_dump()
        await store.start_summary(handle)
        await delayed.started.wait()
        latest = await store.start_summary(handle)
        await delayed.cancelled.wait()
        await ticks()
        workspace = store._workspaces[handle]
        assert len(workspace.tasks) == 2 and calls == 3
        last_contact = workspace.last_contact
        clock.advance(10)
        for _ in range(100):
            assert (await store.start_summary(handle)).code == "capacity"
        assert len(workspace.tasks) == 2 and calls == 3
        assert workspace.last_contact == last_contact
        assert workspace.attempt.id == latest.attempt_id and workspace.attempt.status == "loading"
        assert workspace.summary.model_dump() == baseline
        delayed.release.set()
        await ticks()
        recovered = await store.start_summary(handle)
        assert recovered.status == "loading" and recovered.attempt_id != latest.attempt_id
        await ticks()
        assert (await store.read(handle)).session.attempt.status == "accepted"
        await store.shutdown()
    asyncio.run(scenario())


def test_success_then_loader_exception_preserves_exact_accepted_bundle_without_retry():
    async def scenario():
        calls = 0
        async def loader(language, detail):
            nonlocal calls
            calls += 1
            if calls == 1:
                return load_candidate(language, detail)
            raise ValueError("owned-private-loader-failure")
        store = SessionStore(candidate_loader=loader)
        admitted = await store.create(request())
        await store.start_summary(admitted.session_handle)
        await ticks()
        baseline = (await store.read(admitted.session_handle)).session.summary.model_dump()
        assert baseline["sources"] and baseline["notices"] and baseline["blocks"]
        failed = await store.start_summary(admitted.session_handle)
        await ticks()
        view = (await store.read(admitted.session_handle)).session
        assert view.attempt.id == failed.attempt_id and view.attempt.status == "rejected"
        assert view.summary.model_dump() == baseline
        await ticks()
        assert calls == 2
        await store.shutdown()
    asyncio.run(scenario())


def test_stale_loader_exception_cannot_reject_loading_replacement():
    async def scenario():
        old_started, old_cancelled, old_release = asyncio.Event(), asyncio.Event(), asyncio.Event()
        latest_started, latest_release = asyncio.Event(), asyncio.Event()
        calls = 0
        async def loader(language, detail):
            nonlocal calls
            calls += 1
            if calls == 1:
                old_started.set()
                try:
                    await old_release.wait()
                except asyncio.CancelledError:
                    old_cancelled.set()
                    await old_release.wait()
                raise ValueError("owned-old-loader-failure")
            latest_started.set()
            await latest_release.wait()
            return load_candidate(language, detail)
        store = SessionStore(candidate_loader=loader)
        admitted = await store.create(request())
        await store.start_summary(admitted.session_handle)
        await old_started.wait()
        latest = await store.start_summary(admitted.session_handle)
        await old_cancelled.wait()
        await latest_started.wait()
        old_release.set()
        await ticks()
        view = (await store.read(admitted.session_handle)).session
        assert view.attempt.id == latest.attempt_id and view.attempt.status == "loading"
        assert view.summary is None
        latest_release.set()
        await ticks()
        view = (await store.read(admitted.session_handle)).session
        assert view.attempt.id == latest.attempt_id and view.attempt.status == "accepted"
        assert view.summary is not None and calls == 2
        await store.shutdown()
    asyncio.run(scenario())


def test_unattended_expiry_running_material_retains_capacity_until_release(monkeypatch):
    import backend.app.sessions as module
    from backend.app.summary_validation import accept_summary
    async def scenario():
        clock = Clock()
        started, cancelled, release = asyncio.Event(), asyncio.Event(), asyncio.Event()
        owned_refs = {}
        monkeypatch.setattr(module, "SWEEP_SECONDS", .01)
        async def loader(language, detail):
            document = store._workspaces[handle].document
            candidate = load_candidate(language, detail)
            accepted = accept_summary(candidate, document.snapshot, file_name=document.manifest.file_name,
                                      language=language, detail=detail)
            owned_refs.update(snapshot=weakref.ref(document.snapshot), candidate=weakref.ref(candidate),
                              accepted=weakref.ref(accepted))
            started.set()
            try:
                await release.wait()
            except asyncio.CancelledError:
                cancelled.set()
                await release.wait()
            return candidate
        store = SessionStore(clock=clock, candidate_loader=loader)
        await store.start()
        admitted, other = await store.create(request()), await store.create(request())
        handle = admitted.session_handle
        await store.start_summary(handle)
        await started.wait()
        workspace = store._workspaces[handle]
        task_ref = weakref.ref(next(iter(workspace.tasks.values())))
        clock.advance(1790)
        await store.heartbeat(other.session_handle)
        clock.advance(40)  # unattended next-sweep point, 1830 seconds since last contact
        await asyncio.wait_for(cancelled.wait(), timeout=1)
        assert not workspace.active and workspace.document is None and workspace.summary is None
        assert workspace.attempt is None and task_ref() is not None
        assert all(ref() is not None for ref in owned_refs.values())
        assert (await store.create(request())).code == "capacity"
        assert (await store.read(handle)).code == "unavailable"
        clock.advance(module.RELEASE_TARGET_SECONDS)
        release.set()
        async def fully_released():
            while handle in store._workspaces:
                await asyncio.sleep(.001)
        await asyncio.wait_for(fully_released(), timeout=1)
        await ticks()
        gc.collect()
        assert task_ref() is None and all(ref() is None for ref in owned_refs.values())
        assert clock.now == 1835 and clock.now < 1860
        assert (await store.create(request())).status == "created"
        await store.shutdown()
    asyncio.run(scenario())


def assert_safe_headers(response):
    assert response.headers["cache-control"] == "no-store"
    assert response.headers["x-content-type-options"] == "nosniff"
    assert response.headers["referrer-policy"] == "no-referrer"
    assert "connect-src 'self'" in response.headers["content-security-policy"]


def test_control_body_limit_runs_before_json_parser(monkeypatch):
    from starlette.requests import Request
    from backend.app.main import MAX_STUDY_BODY_BYTES
    parsed = []
    original = Request.json
    async def observed_json(self):
        parsed.append(True)
        return await original(self)
    monkeypatch.setattr(Request, "json", observed_json)
    with TestClient(create_app()) as client:
        response = client.post("/api/study/sessions", content=b"x" * (MAX_STUDY_BODY_BYTES + 1),
                               headers={"Content-Type": "application/json"})
        assert response.status_code == 413 and not parsed
        assert response.json() == {"status": "rejected", "code": "invalid-request"}
        assert_safe_headers(response)


def test_chunked_control_body_stops_receiving_before_downstream_parser():
    from backend.app.main import MAX_STUDY_BODY_BYTES, StudyBodyLimit
    async def scenario():
        received, parsed, sent = [], [], []
        messages = [
            {"type": "http.request", "body": b"{" + b"x" * 2048, "more_body": True},
            {"type": "http.request", "body": b"x" * 2048, "more_body": True},
            {"type": "http.request", "body": b"never-received", "more_body": False},
        ]
        async def receive():
            received.append(True)
            return messages.pop(0)
        async def send(message):
            sent.append(message)
        async def downstream(*args):
            parsed.append(True)
        app = StudyBodyLimit(downstream)
        await app({"type": "http", "path": "/api/study/sessions", "headers": [(b"transfer-encoding", b"chunked")]}, receive, send)
        assert MAX_STUDY_BODY_BYTES == 4096 and len(received) == 2 and not parsed
        assert sent[0]["status"] == 413
        assert json.loads(sent[1]["body"]) == {"status": "rejected", "code": "invalid-request"}
    asyncio.run(scenario())


def test_malformed_utf8_and_study_http_errors_have_safe_contract_and_headers():
    with TestClient(create_app()) as client:
        responses = [
            client.post("/api/study/sessions", content=b'{"documentId":"\xff"}', headers={"Content-Type": "application/json"}),
            client.post("/api/study/session", json={}),
            client.get("/api/study/unknown"),
            client.post("/api/study/sessions", json=REQUEST, headers={"Origin": "https://forbidden.invalid"}),
        ]
        assert [response.status_code for response in responses] == [400, 405, 404, 403]
        for response in responses:
            assert response.json() == {"status": "rejected", "code": "invalid-request"}
            assert_safe_headers(response)
        assert_safe_headers(client.get("/api/health", headers={"Origin": "https://forbidden.invalid"}))


def test_unexpected_study_errors_have_safe_contract_and_common_headers():
    class BrokenStore(SessionStore):
        async def read(self, handle):
            raise ValueError("owned-secret /private/error-path.pdf")
    with TestClient(create_app(session_factory=BrokenStore)) as client:
        response = client.get("/api/study/session")
        assert response.status_code == 500
        assert response.json() == {"status": "rejected", "code": "unavailable"}
        assert_safe_headers(response)


def test_serialized_wire_schema_requires_defaulted_response_fields():
    from scripts.export_contracts import schema_text
    definitions = json.loads(schema_text())["$defs"]
    for name in ("SessionCreated", "SessionActive", "SessionRenewed", "SessionEnded", "SummaryStarted", "SessionFailure"):
        assert "status" in definitions[name]["required"]
    assert set(definitions["Lease"]["required"]) == {"remainingMs", "heartbeatIntervalMs"}
    from backend.app.contracts import Lease, SessionEnded
    assert SessionEnded().model_dump() == {"status": "ended"}
    assert Lease(remainingMs=1800000).model_dump() == {"remainingMs": 1800000, "heartbeatIntervalMs": 60000}
    generated = (ROOT / "frontend/src/api/types.ts").read_text()
    assert "status?:" not in generated and "heartbeatIntervalMs?:" not in generated
