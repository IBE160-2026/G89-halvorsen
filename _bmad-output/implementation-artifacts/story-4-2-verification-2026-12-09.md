# Story 4.2 verification — 9 December 2026

Implementation and mandatory three-layer review complete; sprint **review** retains native Windows and the agreed collective Epic 4 manual review.

## Scope and ownership

- Strict contracts/generated types precede consumers. Raw PUT has no multipart/body spooling: inclusive 10 MiB actual bytes, separate 8192-byte/64-header metadata bound, 4096-byte registration/control JSON. Source digest, settings and acknowledgement remain fixed across manual retry; opaque server IDs supply authority.
- Existing SessionStore owns one copy/reservation through receipt, immediate supervisor handoff and actual release. Private candidates publish atomically after child/raw cleanup and clear on invalidation. Polls expose only coherent bounded metadata. No SourceReady, source/model quality, provider/cost path, private/final-demo file selection or new student flow.
- All verified review findings were fixed. Individual verdicts remain in the spec: cancellation/handoff and callback races, cooperative 64 KiB receipt units, phase coherence, exact reason/byte assertions, HTTP boundaries/framing, active controls, upload deletion failure and uploaded-process restart. Root additionally fixed startup-orphan admission accounting; pending old raw resources retain capacity until actual deletion.

## Native verification

Final command (approved local loopback access):

```sh
uv run --locked pytest backend/tests/test_preparation_contracts.py backend/tests/test_preparation_sessions.py backend/tests/test_preparation_transport.py backend/tests/test_pdf_sessions.py backend/tests/test_sessions.py backend/tests/test_bootstrap.py backend/tests/test_quiz_sessions.py backend/tests/test_flashcard_sessions.py backend/tests/test_container_context.py -q -k 'not actual_thirty_second_sweep_stops_expired_child_within_release_target'
```

**271 passed, 1 deselected in 12.01s.** Every new matrix test ran, including actual HTTP exact/over 10 MiB, truncation/pipelined unknown attempt, actively progressing bytes/controls, cancelled handoff and killed API/restart. The unchanged 30-second sweep reused passing evidence; the earlier affected PDF/session/bootstrap/quiz/card run was **204 passed in 68.87s**, including real 30-second lifetime/sweep.

`uv run --locked python scripts/check_contracts.py` passed. Frontend TypeScript/Vite production build passed, also in the final image. Native synthetic HTTP harness runs through the transport test above; standalone command is `uv run --locked python scripts/verify_pdf_upload.py`.

Pinned Uvicorn's prior default drain reproduced **30.02s** with a pending upload. Production now limits drain to one second; native shutdown regressions for pending receipt and an accepted real child passed within five seconds with reaping/scratch/capacity release.

## Local optional container

```sh
uv run --locked python -c 'from scripts.docker_demo import build; build(tag="ai-study-buddy-demo:story-4.2")'
uv run --locked python scripts/verify_pdf_upload_container.py
```

Exact **59-file** context/hashes/exclusions passed. Built runtime image: `sha256:1be09cbb9f889c6a67143d000bd1b4a1f6494eda130f7b4cb626f0e74ffe65a6`.

All three linux/arm64 probe modes passed: real chunked completion plus pending-body stop; detached actual worker stop/reaping; killed API parent, worker loss, startup raw cleanup, stale-handle rejection and re-admission. Original test input remained unchanged. Fault modes rename owned uploaded input inside scratch and block the unchanged worker on an owned FIFO; this is test setup, not a PDF-quality claim. UID 10001, init, network none, read-only root, no bind mounts, 16 MiB tmpfs and existing capability/memory constraints were used. Owned test containers were removed.

## Limits and permissions

Native Windows/Proactor/filesystem/handle behavior remains **unverified**. Container results establish neither native parity nor a hard child RSS cap.

Pre-body/slow-body tests scale upload windows to 0.025–0.1s; distinct-clock tests use separate 0.1s upload/0.15s child clocks. The actual 30.02s pending-body measurement is not an actual 30s abandoned pre-body test. Existing 4.1 real supervisor/sweep evidence is retained. No full 31-minute wall-clock wait is claimed. Cooperative file units do not promise interruptible kernel I/O.

Fixture/evidence permissions, ownership/access and deletion conditions are separate from ordinary logs in [fixture README](../../backend/tests/fixtures/pdf/README.md). No private source, provider/model/billing call, cost file or external transfer was used. Semantic retained-source policy and browser/live-generation gates remain later stories.
