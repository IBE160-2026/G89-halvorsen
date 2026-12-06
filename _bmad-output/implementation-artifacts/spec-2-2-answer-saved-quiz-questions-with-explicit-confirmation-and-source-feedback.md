---
title: '2.2 — Answer saved Quiz questions with confirmation and sources'
type: 'feature'
created: '2026-12-05'
status: 'done'
route: 'dispatch'
story_key: '2-2-answer-saved-quiz-questions-with-explicit-confirmation-and-s'
review_loop_iteration: 0
baseline_commit: 'a65b7b7e305c5291e6bf541f380cbe3547e4b2d6'
context:
  - '{project-root}/_bmad-output/implementation-artifacts/epic-2-context.md'
  - '{project-root}/_bmad-output/planning-artifacts/epics-drafts/story-2-2.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Reviewed Quiz data exists, but students cannot request, answer or resume it.

**Approach:** Extend the existing session service/controller and selected UI with one explicit saved request, editable selection, one-time confirmation, feedback, original sources and retained navigation.

## Boundaries & Constraints

**Always:** Preserve all seven canonical Story 2.2 blocks. Reuse Story 2.1 assets/contracts/acceptance without content changes. Enable Quiz after accepted Summary. Top navigation, Summary entry and Home Continue share one attempt; Continue targets the last learning tab, initially Summary. Navigation never requests content. The fixed language selects the set independently of Summary detail.

Keep one backend authority and React controller. Function-owned tasks/results cannot cancel unrelated work. Deduplicate admission/publication; revalidate raw candidate structure/sources before atomic publication, never trust a previously constructed accepted DTO. Guard every mutation with session/function-result/practice identity, membership and lease validity. Preserve accepted objects, drafts, locked answers and position across navigation/control reads/failure/manual recovery. Background publication never navigates. Ending clears synchronously before backend disposal; Cancel preserves everything. Wake/expiry/reload/stale responses retain existing safeguards.

Before confirmation expose no correctness, explanation or answer-revealing controls. Confirm requires selection and locks once. Show English-labelled outcomes; incorrect feedback reveals the correct option and reviewed study-language explanation. Source inspection uses attached original segments, separate contributions, current locked-question ownership and actual-trigger focus/scroll restoration. Next requires feedback; earlier locked questions remain reviewable. Last feedback stays at actual N/N with working navigation.

**Never:** Add results/scoring/restart/history, Flashcards, external generation/calls/cost access, fallback/refill/automatic retry, competing stores or editable session choices. Distinguish installation errors from transient manual retry. Preserve inert text, approved Quiz styling, 320px reflow, mobile centring, keyboard/status/focus/contrast/touch/reduced-motion requirements. One local Story commit includes logs; no push. Aggregate manual Epic 2 acceptance and existing evidence gaps remain pending.

## I/O & Edge-Case Matrix

| Scenario | Required result |
|---|---|
| First visit/request, repeated clicks | No load on navigation; one explicit admission, truthful saved status, matching nonempty set |
| Draft/Confirm/repeated Confirm | Editable draft without leaks; neutral disabled Confirm until selection; exactly one immutable answer/feedback |
| Next/Previous/Home/Summary/Continue | Actual count, retained draft/locks/position, shared attempt; last feedback without result controls |
| Missing/malformed/bad sources/zero/reduced | Whole-shape then whole-question filtering; safe failure or real reduced count; preserve valid state |
| Multiple sources/Close/Escape | Original separate passages; no fetch; same locked question and actual trigger restored |
| Cancel/end/expiry/wake/reload/stale response | Preserve on Cancel; clear or withhold when required; no revival, duplicate work or forced navigation |
| Languages/details/native/container/long or hostile text | Same reviewed material and inert behaviour; accessible selected design across delivery paths |

</frozen-after-approval>

## Code Map

- `backend/app/sessions.py`: extend locked workspace and function ownership; current `start_summary` cancels all tasks. Reuse ending/lease/deep-copy safeguards.
- `backend/app/{contracts,main,quiz_assets}.py`: extend session Quiz fields/start outcome/text-free endpoint; share bounded raw loading with existing acceptance before publication.
- `frontend/src/study/useStudySession.ts`: extend view, last-learning/practice state, guards and discriminated source ownership. Current Summary IDs repeat across sessions; use opaque attempt association plus accepted-object membership.
- `frontend/src/{App.tsx,App.css,api/client.ts}`, components: generalize Summary-only routing/status/confirmation/focus without resetting retained state. `SourcePanel.tsx` already renders original segments without fetching.

## Tasks & Acceptance

- [x] `backend/app/{contracts,sessions,main,quiz_assets}.py`, `scripts/export_contracts.py`, `frontend/src/api/{schema.json,types.ts,client.ts,validate.ts}` — implement guarded canonical request/result boundary; generate types before consumers.
- [x] `frontend/src/study/useStudySession.ts`, `frontend/src/components/{Quiz,Summary,Home,StudyStatus,SourcePanel}.tsx`, `frontend/src/{App.tsx,App.css}` — implement complete question loop, resumption, source ownership and selected accessible UI.
- [x] `.dockerignore`, `Dockerfile`, `deployment/context-files.json`, container tests — include Quiz modules/assets/component in exact context; maintain native and optional-container parity.
- [x] `backend/tests/test_{bootstrap,sessions,quiz_sessions,quiz_data,quiz_validation,container_context}.py`, `frontend/tests/{quiz,study-session,source-panel}.spec.ts`, `scripts/smoke_{sessions,containers}.py` — cover every matrix row, guarded publication, hostile/malformed/stale cases and real journeys; label owned fixtures.
- [x] `README.md`, Story verification/sanitized results, sprint/spec and `.logs/camilla-halvorsen/` — trace seven blocks, observed automated/visual evidence, manual limitations and final single commit.

**Acceptance Criteria:**
- Given an accepted active session, when the saved question loop is exercised, then all seven canonical blocks have implementation/test evidence and aggregate human acceptance remains explicitly pending.
- Given existing Summary/source/session behaviour, when Quiz is introduced, then relevant regressions and native/container journeys pass without weakening earlier criteria.

## Implementation Notes

- 2026-12-05: Camilla explicitly approved this concrete specification and continuation. Preserve the frozen block verbatim. Existing dirty spec/log/issues files belong to this approved Story preparation. The parent Build agent owns final review, log reconciliation and the single local Story commit; leave implementation changes uncommitted for handoff. No push. Human Epic 2 acceptance remains pending.
- Use the existing writable offline cache with `UV_CACHE_DIR=/private/tmp/bmad-architecture-uv-cache`; locked dependencies are installed. Preserve full per-case evidence in JUnit/Playwright reports for parent matrix audit and sanitize durable results. Tests may start owned local loopback processes; no provider/model/billing calls. Record actual native/container/browser evidence and preserve all other user sessions/processes. The pre-existing saved-file check/open race is already tracked in deferred-work.md; do not silently mark it fixed or broaden this Story to redesign that reader.
- Keep Norwegian conversation and English technical/product documents as previously chosen. The approved canonical Story2.2 and cached Epic2 context are both listed above; use existing selected design tokens, not a new design round.

## Spec Change Log

- 2026-12-06: Parent audit completed every implementation task and frozen matrix row against the actual diff and executed passing backend/browser/native/container evidence. See the durable verification report for the test mapping. Frozen approval fingerprint remains unchanged. Mandatory review follows.

## Review Triage Log

All three layers were launched context-free before any findings were handled. Each finding received a separate verdict before grouping. All surviving corrections are direct, local patches with no new public surface; no intent or specification change is needed.

| Finding | Verdict | Evidence and route |
| --- | --- | --- |
| Blind 1 — confirmation focus | medium | Confirm unmounts and radios disable without a successor focus target in Quiz.tsx. Keyboard activation can lose its useful destination. Patch: focus the existing feedback region and verify keyboard confirmation. |
| Blind 2 — recovery focus | medium | validate calls focusView only for Summary, while a successful Quiz recovery removes the focused recovery button. Patch: focus the existing Quiz heading after restoration. |
| Blind 3 — aggregate source bound | medium | Generated field bounds omit the model-level 240,000-character source invariant; acceptedQuiz checks membership but not the aggregate. A schema-valid oversized fixture demonstrates the missing boundary. Patch: enforce the same aggregate before practice acceptance. |
| Blind 4 — blank prompt/explanation | medium | Backend custom nonblank validation is absent from generated schema and the consumer; whitespace-only strings meet length bounds. Patch: reject blank prompt/explanation/options at the existing acceptance boundary. |
| Blind 5 — unexpected acceptance error | medium | publish_quiz's broad except classifies even an injected operational RuntimeError as saved-invalid, so the outer operation-failed handler cannot run. Patch: catch expected validation failures only; let the existing outer handler classify unexpected errors. |
| Blind 6 — polling/timeout regressions | low | Quiz owns its own 20-read loop and 10-second request timeout. Summary tests do not execute that new loop. Patch: add controlled-clock cases for truthful stopping, retained Summary and explicit deduplicated recovery. |
| Blind 7 — expiry during acceptance regression | low | publish_quiz rechecks _live after both acceptance outcomes, but the tests advance the clock only before publication. Patch: advance the injected clock during successful/rejected acceptance and assert no publication/renewal. |
| Blind 8 — two pending functions ending regression | low | After accepted Summary, start_summary can own a replacement task while Quiz owns another. Existing end tests cover one task. Patch: cover immediate invalidation and slot retention until both cancellation-resistant tasks release. |
| Blind 9 — traceable browser identities | low | Browser-case plus opaque hash requires private JUnit to map a row, although source titles are safe fixed labels. Patch: retain safe stable test titles and document exact identity reconstruction from JUnit. |
| Blind 10 — final counts | low | Earlier log/issues still say 364 while the new schema regression raises the actual total to 365. Patch: reconcile final counts and review outcome during final documentation. |
| Edge 1 — recovery focus | medium | Independently confirms Blind 2: successful validation has only the Summary focus branch. Same root cause and patch as Blind 2. |
| Edge 2 — known attempt regresses status | medium | withQuiz returns retained accepted material for a matching nonaccepted attempt without requiring authoritative acceptance. Normal backend transitions do not regress, but the untrusted-response boundary admits this demonstrated state. Patch: withhold retained Quiz unless the known attempt remains accepted; verify matching recovery retains practice. |
| Verification 1 — correct-option assertion | medium | Pre-verified regression gap: wrong-answer tests check the outcome/explanation but not the displayed correct option. Patch: assert the accepted correct option in each real incorrect-answer journey. |

Grouping after individual verdicts: Blind 2 and Edge 1 share recovery focus; all other rows have distinct roots. All entries route to patch. No new deferral or loopback.

Final patch verification: 371 backend cases, 94 full browser cases, 36 built-native Quiz cases and 36 rebuilt-container Quiz cases passed with no skips/failures/errors. Contract drift/lint/build, both data verifiers, exact context, native/container lifecycle/parity and parent visual checks pass. Safe named per-case evidence and the reconstruction procedure are retained in the verification report. All patch entries above are complete. The parent completed the remaining follow-up after the implementation agent became unavailable, as the workflow permits. The frozen approval fingerprint and all ten demo assets are unchanged. Spec done records implementation/review completion; aggregate human Epic 2 acceptance remains pending and sprint stays review.

## Design Notes

Quiz tokens: canvas `#edf4fc`, selection `#e2eef9`, border `#62809c`, focus `#315e88`. Retain four separate rounded native-radio boxes, neutral disabled Confirm, 3px focus, 44px targets and mobile centring through 540px; source prose remains left aligned.

## Verification

- `uv run --locked pytest backend/tests`
- `uv run --locked python scripts/check_contracts.py`
- `npm --prefix frontend run lint`
- `npm --prefix frontend run build`
- `uv run --locked python scripts/verify_demo_data.py`
- `uv run --locked python scripts/verify_quiz_data.py`
- `npm --prefix frontend run test:e2e`
- Native lifecycle and optional Docker build/Quiz journeys via existing smoke tooling; preserve owned processes and deny provider calls. Inspect desktop/390/320px request/selection/correct/incorrect/source views and contrast; record actual manual gaps without inferring a human pass.
