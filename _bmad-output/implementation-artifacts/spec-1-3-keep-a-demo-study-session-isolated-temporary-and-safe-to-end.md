---
title: '1.3 — Keep a demo study session isolated, temporary and safe to end'
type: 'feature'
created: '2026-12-03'
status: 'done'
route: 'dispatch'
story_key: '1-3-keep-a-demo-study-session-isolated-temporary-and-safe-to-end'
review_loop_iteration: 0
baseline_commit: '9034768a3a752b39976abc28992852bf7eb4bbd8'
context:
  - '{project-root}/_bmad-output/implementation-artifacts/epic-1-context.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Approved saved-data infrastructure has no session authority protecting ownership, expiry, publication or cleanup.

**Approach:** Add one FastAPI-owned in-memory session service, minimal typed control/saved-Summary operations and independent integration checks for later browser consumers.

## Boundaries & Constraints

**Always:** Preserve all six [canonical Story 1.3 acceptance blocks](../planning-artifacts/epics.md#story-13-keep-a-demo-study-session-isolated-temporary-and-safe-to-end), approved PRD/UX/architecture and 1.2 source validation. Use the exact approved PDF/snapshot/settings, fresh document-instance acknowledgement, opaque random session/attempt identities and explicit per-tab handles. RAM is the only session authority. Reuse valid existing evidence; one local implementation commit per story includes code/tests/docs/log.

**Never:** Provider/model/token/billing calls, costs, runtime upload/parser, persistence/history, absolute lifetime cutoffs, ending on blur, cookies/shared browser identity, extra API workers, UI/controller/design work, Quiz/cards or Docker. Never delete device originals/shared assets/cost state, auto-repair/retry/fallback, or weaken criteria. 1.1 Windows and 1.2 full human factual review remain unverified; technical integration is not final factual/demo acceptance.

## I/O & Edge-Case Matrix

| Scenario | Input/state | Expected behavior |
|---|---|---|
| Admission | Approved document, explicit nb/en and brief/detailed, acknowledgement | Fresh fixed session/document instance; reserve atomically. Third workspace fails while two are reserved/active/awaiting cleanup; no queue/eviction or changes to others. |
| Isolation | Two clients; missing choices/acknowledgement, wrong document, altered returned DTO | Separate opaque handles; safe typed failure or defensive copying; no ownership/choice/acknowledgement borrowing. |
| Lease | Server clock; access/heartbeat/new attempt at and around 30 minutes | Expiry checked first, exact boundary unavailable. Accepted client contacts renew; server work/client timestamps never renew. Unknown/expired handles cannot reconstruct. |
| Ending | Cancel versus confirmed/repeated/unknown end; delayed response | Cancel sends nothing. Confirmed end invalidates before task cancellation/reference release; idempotent safe outcome, no restoration. Cleanup slots remain occupied until actually released. |
| Cleanup/restart | Expiry, shutdown, delayed cancellation | 30-second sweep, five-second release target and deletion within 31 minutes while operating. Stop/join sweep/tasks on shutdown; restart restores nothing. |
| Publication | Fixed-choice candidate, current session/attempt | Reuse accept_summary; atomically swap content/sources/notices only after rechecking ownership, lease and current attempt. Failed validation preserves prior acceptance. |
| Stale work | Duplicate/older/wrong-session completion, end/expiry, navigation | Cannot publish/recreate. Navigation is absent from relevance logic. Retry needs fresh explicit intent; no automatic repeat. |
| Privacy/key independence | Invalid body/header, malformed sources, no key/dummy key | Safe typed outcomes and content-free logs/errors; no echoed input/IDs/private paths, external traffic or cost-file creation. |

</frozen-after-approval>

## Code Map

- `backend/app/main.py:create_app`: existing loopback boundary/health/static routes; no lifespan/store yet. Preserve serving/security headers.
- `backend/app/contracts.py:Contract`; `backend/app/summary_validation.py:accept_summary`: reuse strict DTO owner and whole-result acceptance. Nested lists need owned copies.
- `scripts/verify_demo_data.py`: authenticated single-buffer loading/pinned identities, but statuses only. Extract shared loader; keep CLI semantics.
- `scripts/export_contracts.py`, `frontend/src/api/client.ts`: existing generated-type pipeline and stateless typed health client.

## Tasks & Acceptance

- [x] `backend/app/contracts.py`, `scripts/export_contracts.py`, `frontend/src/api/{schema.json,types.ts}` — add bounded discriminated create/read/heartbeat/end/attempt outcomes before consumers. Lease fields use milliseconds of server-monotonic remaining duration as of response; heartbeat interval 60000ms. No client authority over time/settings/identity.
- [x] `backend/app/demo_assets.py`, `scripts/verify_demo_data.py` — extract authenticated local asset loading without script imports in runtime; parse/hash same bounded bytes, retain pinned PDF/snapshot, duplicate-key checks and four-status CLI. Return owned data; never substitute synthetic final assets or certify human review.
- [x] `backend/app/sessions.py` — sole lock-protected process store, injected monotonic clock/loader and owned task registry; reserve/admit up to two, clone boundary DTOs, issue random handles, check lease before contacts/publication, invalidate then cancel/release, guard current attempt and preserve prior material.
- [x] `backend/app/main.py` — lifespan owns store/sweep/shutdown; thin POST `/api/study/sessions`, GET `/api/study/session`, POST `/api/study/{heartbeat,end,summary}`. Explicit `X-Study-Session` handle on existing-session operations, no URL/body content completion endpoint. Read returns current accepted material/attempt state; Summary starts one explicit backend-owned load. Sanitize request-validation failures and retain origin boundary.
- [x] `frontend/src/api/client.ts` — stateless typed operations, explicit caller-held handles; no storage/controller/UI. Document later synchronous browser clearing on confirmed end and wake revalidation; heartbeat remains the later browser consumer's responsibility.
- [x] `backend/tests/test_sessions.py`, `backend/tests/fixtures/sessions/`, `scripts/smoke_sessions.py` — owned-clock/multi-client and delayed publication/release fixtures cover every matrix row, mutation boundaries, shutdown/restart, privacy and no-key/dummy-key network/cost invariance. Native loopback smoke verifies control flow/restart without a future UI or real-time 30-minute wait.
- [x] `README.md`, `_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md` — commands, lease/client contract, actual evidence/limits; update sprint/log with one story commit. No new Windows/human-review PASS.

**Acceptance Criteria:**
- Given the existing bootstrap/data foundation, when independent service/native checks run, then all six canonical Story 1.3 blocks and every matrix row pass without later UI/parser/provider features; unverifiable criteria stay explicitly open.

## Implementation Notes

- Implemented a lifespan-owned SessionStore, authenticated shared loader, explicit-handle API/client and owned-clock/native tests. Remaining lease is server-monotonic milliseconds; POST controls require an empty JSON object.
- Exact expiry compares monotonic deadlines after a development test exposed subtraction rounding. Published/returned model trees are owned copies; accepted results still use 1.2's validator.
- Final post-review evidence: 180 backend tests (50 session cases), contracts, four-variant verifier, lint/build and native no-key/dummy-key smoke all pass. Parent audit reused valid initial outputs, then reran the required full verification once after the review patches; see [verification](story-1-3-verification-2026-12-03.md).

## Spec Change Log

## Review Triage Log

| Finding | Verdict / route | Verification and disposition |
| --- | --- | --- |
| Blind 1 | low / reject | Fixed default reads/validation are synchronous under the owner lock; current approved artifacts are small/bounded and native responsiveness passes. An injected blocking callback/slow-disk fault is outside observed evidence, already disclosed. Executor/reservation redesign adds complexity for an unlikely current case; no hard slow-storage guarantee is claimed. |
| Blind 2 | medium / patch | Default saved_candidate reloads a fresh manifest instead of the admitted document; coordinated on-disk candidate/manifest edits can change the authenticated variant for an existing session. Bind default authentication to the owned admitted manifest and regress admission-to-load changes. |
| Blind 3 | medium / patch | With the supported cancellation-delayed adapter, repeated starts accumulate tasks because no unreleased-attempt bound exists. Reject further starts while the bounded superseded work is unreleased; preserve current state/no hidden retry. |
| Blind 4 | medium / patch | New JSON POST paths buffer arbitrary body bytes before field validation; DTO bounds do not limit this receiving allocation. Bound control-body bytes before parsing, including chunked bodies, using the existing safe failure contract. |
| Blind 5 | low / reject | The helper checks the envelope, not every nested field; a mocked malformed success can bypass its cast. Actual same-origin producers use complete FastAPI response models and no current caller receives such malformed success. Full duplicate/nested runtime validation adds guards/complexity for an unlikely current condition; generated typing is not advertised as runtime validation. |
| Blind 6 | medium / patch | Defaulted discriminators become optional in the exported validation-mode TS schemas, weakening the new discriminated wire types before consumers. Export required serialized output fields while preserving internal constructor defaults; regenerate and test discriminators/lease fields. |
| Blind 7 | medium / patch | Malformed UTF-8 study JSON reaches the generic HTTPException handler and yields an untyped 400. Map study parsing/HTTP failures to the existing safe SessionFailure and test the concrete input. |
| Blind 8 | low / patch | Early middleware error responses bypass common no-store/security headers. No private body leak was shown, but centralizing existing header decoration is a direct correction and covers the new study-error path. |
| Blind 9 | medium / patch | Existing operating-sweep/reference tests expire completed work; delayed ending tests do not prove unattended expiry of actively retained material. Add active-adapter orphan expiry/release/capacity evidence using owned time and measured release. |
| Blind 10 | low / patch | The log still records its earlier planning state without the current approval/implementation result. Append the actual result and replace stale open items before the single story commit; no product defect is claimed. |
| Edge 1 | medium / patch | Same cancellation-delayed task accumulation verified in Blind 3; share the unreleased-attempt bound and regress repeated starts. |
| Edge 2 | low / reject | Same envelope-only client assumption as Blind 5. Complete backend response models prevent the alleged missing-field success on current supported paths; full nested runtime validation is not a separate schema authority in this increment. |
| Verification 1 | medium / patch | Pre-verified: clearing summary inside _reject still passes 170 tests. Add successful acceptance followed by loader exception; assert exact full bundle preservation and rejected current attempt. |
| Verification 2 | medium / patch | Pre-verified: removing _reject's attempt-ID guard still passes 170 tests. Add a superseded loader that fails while the replacement is loading; prove current ID/state survives and can publish. |

## Final Review Result

All 14 findings were individually triaged. Eleven patch rows (including the shared
Blind 3/Edge 1 root cause) are resolved; three low-risk rows are rejected under
the workflow rules. No intent/spec loopback or deferred-work entry was needed.
Default loads use the admitted manifest; at most two unreleased attempts are owned
per workspace; study bodies are capped at 4096 bytes before JSON parsing; malformed
and early failures retain safe typed bodies/common headers; serialized response
fields are required in generated types. Ten added regression cases cover these
boundaries, retained-material orphan cleanup and both loader-exception gaps.
The session log's planning state is superseded by the actual approval/result.
Final full verification and native smoke pass; approved intent SHA is unchanged.
At the implementation handoff sprint status was `review`, not final user/factual acceptance.

## Owner acceptance — 4 December 2026

Camilla approved the combined Epic 1 implementation and reported successful manual
session ending on macOS. All six independent service acceptance blocks have passing
evidence and mandatory review is complete, so sprint Story 1.3 is now `done`.
The existing owned-clock expiry/cleanup evidence is explicitly permitted by the
canonical criteria; no real 31-minute wait or future browser check is added as a
service gate. No tests were repeated and no approved intent or criterion changed.
The separate Windows, full human factual-review and UI accessibility gaps remain
open in their owning stories; see [the combined review](epic-1-review-2026-12-04.md).

## Verification

- `uv run --locked pytest backend/tests` — affected service/contract/loader and bootstrap regressions.
- `uv run --locked python scripts/check_contracts.py`; `npm --prefix frontend run lint`; `npm --prefix frontend run build` — canonical agreement/client compatibility.
- `uv run --locked python scripts/verify_demo_data.py`; `uv run --locked python scripts/smoke_sessions.py` — unchanged four assets and native lifecycle; owned clocks prove expiry/cleanup without long sleeps.
- Record denied external network/dummy-key parity, unchanged protected files, stale/duplicate isolation and actual task/reference release.
