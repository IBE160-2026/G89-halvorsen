---
title: '3.2 — Flashcards recall and same-set practice'
type: 'feature'
created: '2026-12-07'
status: 'done'
baseline_commit: '6caed173467b412d4af7cb81570d492aae21334c'
route: 'dispatch'
story_key: '3-2-practise-recall-with-front-back-cards-and-resume-the-same-se'
review_loop_iteration: 0
context:
  - '{project-root}/_bmad-output/implementation-artifacts/epic-3-context.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Reviewed saved cards exist, but students cannot practise them.

**Approach:** Extend existing session/controller with recall/sources/navigation/restart. All seven Story 3.2 blocks in `epics.md` remain binding.

## Boundaries & Constraints

**Always:** Reuse Story 3.1 assets/acceptance and the existing session/source components. Fixed language selects cards; Summary detail does not. Navigation never loads material. Validate whole shape before whole-card filtering; nonempty sets use actual counts/notices. Preserve Quiz/Summary. Session/attempt/set/round/display relevance guards every callback/publication. Function return keeps position but hides answers; source close keeps the back and restores focus. Pending work survives navigation without stealing focus or replacing unrelated state.

Use selected card/end treatment, English interface, study-language answers and original sources. Inert text; front excludes answer/source targets. Preserve 320px reflow, centred cards/status ≤540px, left-aligned excerpts, 44px controls, 3px focus, contrast/announcements/reduced motion. Separate actual accessibility/platform evidence from factual review.

**Never:** Add grading/history/stores, live PDF/provider/token/billing/key/cost operations, automatic retry/refill/fallback or new visual direction. Preserve assets/evidence gaps; no full-demo/learning-gain claim. One local Story commit with logs; no push. Manual Epic 3 review remains later.

## I/O & Edge-Case Matrix

| State/action | Required behavior |
|---|---|
| First arrival; duplicate Load; nb/en × both details | Explicit saved request only; deduplicated language set; no Quiz prerequisite |
| Front/reveal/source/Close/Escape | One card; answer/source only on back; independent native actions; original passages; close preserves back/focus |
| Previous/Next; N=1/reduced/10; finish/restart | Actual bounds; new card front; Finish cards → end with actual N, Restart the same cards, Back to last card; restart first front, back-to-last last front; no content calls |
| Summary/Quiz/Home Continue return; concurrent completion | Same position/front; preserve other functions and accepted objects; no forced navigation/recovery overwrite |
| Invalid/missing/zero set; failed/lost-ack retry | Safe failure/manual recovery; preserve valid state; no empty success; malformed-before-filtering and whole-card rejection retained |
| Stale callback/round/view; Cancel/end/wake/expiry/reload | Reject stale mutations; Cancel preserves; ending clears synchronously; validate uncertain lease; no revival |

</frozen-after-approval>

## Code Map

- `backend/app/sessions.py`: extend sole `_Workspace`/store, lock/lease/publication/task cleanup; retain capacity limits and test concurrent ownership.
- `backend/app/flashcard_assets.py`: no document override; authenticate loading, then bind acceptance to session-owned snapshot/identity.
- `frontend/src/study/useStudySession.ts`: extend Active/LearningView/source union and lifecycle; global phase/recovery need function-safe ownership; round alone cannot reject callbacks after leaving/returning.
- `frontend/src/components/{Quiz,SourcePanel}.tsx`: reuse UI/source/focus patterns.

## Tasks & Acceptance

**Execution:**

- [x] `backend/app/{contracts,sessions,main}.py`: typed nullable card state/attempts, explicit POST, deduplication/atomic acceptance/cleanup; preserve limits.
- [x] `scripts/export_contracts.py`, `frontend/src/api/{schema.json,types.ts,client.ts,validate.ts}`: derive canonical wire types and typed client boundary.
- [x] `frontend/src/study/useStudySession.ts`: guarded loading/practice/source/retry/revalidation/navigation with independent function state.
- [x] `frontend/src/{App.tsx,App.css}`, `frontend/src/components/{Flashcards,Home,StudyStatus}.tsx`: selected accessible request/card/end UI and active routes/status; remove obsolete unavailability copy.
- [x] `backend/tests/test_flashcard_sessions.py`, `frontend/tests/flashcards.spec.ts`, shared fixtures/tests: execute all matrix rows, hostile text, both practice orders, duplicate/stale events and keyboard/mobile/zoom checks; retain Quiz/source regressions.
- [x] `scripts/smoke_sessions.py`, `.dockerignore`, `deployment/context-files.json`, packaging tests: native/container card parity and exact reviewed inventory.
- [x] `README.md`, `_bmad-output/implementation-artifacts/story-3-2-verification-2026-12-07.md`, sprint/spec, `.logs/camilla-halvorsen/`: seven-block evidence/manual gaps; Build review and single commit.

**Acceptance Criteria:**

- Given reviewed cards, when practising either order, then all seven blocks have evidence and unrelated practice survives.
- Given test results, when reporting, then human/platform gaps remain explicit; full-demo acceptance stays with 3.3.

## Implementation Notes

- 2026-12-07: Camilla approved this spec and continued implementation. Leave changes uncommitted for parent Build review and the single local Story commit including session log.

## Spec Change Log

## Review Triage Log

| Finding | Verdict / route | Verified evidence and disposition |
|---|---|---|
| Blind 1: stale card failure after validation | medium / patch | validate publishes withCards without clearing cardMessage/recovery. Derive accepted recovery state from the returned attempt; test failed polling then successful wake. |
| Blind 2: rejected card attempt after wake | medium / patch | withCards returns active for rejected attempts and validate ignores function-specific failure. Preserve invalid/unavailable vs operation-failed recovery policy. |
| Blind 3: validation focus | medium / patch | Successful focus branches cover Summary/Quiz only. Add Flashcards destination after uncertainty unmounts its controls. |
| Blind 4: display callback revival | medium / patch | uncertain leaves display unchanged; ownsCard becomes true again after revalidation. Rotate existing display identity at uncertainty. |
| Blind 5: reveal focus | medium / patch | cardAction always invokes page-title focus, away from revealed answer. Focus current card/answer/end content using existing focus guard. |
| Blind 6: other-function feedback not shown on cards | false / reject | StudyStatus intentionally selects function-specific feedback; Summary/Quiz status/recovery remains in state and is accessible through its unchanged navigation. No failure is discarded or overwritten by this selection; adding cross-function UI is unnecessary. |
| Blind 7: third-function capacity coverage | medium / patch | Test fills capacity with cards/Summary then repeats Summary; no Quiz admission attempt is exercised. Add both relevant orderings and verify admitted tasks survive. |
| Blind 8: locked Quiz/result retention | medium / patch | Real order tests assert draft radio only. Add confirmed/result/review preservation through card finish/restart. |
| Blind 9: enlarged card evidence | low / patch | Manual visual evidence exists, but durable card fixture asserts widths only. Add enlarged long-text front/back/end and source-return checks. |
| Blind 10: missing report/stale log | low / patch | Parent-owned report/log were pending at implementation handoff. Complete final evidence and log reconciliation before commit. |
| Edge 1: premature Continue | medium / patch | Home enables Continue without Summary; navigate rejects its initial Summary destination into uncertainty. Disable destinations that lack material while preserving cards access. |
| Edge 2: stale recovery | medium / patch | Same verified branch as Blind 1; grouped into its recovery patch. |
| Edge 3: source click on expired lease | medium / patch | openCardSource silently returns through ownsCard false; unlike cardAction it never withholds expired UI. Invoke existing uncertainty/validation flow. |
| Verification 1: prompt oracle | medium / patch | Pre-verified tests never compare rendered front with current DTO, so first-front-for-all mutation escapes. Assert exact fronts throughout traversal. |
| Verification 2: Previous oracle | medium / patch | Only first-card disabled state is asserted; enabled Previous is never activated. Add back navigation from revealed second card and assert front/bounds. |

All three mandatory layers completed. Fixes are local corrections to demonstrated states with no new public surface. No new deferred findings; existing reader/platform/human gaps remain separately tracked.


## Verification

- `uv run --locked pytest backend/tests`
- `uv run --locked python scripts/check_contracts.py`
- `npm --prefix frontend run lint`
- `npm --prefix frontend run build`
- `npm --prefix frontend run test:e2e`
- `uv run --locked python scripts/smoke_sessions.py`
- `uv run --locked python scripts/docker_demo.py verify-context`

Verify eight saved variants and built-native/controlled-Docker flows. Use owned free ports. Record actual visual/keyboard/assistive/zoom evidence and gaps; fixtures do not prove factual support.

### Final parent audit — 2026-12-07

All tasks and six matrix rows were audited against the staged diff, reviewed patches and executed passing evidence. Mandatory three-layer review completed with fifteen individual verdicts; fixes retested, no introduced finding deferred. Final 474 backend / 137 native-browser / 31 Docker-card cases pass, with one expected built-mode HMR skip. Contracts/lint/build/eight saved variants/native smoke/54-file context pass. See [verification](story-3-2-verification-2026-12-07.md). Implementation spec done; sprint review retains aggregate Epic 3 and human/platform evidence follow-up. Single local commit includes session log; no push.
