---
title: '1.5 — Inspect original supporting passages without losing my reading place'
type: 'feature'
created: '2026-12-04'
status: 'done'
route: 'dispatch'
story_key: '1-5-inspect-original-supporting-passages-without-losing-my-readi'
review_loop_iteration: 0
baseline_commit: '3765537fa846116c5e41e20e8ef8981f64f963fa'
context:
  - '{project-root}/_bmad-output/implementation-artifacts/epic-1-context.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Accepted Summary explanations retain original supporting passages but students cannot inspect them.

**Approach:** Add working View source controls and one reusable source sidepanel using the existing accepted records, controller and lease rules, preserving the reading place.

## Boundaries & Constraints

**Always:** Preserve all six canonical Story 1.5 acceptance blocks in `../planning-artifacts/epics.md`, approved PRD/UX/architecture and current Home/Summary design. Use only current accepted explanation/source associations and backend-resolved original segments. Keep known omission notices available; located sources are material for human review, not factual/whole-PDF verification. One local story commit includes code/tests/docs/log; no push. Preserve existing review statuses and unverified Windows/manual/factual criteria for the later combined Epic 1 review.

**Never:** New source-content fetch/endpoint, PDF viewer/page jump/download/extraction, JavaScript re-matching/offset conversion, invented/translated context, provider/model/token/billing calls, costs, persistent source history, new session authority, Quiz/cards/Docker or source-layout redesign. Opening/closing must not generate/retry, supersede work, clear accepted material or force navigation.

## I/O & Edge-Case Matrix

| Scenario | State/input | Expected behavior |
| --- | --- | --- |
| Open | Current supported prose/list item, valid acknowledged lease | Resolve its complete source set from the accepted bundle. Show canonical filename, true 1-based physical page and ordered original-language text/highlights; no content fetch. |
| Contributions | Multiple pages, normalized/Unicode match, empty surrounding text | Each contribution separately labelled/inspectable; render provided segments exactly. Never merge quotations, translate, invent context or infer semantic correctness. |
| Close/repeat | Panel scrolling; Close/Escape; actual invoking control | Contained/named dialog focus; independently scrolling panel. Restore actual trigger and unchanged Summary scroll/material/settings. Repeated inspection changes no attempt/generation or caller progress. |
| Ownership | Obsolete/missing pointer, superseded result/session, delayed callback | Validate explanation membership and current generation/handle/document/attempt/result before display/mutation. Safe existing recovery for missing data; ignore stale work, preserve another valid result, never revive old sources. |
| Validity/end | Uncertain wake/disconnect, expiry, confirmed end/restart | Withhold/clear source UI on uncertainty; use existing local control validation before reuse. End/expiry clears owned source state; focus empty Home, never removed triggers. No automatic restoration of old excerpts. |
| Rendering/access | Hostile/mixed-language/long text, desktop/390/320px, keyboard/zoom | Selected white sidepanel/full-width narrow reader; left-aligned original prose including ≤540px. Inert React text/mark, English controls and correct original-text language. Reflow, contrast, 44px targets, 3px focus and reduced motion; report manual evidence separately. |

</frozen-after-approval>

## Code Map

- `frontend/src/components/Summary.tsx`: prose/list items have sourceIds; headings do not. Keep notices and literal Runs; add controls per supported explanation.
- `frontend/src/api/types.ts`: reuse AcceptedSummary/AcceptedSource/SourceSegment. Sources already carry filename/page/originalLanguage and ordered highlighted segments; no schema change needed.
- `frontend/src/study/useStudySession.ts`: reuse current/generation/same/alive, accepted/uncertain/validate, clear/reading and guarded focus helpers. Summary IDs can repeat across sessions; never use an ID alone as authority.
- `frontend/src/App.tsx`, `components/NewSessionDialog.tsx`, `App.css`: reuse current-identity presentation, native-dialog focus and existing tokens. Selected source reference: `mockups/complete-learning-flow.html` in the approved UX directory.
- `backend/app/summary_validation.py` and existing tests remain original-location/segmentation authority; no redesign. `frontend/tests/study-session.spec.ts:65` currently asserts no source controls; replace that incremental omission honestly.

## Tasks & Acceptance

- [x] `frontend/src/study/useStudySession.ts`, `App.tsx` — integrate source-open/close ownership and validity into the sole controller; resolve current explanation records, invalidate stale/uncertain panel state, guard callbacks/focus and preserve background reading position. Keep source state transient and distinguish equivalent revalidation from superseding accepted work.
- [x] `frontend/src/components/Summary.tsx`, `SourcePanel.tsx` — visible English View source for supported prose/list items; one reusable meaningfully named dialog showing every contributing record separately. Render exact text segments with controlled mark, language labels, filename/page and Close/Escape; no unsupported certainty claims or invented surrounding context.
- [x] `frontend/src/App.css` — reuse approved panel style/type/spacing/highlight tokens, independently scrollable desktop white sidepanel and full-width narrow reader. Preserve Summary geometry, left alignment, keyboard order/containment, trigger focus, contrast and 320px reflow.
- [x] `frontend/tests/{study-session,source-panel}.spec.ts`, `fixtures/study/` — cover every matrix row; extend all four real variants and labelled synthetic multi-page/Unicode/empty-context/long/hostile controls. Assert exact original segments, associations, unchanged material/scroll/focus, no added source/generation requests, and no revival after end/expiry/wake/restart or delayed callbacks. Retain relevant 1.4 regressions.
- [x] `README.md`, `_bmad-output/implementation-artifacts/story-1-5-verification-2026-12-04.md`, sprint/log — document integrated journey, actual commands/results and visual desktop/390/320px observations. Separate automation, manual accessibility and human semantic-support limits; preserve originals/shared assets and combined-review plan.

**Acceptance Criteria:**
- Given the approved assets and existing temporary session, when Summary → View source → Close and negative controls run, then all six canonical blocks and matrix rows have passing recorded evidence without future features; unperformed manual criteria remain explicitly unverified.

## Implementation Notes

- Camilla approved this concrete specification on 4 December 2026. Preserve earlier
  review statuses and manual/Windows/factual limits for combined review after Epic 1.
- Workflow parent owns final task audit, review, sprint/log updates and the single
  local story commit. Implementation child implements/verifies/reports without
  committing, pushing or running another workflow. Preserve the frozen intent.

- Implemented per-explanation controls, one native SourcePanel and controller-owned
  source ownership/lease/focus/scroll lifecycle; no source fetch or backend redesign.
- Parent read the complete unified diff and audited all tasks/six matrix rows against
  actual executed evidence: 96 source/demo tests, canonical agreement/four assets,
  lint/build, full 58 browser cases, then 11 affected source cases after the final
  membership guard and one strengthened nonzero-scroll case. Reused valid evidence.
- Initial task audit addressed current-panel Close after elapsed lease; regression
  validates without reopening. Tests/visual inspection corrected the narrow panel,
  source-only scroll lock and sticky Close header without weakening Home centering.
  Source assets/backend/contracts/locks and approved frozen intent are unchanged.

## Spec Change Log

## Review Triage Log

| Finding | Verdict / route | Evidence and disposition |
| --- | --- | --- |
| Blind 1 | medium / patch | All source buttons have the same name and no explicit association with their generated explanation. Adjacent prose helps browse order but not button navigation. Add a controlled English contextual name and explicit explanation association; verify it without interpreting content. |
| Blind 2 | low / reject | The panel does not repeat generated explanation text. The approved source reader deliberately presents original metadata/context and restores the invoking reading place; no wrong source or lost place was demonstrated. Repeating generated content or adding a new visible context row would add presentation/parameters to the selected layout for negligible current harm. Keep that layout; Blind 1 corrects the accessible caller association. |
| Blind 3 | medium / patch | Matched and surrounding text currently differ only by a near-white sage background. Preserve the selected palette but add a clear non-colour visual distinction to the existing mark style; no new layout is needed. |
| Blind 4 | medium / patch | The DOM has no explicit matched-span boundary cues beyond mark. MDN's current mark reference lists no corresponding implicit ARIA role; its behavior must not be assumed to announce boundaries. Add concise accessible English cues while preserving exact original segments/highlights; actual screen-reader execution remains unverified. |
| Blind 5 | low / patch | Original filenames inherit English from the dialog although accepted records identify the original language. Add that annotation to the filename only; keep English metadata labels. |
| Blind 6 | low / patch | Missing-pointer open sets the source installation error; a later successful open does not clear it. Scope/clear that source-specific message on success without clearing unrelated loading/failure status or accepted material. |
| Blind 7 | medium / patch | The test assigns scrollTop directly; mouse remains at the underlying source button and wheel only asserts unchanged background. No keyboard content-scroll assertion exists. Exercise actual wheel inside the panel and PageDown, proving panel movement with unchanged Summary position. |
| Blind 8 | low / patch | The real-source loop checks each page/text/highlight but filename/language only for the first source; varied synthetic metadata is covered independently. Add the direct per-record assertions to align real-variant evidence with the report's claim. |
| Blind 9 | medium / patch | Real journeys only assert a positive control count and iterate rendered buttons; omitted later list controls can escape despite the every-explanation claim. Assert count equals accepted explanations before inspecting. |
| Verification 1 | medium / patch | Pre-verified same completeness gap as Blind 9: first-item-only list controls leave both five-item Brief assets and one-item synthetic tests green. Share the exact expected-control-count correction. |
| Parent documentation | low / patch | README lines 221/260 still call source inspection a later story despite the new working journey, and the evidence section links only 1.4. Update current guidance/evidence link while retaining prior historical limits. |

## Final Review Result

All 11 findings (nine blind, one verification and one parent documentation finding)
were individually triaged. Ten patch rows, including the duplicated control-count
gap, are resolved; one low-risk proposal to repeat generated explanation text in
the panel was rejected to preserve the selected source layout. The edge-case
layer found no unhandled boundary. No intent/spec loopback or deferral was needed.
Parent inspected the patches and ran the required complete final checks once:
**96 source/demo tests in 0.76s and 58 browser tests in 35.5s**, contracts/four
variants/lint/build all pass. Source controls have contextual accessible names
and explanation associations; marks have non-colour distinction and hidden
boundary cues; actual wheel/PageDown scrolling and complete per-record/control
coverage pass. Source-only errors clear narrowly on valid inspection. Approved
frozen intent and backend/assets/contracts/locks are unchanged. Sprint is review;
earlier manual/Windows/factual criteria remain open for combined Epic 1 review.

## Verification

- `uv run --locked pytest backend/tests/test_summary_validation.py backend/tests/test_demo_data.py`; `uv run --locked python scripts/check_contracts.py`; `uv run --locked python scripts/verify_demo_data.py` — existing source acceptance, canonical types and four unchanged variants pass.
- `npm --prefix frontend run lint`; `npm --prefix frontend run build`; `npm --prefix frontend run test:e2e` — integrated source/session/reader and relevant shell regressions pass using installed tools.
- Visually inspect desktop/390/320px, separate passages/highlights and long-text/empty-context states. Exercise focus/Escape/repeated opening and enlarged text/contrast/reduced motion; record actual configurations. Reuse valid unchanged platform/factual evidence; never turn synthetic checks into human/Windows PASS.
