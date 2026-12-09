---
title: '4.4 — Durable project spending and pending reservations'
type: 'feature'
created: '2026-12-09'
status: 'done'
baseline_commit: '82822623242aa6947e75763e78d23d64b1012483'
route: 'dispatch'
story_key: '4-4-preserve-project-spending-and-pending-reservations-across-re'
review_loop_iteration: 0
context:
  - '{project-root}/_bmad-output/implementation-artifacts/epic-4-context.md'
  - '{project-root}/_bmad-output/planning-artifacts/epics-drafts/story-4-4.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Project charges/reservations currently have no durable accounting authority.

**Approach:** Add parent-owned numeric accounting, durable ownership/updates and isolated evidence. All seven canonical Story 4.4 acceptance blocks apply unchanged.

## Boundaries & Constraints

**Always:** Parent alone owns `.local/ai-study-buddy-costs/budget.json`: known charges, held amounts and necessary schema metadata only. Validate schema/version/finite amounts, round upward; verified operator setup/reconciliation only, never implicit zero.

One live owner serializes admission and atomic write/replace/flush. Reserve before permission; block on missing/corrupt/unreadable/unwritable state, lock conflict/loss or uncertain durability. Keep costs independent of sessions and saved playback.

Preserve US$5 project allowance, conditional US$0.35 seed, 8192 output ceiling and adopted rate bounds. Later integration verifies full charge/context bounds, all pricing dimensions, provider lifetime cap and transfer/spending authority. No automatic increase/reset.

Record actual charges regardless of study outcome. Release only reconciled unused holds; prevent duplicate/mismatched/old-callback settlement. Above-reserve/allowance charges remain truthful and block admission. Unknown amounts survive; unresolved restart correlation pauses admission until verified reconciliation, never equal-amount guessing or known-spend reduction.

Ignore/exclude all sidecars before Docker transfer. Future native/container runs share one persistent DIRECTORY outside images. Verify platforms separately.

**Never:** Content, filenames, study/session/user/provider identities, timestamps, fingerprints or credentials in numeric data/sidecars. No session/source/provider imports, browser/worker authority, content logs, financial UI, provider calls, real ledger/account/key/limit setup, purchase or push. Numeric temporary fixtures only; one local commit with logs, grouped manual Epic review.

## I/O & Edge-Case Matrix

| Given input/state | When | Then |
|---|---|---|
| Verified state and complete numeric bound | Reserve at/beyond US$5 | Durable hold within limit; otherwise safe rejection |
| Multiple arrivals/owners | Concurrent admission/update | No double allowance; conflicting/lost owner blocked |
| Missing/corrupt/version/permission/flush/replace fault | Open/update/crash/restart | No zero/reset or unreserved permission; old or full next state |
| Valid/failed/stale/ended study outcome | Numeric actual settlement | Charge retained; only verified unused hold released, duplicate idempotent |
| Unknown charge, interrupted call or lost correlation | Retry/restart/reconcile | Holds survive; unsupported release blocked; verified recovery only |
| Above-reserve/allowance actual charge | Settle | Truthful charge and blocked further admission |
| Fractional/zero/negative/nonfinite/malformed/sensitive fields | Validate | Exact conservative arithmetic or explicit rejection |
| Saved demo and delivery | Start/build/recreate numeric fixture container | No cost access for demo; ignored sidecars and persistent directory proven separately |

</frozen-after-approval>

## Code Map

- `backend/app/{main,sessions}.py`: existing single authority/saved lifecycle; default startup/health/playback must not import/open a ledger.
- `backend/app/contracts.py`: no financial API/browser additions.
- `.gitignore`: whole `/.local/` already excluded. `.dockerignore`, `deployment/context-files.json`, `scripts/docker_demo.py`: exact hash-bound staged context; add numeric sidecar sentinels.
- `backend/tests/test_{demo,quiz,flashcard}_data.py`, `test_sessions.py`, `test_bootstrap.py`: reuse no-cost/no-key preservation checks.
- `README.md`: operator instructions; no current accounting module.

## Tasks & Acceptance

- [x] `backend/app/budget.py`: numeric schema/service/outcomes, fixed constants, explicit setup/reconciliation, exclusive ownership, conservative admission, transient settlement authority and durable updates.
- [x] `backend/tests/test_budget.py`: all matrix rows, exact arithmetic/schema/sensitive fields, concurrent arrivals, duplicate/delayed events, unknown restart and above-reserve charges.
- [x] `backend/tests/test_budget_storage.py`: actual subprocess ownership/crash/restart plus disk/flush/replace/permission faults; old/full-next state and no unreserved permission; numeric-only sidecars.
- [x] `scripts/verify_budget_container.py`, `.dockerignore`, `deployment/context-files.json`, `scripts/docker_demo.py`, `backend/tests/test_container_context.py`: owned numeric directory recreation/lock conflict and complete runtime-storage exclusion; no real mount.
- [x] `README.md`, dated evidence, sprint/spec/session log: verified operator setup/reconciliation, blocked recovery, persistent directory and remaining gates; mandatory review and one commit.

**Acceptance:** Given numeric fixtures, when checks run, then canonical obligations pass or unavailable evidence stays explicitly unverified. Given absent/unavailable accounting, when saved study flows run, then normal accepted material remains usable without ledger access.

## Design Notes

Use integer nanodollars (1 USD = 1,000,000,000 units); exact decimal USD conversion rounds upward, never float. Store only version, known amount and ordered held amounts. Owner-local capabilities retain no study objects or restart authority. Uncertain durability fails closed; numeric input verifies no account evidence.

## Implementation Notes

Version-1 amounts-only ledger uses nanodollars and exact upward conversion.
Atomic empty-directory ownership supplements POSIX flock: an owned fixture proved
native flock alone does not block a Linux container. Crash leaves the marker;
operator recovery requires verified shutdown of all runtimes. No PID/time metadata.
Pending state is promoted durably before reconciliation can consume it. Forked
children cannot remove the parent's claim. Windows fails closed as unverified.
No default application import, study dependency or financial UI was introduced.
91 budget/storage checks and affected provider-free regressions passed. Mounted
native/container conflict, crash recovery and recreation fixture checks passed.
Every matrix row is covered by the numeric/storage suite or mounted harness.
Final mandatory review completed; 92 consolidated checks and the rebuilt mounted
probe pass. No new deferred finding. Session log is included in the single local
Story commit; Windows and collective owner acceptance remain open. See
[final verification](story-4-4-verification-2026-12-09.md).

## Spec Change Log

## Review Triage Log

All three layers reported before triage. Individual verdicts precede grouping;
all verified corrections preserve the public contract and frozen intent.

| ID | Layer | Verdict | Evidence and route |
|---|---|---|---|
| B1 | Blind | medium | `exists()` treats a dangling canonical symlink as absent. Root reproduced verified setup replacing it. Patch path-entry validation and preservation regression. |
| B2 | Blind | high | Absolute path writes can leave the validated directory while fsync uses its old descriptor. Root renamed/replaced the directory at next-file open: permission returned while the original ledger had no hold. Patch descriptor-relative operations and final ownership checks. |
| B3 | Blind | low | `usd('1e100')` passes conversion limits but its result fails the shared 332-bit amount contract. Direct correction: validate conversion output with the same contract and document limits. Patch. |
| B4 | Blind | medium | `_completed` holds every successful capability strongly, so repeated zero-charge releases grow memory without spending down the allowance. Patch caller-lifetime weak completion bookkeeping; preserve duplicate handling for live capabilities. |
| B5 | Blind | low | Dictionary lookup on `[]`/`{}` capabilities raises raw TypeError before the intended safe authority rejection. Direct validation correction plus malformed-input regression. Patch. |
| B6 | Blind | low | Existing positive controls cover normal setup/final state, but the native conflict probe lacks an uncontended acquisition of the identical held-state fixture. Add that narrow control after verified stopped-owner recovery. Patch the evidence gap, without claiming a current accounting failure. |
| B7 | Blind | low | Host platform is hardcoded and image process architecture is not checked, so reuse could mislabel evidence. Existing local_engine verifies the engine but not the Python process. Patch actual host reporting and child platform assertion. |
| B8 | Blind | low | Dated evidence still says75 and delegates pending checks while later focused output is77. Root will record final executed counts, commands and mounted/image results as the operational documentation patch. No frozen/spec requirement change. |
| E1 | Edge | high | Same reproduced directory replacement defect as B2; group for descriptor-relative writes and ownership validation. Patch. |
| E2 | Edge | high | Root replaced the fsynced next inode just before replacement with the old numeric state. Permission returned with canonical held[]. This is separate from directory substitution: verify the written inode and exact installed state before acknowledgement. Patch. |
| V1 | Verification | medium | Pre-verified gap: above-allowance test masks the required above-reserve pause. Add an over-reserve charge with enough remaining allowance to expose removal of `_paused`. Patch test. |
| V2 | Verification | medium | Pre-verified gap: tests settle the later reservation first, never exercising capability-index remapping after removing an earlier hold. Test both completion orders and totals. Patch test. |

B2/E1 share one directory-authority root. E2 has a separate temporary-file identity
root. All survivors route to internal mechanical patches or targeted verification;
no new public surface, unsupported state, intent gap or new deferred finding.

Patch outcome: all 12 findings corrected without public schema or frozen-intent
changes. Final verification: 92 tests passed (0.71s), exact61-file context/hashes,
final mounted Darwin/arm64 and Linux/arm64 probe passed. The matrix maps to
`test_budget.py`, `test_budget_storage.py`, the runtime-exclusion case and
`verify_budget_container.py`; every covering check ran and passed, none skipped.

## Verification

Run numeric/storage/fault and affected no-ledger/context tests; owned native subprocess and mounted-container persistence checks. Reuse unaffected tests. Record unavailable Windows/provider evidence; no PDF processing.
