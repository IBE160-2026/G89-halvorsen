---
title: '4.7 — Own-PDF startup through the existing temporary study journey'
type: 'feature'
created: '2026-12-11'
status: 'done'
baseline_commit: '4e05ce79a6a0799e2417aa27de78be608a2270f2'
route: 'dispatch'
story_key: '4-7-start-from-my-pdf-and-continue-through-the-same-temporary-st'
review_loop_iteration: 0
context:
  - '{project-root}/_bmad-output/implementation-artifacts/epic-4-context.md'
  - '{project-root}/_bmad-output/planning-artifacts/epics-drafts/story-4-7.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The own-PDF backend exists, but the browser assumes saved startup/demo identity.

**Approach:** Extend the existing journey with acknowledged upload, preparation and one guarded Summary continuation. All seven canonical Story 4.7 blocks remain binding; reuse practice/source/session behavior.

## Boundaries & Constraints

**Always:** Server capability selects Home, no student mode switch. Default native/Docker stays labelled saved playback, key/provider/ledger-free. Capability grants no authority; 4.5/4.6 gates remain mandatory. Missing setup fails visibly, no substitution.

Capture File/choices/ack once. Reselection resets ack, including the same file; stale/cancelled pickers cannot revive ended state. Browser format/10MiB/SHA256 assists registration only. Register before one upload; observe typed preparation phases, no invented progress. Polls admit nothing; server clocks/expiry govern.

Consume initial continuation once before POST, binding current startup/session/instance/preparation/source/lease. Double activation, replay/remount, late replies and ending cannot resend or publish into newer state. Backend dedup remains independent. SourceReady busy preserves snapshot/settings/ack; only manual retry admits a distinct failed function attempt without reupload/extraction. Lost replies get safe read-only recovery where supported, never blind replay/queue/automatic admission.

Release File after accepted extraction/final rejection/ending. Memory only; fixed registered settings require New session. Clear all browser working state/continuations/polls before awaiting end. Cancel/Escape preserves pending work/focus. Heartbeat/wake/lease rules also cover preparation/generation. Reload restores nothing; expiry/restart clears unavailable state. Costs remain untouched.

Accept complete typed current results with matching identity/settings/attempt/sources. English messages distinguish actual own/saved operations. Preserve practice/background relevance/Home/Continue/inert original sources/UI rules. Navigation/practice/source/restart never generates.

**Never:** Real provider/account/key access, paid calls, real ledger setup, private/final-demo PDFs, push, redesign, second owner/controller, extra student step/mode/key/password form, OCR/repair/refill/fallback. Owned fixtures, isolated numeric directories and fake transport only; external network denied. Missing platform/provider/quality proof stays pending; manual Epic review remains grouped.

## I/O & Edge-Case Matrix

| Given/When | Then |
|---|---|
| Four Summary choices/both practice languages/orders | One registration/upload/preparation/continuation; canonical results/sources |
| Changed/reselected/cancelled File picker | Fresh ack; no stale revival/extraction |
| Double activation/replay/late status/ending | At most once; no cross-session write/forced navigation |
| Registration/body/extraction/source failure/lost reply | Safe English failure; File release; no blind replay |
| SourceReady busy/generation failure; manual retry | Reuse source; distinct attempt; preserve practice |
| Setup/policy/budget or reduced/zero/malformed result | Useful guidance/actual counts or atomic rejection; no fallback |
| Source/Home/navigation/practice | Same progress/focus; zero generation/source fetch |
| Cancel/confirm/reload/expiry/restart/wake | Cancel preserves; clear first; no old continuation/history |
| Built320px/zoom/keyboard/default dummy key | Approved accessibility/layout; saved remains independent |

</frozen-after-approval>

## Code Map

- `frontend/src/study/useStudySession.ts`: sole controller. Extend demo identity/phases; preserve epoch/focus/practice guards. Existing5s polling/10s timeout cannot cover30s upload/child or120s generation; heartbeat must run during busy work.
- `frontend/src/api/client.ts`: extend canonical no-store typed controls with register/raw PUT/status/cancel and bound generation intents; no retry.
- `backend/app/{main,sessions,contracts}.py`: additive capability from explicit service composition, no key/proof/ledger access. Registration supplies identity/lease; SourceReady read supplies document/intents. Keep owner/health.
- `frontend/src/{App.tsx,components/*.tsx,App.css}`: adapt Home/dialog/status/DocumentInfo/saved labels. Preserve Summary17px/1.8/68ch, mobile alignment/tokens/practice/source.

## Tasks & Acceptance

- [x] `backend/app/{contracts,main,sessions}.py`, `scripts/export_contracts.py`, schema/types: advisory startup capability.
- [x] `frontend/src/{api/client.ts,study/useStudySession.ts}`: staged startup, one-shot/recovery/File cleanup, dynamic results and lease guards.
- [x] `frontend/src/{App.tsx,components/*.tsx,App.css}`: upload/disclosure/status/errors/fixed settings/confirmation; preserve design.
- [x] `backend/tests/test_own_pdf_journey.py`, `frontend/tests/own-pdf.spec.ts`, test-only server: real preparation/fake generation; matrix instrumentation/regressions.
- [x] `README.md`, `deployment/context-files.json`, evidence/sprint/spec/log: affected built native/container verification and mandatory review; one local commit.

**Acceptance:** Given built fixtures, when the matrix runs, then canonical behavior passes; missing real/platform/user proof stays pending. Given default/dummy-key startup, when studying, then live/accounting dependencies remain inactive.

## Implementation Notes

Implemented the existing-controller journey, advisory capability and offline built harness. Root audited the full diff and frozen matrix against executed cases. Integration exposed a pre-existing floating-point deadline comparison: absolute-bound comparison now preserves the original120s deadline without subtraction-rounding rejection; deterministic nextafter coverage added. File release uses WeakRef/GC evidence. See [dated verification](story-4-7-verification-2026-12-11.md); mandatory three-layer review and all direct patches completed. Final verification:100 affected backend/delivery checks and50 built browser cases passed; no new deferred defects. Existing real/platform/manual evidence remains pending.

## Spec Change Log

## Review Triage Log

All three mandatory layers completed before triage. Each finding is recorded before grouping; blind floor arithmetic is metadata, not a defect.

| ID | Verdict / evidence / route |
|---|---|
| B1 | medium — Default Playwright starts saved servers, yet includes own-PDF tests requiring fixture endpoints. Verified configuration and new test beforeEach; ordinary full test command is broken. Patch test-only fixture selection/config and harness commands. |
| B2 | medium — Unchanged intent/absent new attempt throws Unknown admission on every validation, even when POST never arrived. Existing tests lose only an already-admitted response. Patch confirmed non-admission to offer explicit retry without automatic POST. |
| B3 | medium — Preliminary GET failure occurs before lostIntent exists; validation clears error while initial continuation is already consumed and no Summary action exists on active Home. Patch retained failed-operation manual recovery. |
| B4 | medium — Flashcards status selects cardMessage whenever recovery is null, hiding global terminal preparation/setup messages. Navigating there after registration is supported. Patch visibility precedence; test across views. |
| B5 | medium — Flashcards button enables after registration, but ownFunction returns for empty documentId. Visible enabled action does nothing during preparation. Patch disabled/pending state until accepted source. |
| B6 | medium — Capability fetch has unmount cancellation only; a pending response leaves startup checking forever. Patch bounded discovery and safe unavailable guidance. |
| B7 | medium — Optional weak reference makes missing instrumentation indistinguishable from successful collection. Patch assertion that the observed weak reference originally pointed at the selected File, then assert collection. |
| B8 | medium — Existing late-generation test ends only after Continue enables, hence after acceptance. Patch held generation reply across confirmed ending/new startup and assert no revival. |
| B9 | medium — Reduced/zero cases cover Quiz only; malformed sources reject Summary before practice. Patch targeted Quiz/cards outcomes with accepted unrelated material/practice preserved. |
| B10 | medium — New wrapper launches a mutable tag without checking source/assets against current metadata. Root encountered native/image hash divergence outside this wrapper while sources changed, demonstrating this evidence risk. Patch current manifest/native asset verification and launch a verified immutable image ID. |
| E1 | medium — Same source-GET failure as B3; inspected consume-before-ownFunction plus empty-attempt validation. Patch with B3; preserve explicit-only retry. |
| E2 | high — Final preparation delay has no epoch check after loop exit; an ended/superseded startup can clear a new selectedFile and overwrite state. Patch same(epoch,active) immediately before exhaustion cleanup and test the held final delay. |
| E3 | medium — Same unbounded capability fetch as B6, verified no timer or timeout signal. Patch with B6. |
| V1 | medium — Preverified verification gap: own-PDF lost acknowledgements cover Summary, while saved Quiz/cards use separate logic. Patch function-parameterized admission-loss recovery with unchanged dispatch/source counters and retained Summary. |
| V-other | high — Verified retry routes validate only when uncertain. Preparation read catch exposes recovery=validate without uncertainty, producing a no-op; validateOwn also clears uncertainty while still-loading recovery can send a rotated generation on the next Check session. Patch validate-recovery routing directly, test preparation failure and loading→accepted GET-only recovery. |

| P1 | medium — Patch audit: starting cards newly overwrites retryFunction while retaining a global Summary retry message. After busy Summary and successful cards, Try again targets accepted cards and no-ops. Direct correction preserves the unrelated retry target; extend cross-view regression with cards success before retry. Route patch. |

| P2 | medium — Final Linux run passed44/45; the old-attempt timer accelerator also accelerated the new attempt and exhausted its reads before the real child finished. Trace showed the new File/session remained intact. Test-only timer restoration at the captured old final delay fixes the proof; no production deadline/poll changes. Route patch, native focused case passed. |

Groups B3/E1 and B6/E3 share roots; all remaining entries are distinct. All route to direct internal code/test patches, with no new product surface or intent/spec change. No new deferral is required.


## Verification

Final:100 affected backend/contract/delivery checks passed in3.15s; contract agreement, pinned build/lint, hashes and frozen intent passed. All45 own-PDF cases plus5 saved cases passed against the final verified Linux/arm64 image (44 initial own passes plus the corrected test-only final-delay case). No repeated whole-project suite. See dated evidence for initial failures, fixes, exact image binding and inherited evidence limits.

Run affected backend/contracts and built Playwright journey/saved regressions: counts/File lifecycle/races/errors/320px/zoom/focus/axe/reduced motion. Refresh hashes; verify linux/arm64 delivery. Reuse unchanged checks; distinguish unavailable platform/device/UJ-1/provider/quality/cleanup proof. No broad repeats/real calls.
