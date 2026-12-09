---
title: '4.1 — Supervised bounded PDF extraction'
type: 'feature'
created: '2026-12-09'
status: 'done'
baseline_commit: '348c47403f1deb9451a58b58f63033d95e1510e1'
route: 'dispatch'
story_key: '4-1-extract-pdf-text-in-a-supervised-bounded-and-cancellable-chi'
review_loop_iteration: 0
context:
  - '{project-root}/_bmad-output/implementation-artifacts/epic-4-context.md'
  - '{project-root}/_bmad-output/planning-artifacts/epics-drafts/story-4-1.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** PDF parsing needs a stoppable process boundary without compromising session controls or retaining abandoned material.

**Approach:** Add an internal extraction service/harness under the existing session authority. All seven approved Story 4.1 acceptance blocks in `epics.md` remain binding; this specification adds implementation mapping without replacing them.

## Boundaries & Constraints

**Always:** All seven canonical acceptance blocks apply unchanged. Verify compatible runtime/parser/live-RSS pins before consumers. Pure versioned IPC precedes implementation. One fresh isolated asynchronous worker with app-owned input/arguments and minimal environment. One shared heavy reservation; two workspaces including cleanup. Preserve caller reservation through handoff and actual release. Controls remain responsive.

Independent inclusive bounds: 10 MiB input; 50 physical pages including empty slots; 1,000,000 original code points including whitespace; 2 MiB received UTF-8 JSON before decoding; 30 seconds launch through receipt; live identity-aware RSS every 250 ms, stop at observed 256 MiB. Monitoring fails closed; RSS is soft.

Invalidate before publication/cancellation. Terminate/wait/reap and release owned pipes/copies before capacity; handle Windows/POSIX differences. Verify parent loss/startup leftovers and 30-second sweep/five-second release/31-minute deletion. Preserve originals, demo, costs and unrelated accepted state.

**Never:** Uploader/student UI, SourceReady, retained-source acceptance or model calls; OCR/repair/unlocking/parser switching; shell/pickle/pools/queues; truncation/retry/limit increase; source/secrets/private-path logs; private/final-demo selection. No platform/cleanup claims without evidence. One local Story commit includes logs; no push. Manual Epic review follows implementation.

## I/O & Edge-Case Matrix

| Input/state | Required behavior |
|---|---|
| Current owned copy, valid complete JSON | Internal original-page map only; preserve empty physical slots |
| Oversize/protected/damaged/fatal input | Safe typed failure; no partial acceptance |
| Invalid/incomplete/oversize IPC | Discard whole output; stop/reap/release |
| Busy/full or duplicate/stale/wrong/ended identity | Reject without queue, revival or navigation |
| Hang/noise/crash, timeout/RSS/monitor failure | Invalidate attempt, bounded stop/reap, no diagnostic payload exposure |
| Cancel/end/expiry/parent loss | Prompt invalidation, owned cleanup before slot/capacity release |

</frozen-after-approval>

## Code Map

- `backend/app/sessions.py`: sole authority; reuse workspace/lock/lease/invalidation/reaping/maintenance. Missing: real parser ownership and shared heavy reservation.
- `backend/app/contracts.py`: strict DTO conventions; independent IPC must permit empty page text.
- `backend/app/main.py`: assembly/lifespan, one process/no reload; verify effective loop.
- `backend/app/container_entry.py`: saved outbound boundary; audit hooks do not survive child launch.
- `backend/tests/test_sessions.py`: owned clock/delayed release/control regression patterns.
- `scripts/docker_demo.py`: allowlisted context; container memory limits do not prove child RSS.

## Tasks & Acceptance

**Execution:**

- [x] `pyproject.toml`, `uv.lock`: verify/pin compatible parser and monitoring dependencies before consumers; preserve runtime baseline.
- [x] `backend/app/pdf_ipc.py`: pure versioned strict contracts, bounded identities/fields, complete page maps and aggregate limits.
- [x] `backend/app/pdf_worker.py`: isolated plain extraction, independent bounds, JSON stdout, parent-loss/lifetime guard.
- [x] `backend/app/pdf_jobs.py`: async launch, capped receipt/drains, deadline/RSS watchdog, cancellation-safe stop/reap/release.
- [x] `backend/app/sessions.py`: registered preparation, owned identity/copy, shared reservation/handoff, current-only results, cleanup; no SourceReady.
- [x] `backend/app/main.py`: lifecycle/startup leftovers and verified loop configuration.
- [x] `scripts/verify_pdf_extraction.py`: synthetic internal harness through the same authority and fixed settings.
- [x] `backend/tests/test_pdf_{ipc,worker,jobs,sessions}.py`, `backend/tests/fixtures/pdf/README.md`: matrix/boundaries, adverse children, concurrency/controls, parent loss and actual cleanup timing; separate evidence permissions.
- [x] `.dockerignore`, `deployment/context-files.json`, affected container tests: runtime allowlist and available non-root/signal/scratch checks.
- [x] `README.md`, dated Story verification, `sprint-status.yaml`, this spec and session log: concise acceptance evidence/blockers; one local commit.

**Acceptance Criteria:**

- Given a registered owned attempt, when extraction succeeds or fails, then all seven canonical acceptance blocks hold independently; no semantic/source-quality/model acceptance is inferred.
- Given unavailable native Windows or container evidence, when reporting verification, then mark it unverified and leave Story acceptance open.

## Implementation Notes

Implemented strict camelCase v1 pure IPC before consumers; isolated `-I -B` worker; bounded stdout/diagnostics; total worker deadline; identity-aware live RSS; cancellation-safe launch adoption/stop/reap/pipe release. `pdf_scratch.py` owns fixed-name copies and dead-owner startup cleanup. SessionStore retains one registered reservation through handoff and actual scratch release, gates new saved work while occupied, expires unused registration after its separate 30-second admission clock and retries failed deletion without freeing workspace/capacity. No UI/HTTP/source acceptance/model integration.

Application pins verified before consumers: unchanged Python 3.14.7 / uv 0.12.15, pypdf 7.3.1, psutil 7.2.2. Native harness uses the pinned Uvicorn asyncio factory. Detailed command/failure/correction/platform evidence is in [dated verification](story-4-1-verification-2026-12-09.md). Implementation and mandatory three-layer review are complete. Native Windows execution remains unverified; sprint status stays review and final Story acceptance stays open. Fresh local linux/arm64 container extraction/signal/reaping/forced-restart tmpfs checks passed. Existing canonical actual scheduling requirements are preserved; real 30-second child lifetime and maintenance scheduling, parent loss/startup cleanup, release/reaping and controlled lease expiry are recorded without claiming a full 31-minute wall-clock run.

Review patches preserve the approved intent: repeated cancellation is shielded; nonregular input is rejected before opening; marker I/O follows owned-directory registration; strict expected process identity survives early parent death; payload deletion precedes marker deletion; verified orphans retry; existing accepted sets resume during PDF work. Failure buffers, task references and underlying exception contexts are released before admission. Actual native live-child RSS threshold termination and focused container checks passed. The original full baseline identifier above records the reviewed checkpoint before the single local Story commit is amended.

## Spec Change Log

## Review Triage Log

| Finding | Verdict / route | Evidence |
|---|---|---|
| Blind 1: repeated caller cancellation | high / patch | `run_pdf` awaits unshielded `cancel_pdf` before joining; a second cancellation while its lock is held can detach owned work. Shield the existing cancellation/join sequence. |
| Blind 2: FIFO source open | high / patch | `copy_input` opens synchronously before fstat, so a trusted caller accidentally passing a FIFO can block controls. Reject special files before a nonblocking, revalidated open. |
| Blind 3: allocation rollback | medium / patch | Marker-write and rollback deletion failures prevent returning the allocated path, so SessionStore cannot retain/retry it. Register directory ownership before marker I/O. |
| Blind 4: malformed owner marker | medium / patch | Non-object JSON reaches `set(owner)`; malformed creation time can misclassify ownership. Validate the existing marker strictly. |
| Blind 5: transient startup deletion failure | high / patch | `start` catches deletion OSError and forgets the orphan. Retry previously verified orphan cleanup during maintenance. |
| Blind 6: parent identity startup race | high / patch | `main` captures getppid after imports; early reparenting can monitor the adopter. Reuse the fixed owned owner marker as expected launch identity. |
| Blind 7: saved set resume blocked | medium / patch | Heavy check precedes idempotent accepted/loading branches in Quiz/Flashcards. Check resumable state before new-work admission. |
| Blind 8: native Windows evidence | medium / defer, unverified | Native Windows execution is unavailable on this macOS host; implementation explicitly retains this acceptance gate. No code inspection is counted as execution. |
| Blind 9: fresh container evidence | medium / patch | Docker is available after sandbox escalation; focused rebuilt-image non-root/process/scratch/signal checks can be completed locally. |
| Blind 10: mandatory full 31-minute wall-clock run | false / reject | Canonical criteria require actual scheduling/crash/deadline evidence, not a mandatory 31-minute sleep. Actual 30-second sweep with real child/reaping/release plus controlled lease expiry directly tests that chain; full elapsed wait is explicitly not claimed. |
| Gap 1: worker operation denial untested | medium / patch | Pre-verified: deleting boundary installation leaves existing tests green. Add an actual worker-main operation-denial probe. |
| Gap 2: live-owner preservation untested | medium / patch | Pre-verified: existing startup test includes only a dead matching owner. Add a matching live owner and verify input preservation. |
| Edge 1: FIFO source open | high / patch | Same verified blocking open as Blind 2; group their identical root cause. |
| Edge 2: malformed marker startup crash | medium / patch | Same missing marker-shape validation as Blind 4; group their identical root cause. |
| Edge 3: partial deletion loses owner marker | high / patch | Recursive removal can unlink marker before input failure; restart then lacks ownership proof. Delete payload first and ownership marker last. |
| Root 17: exception-held raw copies | high / patch | Original exception tracebacks could retain decoded maps/chunks/tasks after cleanup. Rebind safe failures outside handlers and explicitly clear raw/task references; retained-failure regression passes for malformed map, oversized stdout and noisy stderr. |
| Edge 4: parent identity startup race | high / patch | Same getppid startup race as Blind 6; group their identical root cause. |

Patch groups are local corrections to demonstrated ownership/cancellation paths and missing regression checks; no student/API surface or approved intent changes. Existing accepted extraction/limits and scheduling tests must be preserved.

Patch verification: edited IPC/worker/session tests **55 passed** (including real 30-second lifetime/sweep); later affected IPC/jobs/session tests **54 passed, 1 unchanged timing test deselected**. Root regression run **140 passed, 1 sandbox bind failure**; only that blocked test reran with required access and **1 passed**. Native harness, rebuilt controlled container harness and actual native RSS threshold test passed. Final damaged-PDF/other-accepted-session/full-capacity test passed independently. No unresolved verified code finding remains; native Windows gate is deferred/unverified.

## Verification

Run targeted `uv run --locked pytest` on the four new PDF modules plus `backend/tests/test_sessions.py`, then the native harness. Run affected bootstrap/container-context/network checks where changed. Reuse passing evidence unless invalidated. Complete mandatory BMAD review. Record unavailable native Windows/container evidence without parity claims.
