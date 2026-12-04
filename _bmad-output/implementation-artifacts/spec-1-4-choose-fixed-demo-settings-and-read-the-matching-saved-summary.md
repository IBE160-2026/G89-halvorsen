---
title: '1.4 — Choose fixed demo settings and read the matching saved Summary'
type: 'feature'
created: '2026-12-04'
status: 'done'
route: 'dispatch'
story_key: '1-4-choose-fixed-demo-settings-and-read-the-matching-saved-summa'
review_loop_iteration: 0
baseline_commit: 'a4af3dbe8016ac65e1d6bcb777fdec82619512b0'
context:
  - '{project-root}/_bmad-output/implementation-artifacts/epic-1-context.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The approved temporary saved-Summary service has no browser learning journey.

**Approach:** Connect empty/active Home, Summary reading and confirmed ending through one per-tab React controller using the existing typed service.

## Boundaries & Constraints

**Always:** Preserve all seven canonical Story 1.4 acceptance blocks in `../planning-artifacts/epics.md`, approved PRD/UX/architecture and accepted Home identity. Use only `strategisk-ledelse-v2` / `Strategisk ledelse - demoutgave 2.pdf`, explicit nb/en × brief/detailed and fresh document acknowledgement. Keep accepted content/sources/notices atomic and in RAM. One local story commit includes code/tests/docs/log; no push. Story 1.1 Windows/manual accessibility and 1.2 full human factual review remain unverified.

**Never:** Own-file reading/upload/parsing, provider/model/token/billing calls, costs, live fallback, persisted study state, second session authority, new backend design, source-panel/Quiz/cards/Docker or unnecessary redesign. Expose no unfinished controls as working. Preserve source records for Story 1.5.

## I/O & Edge-Case Matrix

| Scenario | State/input | Expected behavior |
| --- | --- | --- |
| Startup | Empty Home, changed document selection | Labelled explicit choices; unchecked/reset acknowledgement. Generate enabled only when complete. Saved playback and live material restrictions explained; own-file action only explains limitation. |
| Admission/loading | Explicit Generate; repeated clicks/StrictMode | One guarded create → saved attempt → bounded serialized read sequence. Track generation, handle, document instance and attempt before publication. Announce Loading saved summary only. |
| Acceptance | Matching current accepted variant | Atomically display typed inert headings/prose/lists/emphasis and notices; preserve attached sources. Initial start opens Summary; later responses never force navigation. |
| Failure/races | Missing/invalid assets, capacity, network, stale/duplicate responses | Safe reason and applicable manual recovery; stop loading, preserve accepted material/reading state, no automatic retry/substitution. Check current identity/attempt/validity before mutations; safely dispose late admissions. |
| Home/ending | Continue; Cancel/Escape; confirmed New session | Locked settings, no reload on Continue; preserve reading position/focus. Shared contained-focus dialog. Cancel preserves everything/restores trigger; confirm synchronously clears identities/material/settings/acknowledgement before awaiting idempotent end. Late responses cannot restore. |
| Lease/reload | Quiet reading, uncertain wake/action, disconnected browser | Text-free 60s heartbeat; conservative remaining-duration tracking, no round-trip extension. Revalidate uncertainty before reuse; hide uncertain material, honest recovery. Confirmed invalidity returns empty Home; blur alone never ends. Reload restores nothing. |
| Safety/layout | Hostile strings, long text, desktop/390/320px, zoom/keyboard | Literal React text only, no HTML/Markdown/links/requests. Preserve artwork/type/colour, wrapping nav, 44px targets/3px focus, contrast/reflow/reduced motion; report actual manual evidence separately. |

</frozen-after-approval>

## Code Map

- `frontend/src/App.tsx`, `App.css`, `index.css`, `assets/brand.svg`: accepted shell/artwork/centering; replace placeholder card and stale claims, preserve headline/HMR target.
- `frontend/src/api/client.ts`, `types.ts`: five stateless operations; Summary POST returns attempt, read returns accepted bundle. Backend `sessions.py`/`accept_summary` remain authority.
- `frontend/tests/bootstrap.spec.ts`, `playwright.config.ts`: installed Playwright/axe, real local servers and route interception; no new test dependency needed.

## Tasks & Acceptance

- [x] `frontend/src/study/useStudySession.ts`, `demoDocument.ts` — one memory-only startup/session/view controller and canonical descriptor; synchronous duplicate guards, bounded polling, manual retry, cleanup, heartbeat/wake and stale-result protection. Explicit handlers admit, never mount effects. Retain reading position independently of work relevance.
- [x] `frontend/src/api/client.ts` — integrate cancellation and safe success/identity boundary checks required by the controller, using existing generated DTOs; no parallel backend schema or service redesign.
- [x] `frontend/src/components/{Home,Summary,NewSessionDialog,StudyStatus}.tsx`, `App.tsx` — compose honest startup/locked Home, inert reader, shared confirmation/status and truthful navigation. Native labelled controls; focus destination/restoration; no file-content access or source buttons.
- [x] `frontend/src/{App.css,index.css}` — reuse approved design. Summary canvas #eef5ef, 17px/1.8, 68ch, 20px paragraphs, left-aligned prose/notices. Active actions: 56px, 16px/500, 15px radius, 14px gap, equal desktop columns/narrow stacking, neutral #f2f3f5 New session; short mobile statuses centered. Preserve 200ms transition/reduced-motion treatment.
- [x] `frontend/tests/{bootstrap,study-session}.spec.ts`, `frontend/tests/fixtures/study/` — adapt obsolete preview assertions; cover every matrix row with real four-variant journeys and labelled hostile/negative/delayed controls. Assert no external traffic/storage/cost changes; two-tab isolation, duplicates, retry preservation, wake/expiry/reload and delayed end. Keep relevant bootstrap/proxy/HMR regressions.
- [x] `README.md`, `_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md`, sprint/log — document actual commands, results and limits; visually inspect introduced states/screenshots and record observed keyboard/browser/assistive-technology configurations. Unperformed human/Windows checks stay open.

**Acceptance Criteria:**
- Given approved assets/service, when the startup → reading → Home/Continue → Cancel/confirmed ending journey and negative controls run, then all seven canonical blocks and matrix rows are satisfied by recorded evidence without later features; unverified manual criteria are not labelled passed.

## Implementation Notes

- Camilla approved this concrete specification on 4 December 2026. Keep Story 1.3
  in review; do not start Story 1.5 automatically.
- Workflow parent owns final task audit, review, sprint/log updates and the single
  local story commit. Implementation child implements/verifies/reports without
  committing, pushing or running another workflow. Preserve this frozen intent.

- Implemented the controller, generated-schema boundary, Home/Summary/dialog/status,
  approved-style extensions, labelled fixtures, browser tests and current README.
- Parent read the unified diff and audited each task and matrix row against executed
  evidence: 180 backend tests; contracts/four assets/lint/build; full 31 browser
  cases, three enhanced status cases, then seven affected navigation/focus cases
  including two added regressions. No unchanged backend retest after UI patches.
- Initial audit corrected first-read Home intent, queued focus guards and stale
  README guidance. Canonical source assets, backend authority and approved frozen
  intent remain unchanged. Actual human/Windows limits stay explicit in the report.

## Spec Change Log

## Review Triage Log

| Finding | Verdict / route | Evidence and disposition |
| --- | --- | --- |
| Blind 1 | medium / patch | load discards the loading outcome before saving attemptId when uncertainty was set during the request; validate then permanently rejects the server attempt against null. Retain only current returned identity while withholding content and requiring validation; regress the outstanding-start disconnect. |
| Blind 2 | medium / patch | clear invalidates/removes the focused Summary but only explicit end calls focusView. Server-confirmed invalidity can leave body focus and prior scroll. Route automatic clearing through the same guarded empty-Home focus/scroll treatment. |
| Blind 3 | medium / patch | App keeps confirmation independently of accepted navigation/automatic clearing and cancel blindly focuses the old node. First acceptance can hide its Home trigger; expiry can remove its Summary trigger. Coordinate stale confirmation/focus with current visible destination and regress both transitions. |
| Blind 4 | false / reject | index.css already applies min-height:44px to every button and nav link; enabled Summary has no height override. The cited 41.6/38.8px content calculation omits that minimum. Current mobile nav tests assert 44px, and enabled/current CSS changes colour/border/weight only. |
| Blind 5 | medium / patch | Reader and headings use fixed pixels; changing root size does not enlarge those nodes. Current test proves surrounding text reflow, not enlarged reading text. Add an actual reading-size increase assertion before the narrow reflow check; actual browser zoom remains unverified. |
| Blind 6 | medium / patch | Tests dispatch focus/offline but never hidden/visible visibilitychange while a request is outstanding. Add the actual branch sequence and prove no uncertain publication/reuse before validation. |
| Blind 7 | medium / patch | Explicit-end delayed admission is covered, but the separate 10s timeout generation invalidation is not. Exercise timeout, explicit retry with a distinct new handle and late original disposal without altering the current session. |
| Blind 8 | medium / patch | dispose catches unreachable end requests, but the browser test only delays a successful end. Add aborted end evidence proving immediate clearing/fresh acknowledgement and no late restoration. |
| Blind 9 | low / reject | A future regenerated schema could introduce an unsupported validation keyword. Current generated constraints are supported; remaining keywords are schema metadata/discriminator hints. No current violating response was demonstrated. A future-keyword audit adds branches/maintenance for an unlikely current defect; the helper explicitly scopes support to today's generator. |
| Blind 10 | low / patch | English aria-label inherits nb from the Summary section in Bokmål. Correct the label's language while retaining the selected language on actual notice text; assert the DOM language boundary. |
| Edge 1 | medium / patch | Same verified outstanding-start identity loss as Blind 1; both retain a current loading attempt ID before uncertainty returns, without accepting its content. |
| Edge 2 | medium / patch | hidden is set on hiding even before admission, but visible wake only resets it inside an active-session branch. Empty-tab hide/show can poison subsequent quiet-reading heartbeats indefinitely. Update visibility bookkeeping independently of active state and regress pre-admission hide/show. |
| Edge 3 | medium / patch | rule.properties?.[key] resolves Object.prototype names as truthy schemas with no constraints, so own constructor/__proto__ extras bypass additionalProperties:false. Require own schema-property lookup and regress explicit JSON-owned names. |
| Verification 1 | medium / patch | Pre-verified reader gap: list output and supplied notice text are not compared with fixture expectations; baseline self-comparisons cannot detect initial omissions. Add direct list/notice assertions. |
| Verification 2 | medium / patch | Pre-verified heartbeat gap: successful/delayed renewals and explicit offline events never exercise heartbeat transport failure alone. Abort renewal without offline, prove hidden/disabled material and manual recovery without another generation. |

## Final Review Result

All 15 findings were individually triaged. Thirteen patch rows (including the
shared pending-attempt root cause) are resolved; one disproved navigation-height
claim and one low-risk future-keyword proposal were rejected. No intent/spec
loopback or deferred-work entry was needed. Approved frozen intent is unchanged.
Parent inspected the patches, then ran the complete required final verification
once: **180 backend tests in 2.60s and 47 browser tests in 26.3s**, with canonical
contract agreement, four valid variants, warning-free lint and production build.
All seven matrix rows have executed passing coverage. Sprint status is `review`;
Story 1.3 remains `review`. Human/Windows/factual-review limits stay open. No
Story 1.5 work, provider use, costs or push was started.

## Verification

- `uv run --locked pytest backend/tests`; `uv run --locked python scripts/check_contracts.py`; `uv run --locked python scripts/verify_demo_data.py` — backend/contracts/unchanged assets pass.
- `npm --prefix frontend run lint`; `npm --prefix frontend run build`; `npm --prefix frontend run test:e2e` — introduced journey, race/lease/safety/accessibility and shell regressions pass locally.
- Inspect desktop/390/320px startup/active Home, Summary, statuses/dialogs; exercise keyboard, zoom/long text, contrast and reduced motion. Distinguish browser automation from human factual/accessibility/user-study evidence. Reuse unchanged service evidence; repeat native lifecycle only when changed serving behavior requires it.
