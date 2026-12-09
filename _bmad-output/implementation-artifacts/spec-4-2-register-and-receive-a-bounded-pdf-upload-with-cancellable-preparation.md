---
title: '4.2 — Registered bounded PDF upload and preparation'
type: 'feature'
created: '2026-12-09'
status: 'done'
baseline_commit: '23118118243fcb0332acf6bf38d763e7fcbb4148'
route: 'dispatch'
story_key: '4-2-register-and-receive-a-bounded-pdf-upload-with-cancellable-p'
review_loop_iteration: 0
context:
  - '{project-root}/_bmad-output/implementation-artifacts/epic-4-context.md'
  - '{project-root}/_bmad-output/planning-artifacts/epics-drafts/story-4-2.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Own-PDF receipt lacks registered transport ownership, bounded streaming and cancellable preparation/status.

**Approach:** Extend the existing session authority and 4.1 supervisor with internal local registration/upload/status/cancellation endpoints and a synthetic harness. All seven canonical Story 4.2 acceptance blocks remain binding unchanged.

## Boundaries & Constraints

**Always:** All seven canonical blocks apply unchanged. Contracts/types precede consumers. Reserve the shared slot/workspace before bytes; retain through actual release. Two workspaces maximum including cleanup. Freeze document identity/settings/acknowledgement; retry only the same source/choices. No replacement body after completion/acceptance; changes require New session.

Stream into owned scratch before framework spooling, inclusive 10 MiB; bound metadata separately. Admission starts the total 30-second upload clock including pre-body delay. Complete receipt immediately hands the same copy/reservation to one parent task and the 4.1 child, with its distinct 30-second clock/all bounds. Accepted-request teardown must not cancel preparation.

Status exposes actual phases/safe metadata only; polling starts nothing and checks expiry before renewal. Private bounded candidates clear on invalidation. Preserve 4.1 cleanup protections and unrelated accepted state. Record unavailable platform evidence. One local Story commit includes logs; no push. Group manual Epic review.

**Never:** Multipart/UploadFile spooling, client path/filename authority, queue/automatic retry/truncation, raw-data logs, private/final-demo selection, browser/student actions, SourceReady/source-policy/model/cost access or demo fallback. Preserve saved playback.

## I/O & Edge-Case Matrix

| State/input | Required behavior |
|---|---|
| Valid registration and streamed PDF | One owned copy/task/reservation; immediate extraction, private candidate after cleanup |
| Exact/over limit, absent/false length, chunked or incomplete body | Count actual bytes; preserve allowance; reject invalid/excess/incomplete input whole |
| Slow/pre-body/disconnected upload | Admission-based timeout/invalidation, release owned resources before capacity |
| Duplicate/stale/cross-session ID, full/busy, changed choices/source/acknowledgement | Reject before uncontrolled receipt; preserve existing state |
| Status polling or completed request teardown | No repeated work/raw text/AI; parent task remains authoritative |
| Cancel/end/expiry/worker failure/restart/late callback | No revival; owned cleanup/reaping, other accepted content preserved |

</frozen-after-approval>

## Code Map

- `backend/app/main.py`: existing 4096-byte study-body buffer; exempt only exact streaming route, authenticate before reading, preserve security headers/origin checks.
- `backend/app/sessions.py`: reuse sole authority, heavy/pending ownership, clocks and shielded cleanup; keep own-PDF state distinct from demo views.
- `backend/app/pdf_{jobs,scratch,ipc}.py`: existing fixed-path supervisor/cleanup; hand off owned input without another copy/reservation.
- `scripts/export_contracts.py`: canonical schema plus existing frontend generator; no browser integration.

## Tasks & Acceptance

- [x] `backend/app/contracts.py`: strict registration/control/phase/error outcomes and units; export/generate `frontend/src/api/{schema.json,types.ts}` before consumers.
- [x] `backend/app/preparation.py`, `backend/app/sessions.py`: owned streaming/task/candidate lifecycle under existing authority and clocks; no second store.
- [x] `backend/app/main.py`: bounded registration, raw upload, read-only status and cancellation routes; reject stale identity before body reading.
- [x] `backend/app/pdf_scratch.py`, existing supervisor handoff: consume the already-owned input safely without duplicate copies or premature release.
- [x] `backend/tests/test_preparation_{contracts,transport,sessions}.py`: matrix, real ASGI/HTTP streaming, handle teardown, clocks, responsive controls and lifecycle; affected 4.1 regressions.
- [x] `scripts/verify_pdf_upload.py`, fixture permission README: fixed synthetic API/harness flow and native/available container lifecycle checks.
- [x] `.dockerignore`, `deployment/context-files.json`, contract/container checks: reviewed runtime allowlist/hashes, type coherence and delivery.
- [x] `README.md`, dated Story verification, sprint status, this spec and session log: concise evidence/blockers and one local commit.

**Acceptance Criteria:** Given owned fixtures, when the matrix executes, then canonical blocks pass or unavailable platform evidence remains unverified; extraction proves no source/model quality.

## Implementation Notes

Completed strict contracts/types before consumers, exact-route raw streaming, SHA-bound fixed-source retry, same-copy supervisor handoff and private candidate lifecycle under the existing authority. Controls stay responsive across cooperative 64 KiB write/hash units. Parent/task identity, conditional cancellation and candidate/completion publication are atomic; callbacks cannot revive or invalidate another attempt. Verified startup orphans count toward existing capacity until actual deletion. A one-second Uvicorn drain preserves bounded shutdown during incomplete receipt. Saved playback and all provider/cost/source-policy boundaries remain unchanged.

Final checks: **271 passed, 1 unchanged timing test deselected in 12.01s**; contract coherence passed. Earlier affected tests include the unchanged actual 30-second supervisor/sweep. Controlled 59-file image build and focused non-root linux/arm64 real-HTTP receipt/detached-child/crash-restart checks passed. Full triage fixes are verified; no unresolved code finding remains. Native Windows execution stays unverified; sprint review and collective Epic manual review remain open. Detailed evidence: [verification](story-4-2-verification-2026-12-09.md).

## Spec Change Log

## Review Triage Log

| Finding | Verdict / route | Evidence |
|---|---|---|
| Blind 1: conditional request cancellation race | high / patch | Receipt-state check and cancel_pdf use separate lock acquisitions; pending handoff can occur between them. Make that existing conditional transition atomic. |
| Blind 2: done callback after reaping | high / patch | _reap can remove a cancelled parent before its callback runs, defeating the task-identity terminal-state check. Preserve current preparation identity while recording cancellation even if the completed mapping was reaped. |
| Blind 3: unbounded per-frame write/hash work | medium / patch | A complete coalesced ASGI frame is synchronously written/hashed before yielding. Process bounded cooperative units and test active receipt responsiveness; do not claim interruptible kernel I/O. |
| Blind 4: native HTTP size boundaries | medium / patch | Direct store tests cover 10 MiB, but native HTTP only tiny fixtures; add exact/over-limit native streaming cases. |
| Blind 5: native HTTP framing failures | medium / patch | Synthetic receive tests cannot establish actual parser truncation/extra-byte behavior. Test real truncated/framed requests and no unregistered second admission. |
| Blind 6: controls during active byte progress | medium / patch | Current control test stalls before bytes rather than exercising active progress. Verify partial counts and concurrent heartbeat/status/cancel/end with bounded latency. |
| Blind 7: uploaded parent-loss/restart | medium / patch | Restart test only registers; new upload-created raw/candidate ownership needs crash/restart evidence with stale rejection and cleanup recovery. |
| Blind 8: upload-specific deletion failure | medium / patch | _release_upload is a new release path; demonstrate failed deletion retains reservations/workspace and retry actually releases them. |
| Blind 9: contradictory terminal DTOs | medium / patch | PreparationStatus permits failed/no-code and complete/no-pageCount. Validate coherent terminal projection and publish candidate/completion atomically. |
| Blind 10: pending final bookkeeping/container | medium / patch | Deliverables are intentionally pending root's coordinated review/build. Complete them before final commit; leave native Windows explicitly unverified. |
| Gap 1: exact error reasons unverified | medium / patch | Pre-verified: receipt matrix checks only failure, so source-mismatch could regress to worker unnoticed. Assert returned and polled terminal codes per case. |
| Gap 2: byte metadata unverified | medium / patch | Pre-verified: a no-op progress callback leaves tests green. Assert known partial count and exact complete body bytes. |

| Root 13: pending startup orphan admission | high / patch | Verified old raw directories were omitted from capacity/heavy admission. Count them without duplicating current pending work; injected one/two-orphan failure/retry tests pass. |
| Root 14: stale final status handoff | medium / patch | Recheck requested attempt after the second lock acquisition; a manual retry cannot return another attempt's status. |
| Root 15: repeated request cancellation | high / patch | Shield the complete receipt-cancellation/join sequence, including lock acquisition; held-lock repeated-cancel regression passes. |
| Root 16: abandoned workspace capacity | high / patch | Expiring only the heavy slot retained empty workspaces for the lease. Protocol pre-body expiry now invalidates/releases unused workspaces; re-admission regression passes. |
| Root 17: huge decimal length | medium / patch | Bound decimal length before conversion so large numeric metadata cannot cause a generic error while retaining registration. Exact typed matrix passes. |
| Root 18: pending receipt delays server stop | high / patch | Pinned default Uvicorn drain reproduced 30.02 seconds. One-second configured drain plus native/container stop tests releases receipt/child resources within five seconds. |
| Root 19: middleware error contract drift | medium / patch | Preparation middleware/validation failures used the saved-session envelope outside new unions. Advertised preparation failures now cover these paths; schema-level transport tests pass. |

Edge-case layer returned no findings. Patch groups preserve the approved transport and authority; all changes are local corrections or necessary evidence for demonstrated states, with no new student/API actions.

## Design Notes

Use raw PDF PUT after bounded JSON registration. Verify registered SHA-256 against complete bytes to bind retry input. Digest is integrity, never ownership/permission; opaque server identities authorize operations. No filename/path is needed.

## Verification

Run targeted preparation/affected PDF/session/bootstrap tests, contract checks and one frontend build. Run synthetic native HTTP and focused local container checks. Reuse unaffected 4.1 evidence. Complete mandatory BMAD review; record native Windows gaps.
