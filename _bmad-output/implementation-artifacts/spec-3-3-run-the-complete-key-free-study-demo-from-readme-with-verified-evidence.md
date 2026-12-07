---
title: '3.3 — Complete saved-demo handoff and evidence'
type: 'feature'
created: '2026-12-07'
status: 'done'
baseline_commit: 'a6d30f6f33ec0ff681202e79a4cf06feee76cbc6'
route: 'dispatch'
story_key: '3-3-run-the-complete-key-free-study-demo-from-readme-with-verifi'
review_loop_iteration: 0
context:
  - '{project-root}/_bmad-output/implementation-artifacts/epic-3-context.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The working saved functions lack one current examiner handoff and complete real combined-journey evidence.

**Approach:** Correct README, extend existing integration checks and consolidate exact revisions/results/blocked requirements. All six canonical Story 3.3 blocks in `epics.md` remain binding.

## Boundaries & Constraints

**Always:** Catalogue approved PDF/snapshot and eight variants (13 files) with exact associations/permissions. Reuse validators and revision-checked source reviews. Preserve frozen coverage, correctness/support/joint thresholds, all locations and defect/retest history. Rendering/location never proves factual support.

Verify clean-source README setup/build/run/stop/restart without ignored dist; native without Docker and optional Docker share contracts/assets. Record actual choice/order/platform/image combinations. Public setup downloads are allowed. Preserve UI/settings/progress/source/failure/privacy boundaries.

Consolidate FR-42/FR-3/inherited requirements as implemented/tested/blocked. Human factual review, Windows, actual device/zoom/screen-reader and observed UJ-1 stay blocked without real evidence; prepare checks and owner/access/review/deletion conditions outside logs. Sprint review/Epic 3 stay open for manual review; gaps block complete-demo readiness.

**Never:** Add live/parsing/key/cost operations, synthetic final assets, fallback, QA framework/features/infrastructure or upload. No invented deadline/rubric verification, support/learning/live-quality claims or Epic 4 completion. One local Story commit with logs; no push.

## I/O & Edge-Case Matrix

| Scenario | Required outcome |
|---|---|
| Clean final source without dist; native/optional Docker; no key/dummy key | Documented setup/run/stop works locally; same eight variants; no provider/cost operation |
| Four fixed choices × both practice orders | Real Summary/source, full Quiz Confirm/wrong feedback/result/review/restart, all cards/reveal/source/end/restart, retained state/Home Continue/Cancel/confirmed ending |
| Missing/invalid/unpermitted asset or malformed reply/bad source/zero items | Fail affected scope safely; preserve Summary whole-result and Quiz/card whole-item rules; actual reduced counts; manual recovery only |
| Pending/stale/duplicate/expiry/wake/reload/restart/hostile text | Existing relevance/isolation/no-revival/inert-rendering/privacy rules hold; no extra content calls |
| Unchanged reviewed versions vs changed/failed cases | Reuse exact valid evidence; recheck affected cases; never silently reuse stale revisions |
| Unperformed human/platform/UJ-1/original-assignment checks | Explicit blocked item and next check; no PASS, readiness or epic-closure claim |

</frozen-after-approval>

## Code Map

- `README.md`: native setup exists; current-facing Docker prose wrongly says Summary-only/seven assets.
- `frontend/tests/flashcards.spec.ts`: eight real order/choice cases omit complete Quiz practice and UI-confirmed ending; reuse Quiz test oracles.
- `scripts/smoke_{bootstrap,sessions,containers}.py`, `docker_demo.py`: existing lifecycle/parity/safety helpers; no temporary-only handoff dependency.
- `demo/assets/`, `demo/review/`: approved manifests/assets and frozen original-source evidence. Existing per-story reports provide revision-bound results and explicit gaps.

## Tasks & Acceptance

**Execution:**

- [x] `README.md`: complete concise journey, accurate setup/assets/tested limits and acceptance link; retain dated history.
- [x] `frontend/tests/flashcards.spec.ts`: complete eight-cell matrix through Quiz/results/restart and UI ending; retain request-count/progress checks.
- [x] `scripts/smoke_sessions.py`: both request orders; reuse bootstrap/container/failure checks, fix only verified gaps.
- [x] `_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-07.md`: six-block handoff, catalogue/code/schema/config/image identities, cases/source reviews/retests and blocked human/UJ-1/assignment checks/conditions.
- [x] `_bmad-output/implementation-artifacts/story-3-3-test-results.json`: sanitized durable executed-case outcomes, separating reused evidence from new runs.
- [x] Spec/sprint and `.logs/camilla-halvorsen/`: accurate review status/manual follow-up; mandatory Build review then single commit.

**Acceptance Criteria:**

- Given delivered source, when following README and integrated checks, then automated scope has reproducible results for all matrix rows.
- Given missing real evidence, when handing off, then each required gap is explicitly blocked and complete-demo readiness remains unclaimed.

## Implementation Notes

- 2026-12-07: Camilla approved the specification and continued implementation. Leave changes uncommitted for parent Build review and the single Story commit including session log. Parent owns final log/status reconciliation.

## Spec Change Log

## Review Triage Log

| Finding | Verdict / route | Evidence and disposition |
|---|---|---|
| Blind 1: end response/invalidation | medium / patch | Matrix only counts the POST before finally sends a second ending. Add successful response and original handle-unavailable assertions before cleanup. |
| Blind 2: no-source-fetch oracle | medium / patch | Only three content POST counts are tracked. Track and reject source/non-control interaction requests to substantiate the handoff claim. |
| Blind 3: matching language/set oracle | medium / patch | Quiz oracles consume the returned DTO without independent selected-language identity assertions. Compare selected language/set and matching approved material. |
| Blind 4: Summary choice/source oracle | medium / patch | Source check proves visibility only; assert chosen language/detail and original filename/page/segments/highlights with existing snapshot/bundle data. |
| Blind 5: locked/result/review retention | false / reject | Existing full-suite flashcards test `synthetic Quiz locks/results/review position survive card completion and restart` explicitly covers these states; it ran in both final deliveries. Acceptance section 3 accurately claims real draft retention, while section 6 consolidates this distinct synthetic evidence. No claim that every real cell tests every locked/review state is made. |
| Blind 6: front on final return | low / patch | The final return only checks Card 1 substring. Add exact current prompt/Front and absent answer/source assertions. Existing earlier Home-return check remains. |
| Blind 7: retained global PORT | low / patch | main assigns PORT only for isolated mode, so repeated direct invocations retain a prior alternate port. Reset PORT per invocation with a direct assignment. |
| Blind 8: opaque case identity | medium / patch | Outcomes are sanitized hashes but input derivation is unspecified. Document reproducible hash/report format and explicitly identify the skip. |
| Blind 9: container reproduction | medium / patch | Handoff names helpers but lacks an executable free-port browser invocation. Add a copyable existing-helper command with guaranteed cleanup. |
| Blind 10: pending log/checklist | low / patch | Parent-owned final reconciliation is pending at handoff. Update actual results/status/log before single commit. |
| Edge 1: isolated configuration gap | medium / patch | Skipping verify_compose_service skips all check_configuration calls. Same root cause as Verification 1; check each guarded instance. |
| Verification 1: unexecuted hardening assertions | medium / patch | Pre-verified actual isolated containers never run check_configuration; mocked unit data cannot prove current capabilities/mount/process settings. Run existing checker and add isolated main-path regression. |
| Parent 2: fixture callback lint | low / patch | React lint treats a Playwright callback named use inside try/finally as a Hook. Rename the callback without changing teardown behavior; lint then passes. |
| Parent 1: timeout cleanup | medium / patch | Recorded initial selector timeout left handles until fresh-server restart, cascading capacity failures. Add bounded after-test cleanup outside the timed-out body while preserving existing idempotent ending. |

All three mandatory layers completed. Corrections use existing test/runtime-check surfaces and demonstrated states, without new app authority or infrastructure. No introduced finding is deferred; required human/platform/UJ-1 checks remain explicitly blocked.


## Verification

- `uv run --locked pytest backend/tests`
- `uv run --locked python scripts/check_contracts.py`
- `npm --prefix frontend run lint`
- `npm --prefix frontend run build`
- `npm --prefix frontend run test:e2e`
- `uv run --locked python scripts/smoke_sessions.py`
- `uv run --locked python scripts/docker_demo.py verify-context`
- `uv run --locked python scripts/smoke_containers.py`

Verify data CLIs, clean-source setup and built-native/container flows. Use owned free ports. Reuse valid evidence; retest affected paths. Never fabricate observation.

### Final parent audit — 2026-12-07

All tasks and six matrix rows verified against diff, actual checks and explicit blocked records. Mandatory three-layer review completed with fourteen individual verdicts; applicable patches complete, none newly deferred. Final 475 backend / 137 native browser / 31 container browser pass, with one expected built-mode HMR skip. All eight combined cases pass per delivery; remaining checks and revision audit pass. [Acceptance and limitations](epic-3-acceptance-2026-12-07.md). Spec done for implementation/review; sprint review and Epic 3 open for aggregate manual acceptance. Single local Story commit includes session log; no push.
