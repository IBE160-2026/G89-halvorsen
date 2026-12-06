---
title: '2.3 — Quiz results, answer review and same-set restart'
type: 'feature'
created: '2026-12-06'
status: 'done'
route: 'dispatch'
story_key: '2-3-see-my-quiz-result-review-answers-and-restart-the-same-quest'
review_loop_iteration: 0
baseline_commit: 'f70efc5ab4ccfebc30e5779a540b32ab55db9d53'
context:
  - '{project-root}/_bmad-output/implementation-artifacts/epic-2-context.md'
  - '{project-root}/_bmad-output/planning-artifacts/epics-drafts/story-2-3.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The saved Quiz stops at final feedback; students cannot see their result, review the completed attempt or practise the same questions afresh.

**Approach:** Extend the existing single React practice controller with completion, immutable review and explicit same-set restart, preserving all six canonical Story 2.3 acceptance blocks.

## Boundaries & Constraints

**Always:** Keep final confirmed feedback/source access before an explicit results transition. Complete only when every accepted question has a locked answer. Derive exact C and actual N from those answers and accepted keys; display percentage rounded to the nearest whole percent, consistently documented. List actual wrong questions; support all-correct, all-wrong and reduced sets without invented entries or denominators.

Review exposes accepted questions, confirmed selections, correct answers, study-language explanations and every contributing original source without editing answers or score. Reuse the current source panel, attached segments and actual-trigger focus/scroll restoration. Retain review position/result through Summary/Home/Continue and source navigation.

Restart requires an explicit action, replaces practice identity and clears only Quiz answers, position/result/review state. Reuse the identical ordered accepted set; retain PDF session, acknowledgement, fixed settings, Summary and unrelated state. Start at the first unconfirmed question with useful focus. Guard all mutations/source/review callbacks with current session/function/result/practice identity, membership and lease/wake validity. Old callbacks cannot affect a newer restart or session. Cancel preserves everything; confirmed ending clears synchronously. Uncertain reuse withholds material until validation; expiry/reload/close restores no history.

Reuse selected blue Quiz/result/review styling, English interface labels, study-language explanations and original-language sources. Preserve inert typed text, mobile centring through 540px, left-aligned source prose, 320px reflow, long text, keyboard/status/focus/dialog behaviour, 44px targets, contrast and reduced motion.

**Never:** Reload/generate/refill/reorder questions on result/review/restart, fetch source content, introduce another store/history/statistics/gamification/mode/credentials, alter saved assets/contracts or make PDF/provider/model/token/billing/budget calls. Do not equate numeric score/location matching with factual support or learning gain. Aggregate human Epic 2 acceptance and existing evidence gaps remain pending. One local Story commit includes the session log; no push.

## I/O & Edge-Case Matrix

| Scenario | Required behaviour |
| --- | --- |
| N=8/C=6 | Final feedback precedes explicit results; show 6/8, 75%, exactly two wrong questions |
| Reduced N=9, N=1 at 0%/100%, all correct/wrong | Actual denominator, consistent rounding, truthful wrong list; no empty/invalid score |
| Draft/incomplete/repeated confirmation/completion | No premature or repeated score mutation; locked answers count once |
| Review any/wrong question and multiple sources | Immutable answer/result; original separate passages, Close/Escape preserve position and actual-trigger focus |
| Restart repeatedly, then old callbacks | Fresh identity and cleared practice; identical accepted set, preserved Summary/settings; stale callbacks ignored |
| Home/Summary/Continue, Cancel/end, uncertain wake/expiry/reload | Preserve valid state or withhold/clear as required; no revival or content requests |
| Both languages/details, hostile/long text, native/container | Same safe flow and selected accessible treatment; fixtures explicitly labelled tests |

</frozen-after-approval>

## Code Map

- `frontend/src/study/useStudySession.ts`: extend `QuizPractice`, `practiceAction`, `ownsQuestion` and source/focus ownership. `withQuiz` already retains accepted identity.
- `frontend/src/components/Quiz.tsx`: extend final feedback with results/review/restart; reuse `App.tsx`/`SourcePanel.tsx` integration and feedback focus.
- `frontend/src/App.css`, `index.css`: retain blue/mobile tokens, global focus and reduced motion. Home already resumes the last learning view.
- `frontend/tests/quiz.spec.ts`: extend the temporary no-results assertion to working completion, retaining feedback-first checks.
- `deployment/context-files.json`: refresh exact frontend hashes; backend/contracts/assets stay unchanged.

## Tasks & Acceptance

- [x] `frontend/src/study/useStudySession.ts` — implement guarded result/review/restart transitions in existing practice authority.
- [x] `frontend/src/components/Quiz.tsx`, `frontend/src/App.css` — render selected accessible results, wrong list, immutable review and explicit restart, preserving source/focus integration.
- [x] `frontend/tests/quiz.spec.ts`, `frontend/tests/quiz-results.spec.ts` — cover every matrix row, exact scoring/rounding, retained state and stale restart/source callbacks; keep existing regressions meaningful.
- [x] `deployment/context-files.json`, `README.md` — maintain exact packaging and document result/rounding/review/restart behaviour.
- [x] Story verification, sprint/spec and `.logs/camilla-halvorsen/` — record concise observed evidence, mandatory review and pending aggregate human acceptance in one local commit.

**Acceptance Criteria:**
- Given the accepted saved Quiz, when completion/review/restart is exercised, then all six canonical blocks have passing relevant evidence without weakening the earlier request/confirmation/source/session rules.

## Implementation Notes

- 2026-12-06: Camilla explicitly approved this specification and implementation. Parent owns final verification/review/log reconciliation and the single local commit; implementation handoff leaves changes uncommitted. No push. Preserve the frozen block verbatim. Use `UV_CACHE_DIR=/private/tmp/bmad-architecture-uv-cache` and owned local test processes only; do not stop unrelated services. Keep Norwegian conversation/logs and English product/technical documents.

## Spec Change Log

## Review Triage Log

All three context-free layers completed before triage; Edge returned no findings. Individual verdicts precede grouping.

| Finding | Verdict | Evidence / route |
| --- | --- | --- |
| Blind 1: hashed backend identities | false | Artifact explicitly hashes the full JUnit name and omits backend parameter suffixes from public labels; report reconstruction explicitly uses original XML testcase attributes, not public labels. Hash comparison is reproducible from JUnit as documented. Reject. |
| Blind 2: stale log/issues | low | Preparation log/issues still describe the initial checkpoint. Patch: reconcile final outcome in the one Story commit. |
| Blind 3: detached duplicate clicks | low | Second DOM click can miss delegated React handling after removal. Patch: invoke retained real callbacks twice. |
| Blind 4: entire set after restart | low | Existing regression checks first question and score only; ordered set/source preservation deserves full round-trip coverage. Patch tests. |
| Blind 5: unrelated state after restart | low | Tests count content requests but omit direct Summary/settings/session preservation checks. Patch existing restart journey. |
| Blind 6: keyboard result journey | low | Viewport case uses pointer actions despite its keyboard title. Patch actual keyboard activation/navigation. |
| Blind 7: review axe claim | low | Axe currently runs only on results; report overstates review coverage. Patch review axe for correct and incorrect states. |
| Blind 8: review traversal | low | No test clicks Previous/Next in completed review. Patch bidirectional traversal, exact locked/correct answers, explanations and constant result. |
| Blind 9: restarted lifecycle | low | Existing lifecycle case ends restarted practice without testing retained confirmed/draft state across navigation/wake/Cancel. Patch. |
| Blind 10: active reload | low | Existing reload follows ending; no active result/restarted reload proof. Patch direct active-state reloads. |
| Blind 11: accessible result announcement | medium | Focused result heading has no score association; populated status mounts simultaneously. Patch direct score description on focused heading; assert accessible description. Actual screen-reader speech remains an explicit existing human evidence gap. |
| Verification 1: review navigation | low | Pre-verified regression gap; handlers could be no-ops undetected. Same root as Blind 8; patch traversal test. |
| Verification 2: Your answer value | medium | Pre-verified exact-value assertion gap; correct-key substitution would still pass labels. Patch exact confirmed versus correct text. |

After individual verdicts, Blind 8/Verification 1 group by missing traversal coverage; other findings remain distinct. All survivors are direct patches without new public surface or intent changes. No new defer or loopback. All patch entries completed and verified: 50 context tests; 101 unique relevant browser cases (100 regressions plus one corrected keyboard case); 49 full Quiz/results cases each on built native and rebuilt container. Lint/build and exact context pass. Parent completed the final test-setup correction and verification after implementation handoff. See the short verification report and retained per-case evidence. Aggregate human acceptance stays pending.

## Verification

- `npm --prefix frontend run lint` and `npm --prefix frontend run build`.
- Relevant Playwright Quiz/results, source-panel and session suites; every matrix row passes. Inspect desktop/390/320px states, contrast/focus.
- `uv run --locked pytest backend/tests/test_container_context.py`; `uv run --locked python scripts/docker_demo.py verify-context`.
- Built-native and rebuilt optional-container Quiz/results journeys; reuse unchanged backend/data evidence, expanding checks only for changed boundaries or failures.
- Use the writable temporary uv cache and owned local processes only. Preserve concise sanitized test evidence; actual Windows/device/zoom/screen-reader/content acceptance remains explicitly unverified unless observed.
