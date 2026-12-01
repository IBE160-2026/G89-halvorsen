---
epic: 3
story: "3.2"
status: approved-for-planning
dependsOn: ["1.3", "1.4", "1.5", "2.3", "3.1"]
updated: 2026-12-01
---

### Story 3.2: Practise recall with front-back cards and resume the same set

As a student,
I want to recall one card's answer before revealing it, inspect its original sources, navigate and restart the same set,
So that I can practise at my own pace and return after Summary or Quiz without losing my card position or other study progress.

**Acceptance Criteria:**

**Given** an active unexpired session with the selected approved demo document and accepted saved assets from Story 3.1,
**When** I open Flashcards from navigation or active Home Continue studying,
**Then** every route uses the same existing Flashcards function/set for that session; first arrival without accepted cards offers one explicit request action while navigation itself does not load/generate a set,
**And** the fixed nb|en language selects only its reviewed set, with no effect from Brief/Detailed and no requirement to request or finish Quiz before using cards,
**And** the typed saved-material operation reuses whole-structure validation before whole-card source filtering, publishing only a nonempty accepted set with complete sources/notices and app-derived actual total for the current attempt,
**And** a valid reduced set shows its real count and limitation/omission notice; missing/malformed/zero-usable data produces the existing concise Flashcards error/information and appropriate manual recovery without replacing another valid result,
**And** duplicate activation cannot admit duplicate work; loading names saved work actually performed and makes no PDF/parser/provider/model/token/billing/budget request or cost-file initialisation, even if a key exists.

**Given** a current accepted card is newly displayed,
**When** I read it and activate its flip/reveal interaction by click or keyboard,
**Then** only one card is shown at a time, initially on the front with its term/question; revealing shows the reviewed answer and its source controls on the back,
**And** the unrevealed answer and answer-side source controls are not exposed as visible/operable content or assistive-technology reading targets on the front; this is ordinary recall UI, not a claim of tamper-proof answer secrecy,
**And** front/back state is communicated accessibly, required actions work without hover and flip/source controls remain independently keyboard-operable without invalid nested controls or source clicks accidentally flipping the card,
**And** answer text uses the session language, original excerpt/filename language is preserved, and typed text/markup cannot execute HTML/scripts/Markdown, fetch remote images/URLs or alter settings/actions,
**And** there is no answer grading, mastery rating, score, adaptive selection or advanced tracking in the card interaction.

**Given** a nonempty accepted set with N actual cards,
**When** I use Previous/Next, reach the end or explicitly restart the same set,
**Then** the counter and bounds use current/actual total, including reduced and one-card sets, and every newly displayed card starts on its front even if it was previously revealed,
**And** the selected end/restart surface follows the final card using the existing approved flow; it claims no mastery or learning gain,
**And** restart returns to the first card's front with the same ordered accepted cards/answers/sources, without generation, source-content fetching, refill, reordering or a new PDF session,
**And** only the card position/reveal/end state resets; fixed document/language/detail/acknowledgement, accepted Summary and Quiz draft/locked answers/result/review state remain intact,
**And** app-owned round/view relevance prevents old flip/navigation/source callbacks from restoring a previous round's reveal/end position; no previous-round history or ratings are retained.

**Given** a revealed card and its attached accepted source records,
**When** I open View source and close it, or leave for Summary/Quiz/Home and return to Flashcards,
**Then** source opening shows each original contributing passage in the existing panel with filename, 1-based physical page and highlighted original-language text, without a new source-content request, quotation reconstruction or factual-verification badge,
**And** closing the source panel with Close/Escape preserves the same card position and its revealed answer, restoring focus to the actual invoking source control,
**And** returning from Summary or Quiz, including via Home Continue, preserves card position but shows its front; this function-return rule is distinct from source-close preserving the back,
**And** Home Continue returns to the last learning function with that function's specified state, and visiting cards never mutates a Quiz draft, locked answer, result or restarted attempt,
**And** the same current session/set/card associations guard every action; navigation/source inspection does not cancel valid pending function work, clear accepted caches or force navigation on a later result.

**Given** card practice and the existing session ending/lease/error contracts,
**When** a request fails, manual Try again starts, New session is cancelled/confirmed, wake requires validation or expiry/late results occur,
**Then** accepted cards/position and unrelated valid Summary/Quiz state survive failed/retried operations; another appropriate request requires explicit Try again rather than automatic retries/repair/refill or wrong-language/live fallback,
**And** Cancel preserves the active PDF/choices/acknowledgement and current practice, while confirmed ending synchronously clears browser card/source/progress state with the rest of the session before awaiting existing idempotent backend ending,
**And** server-owned lease/heartbeat/wake rules apply before uncertain reuse; expired/unknown/ended state returns empty startup and reload/close restores no cards or practice history,
**And** current session/function-attempt/set/round relevance is checked before mutation, preventing stale results from repopulating an ended/new session or overwriting a newer card round,
**And** the original device file and approved shared assets are untouched, ordinary logs/errors expose no study content/credentials/private paths, and no separate session store or persistent card-progress cache is added.

**Given** the introduced card/request/answer/source/end/restart states,
**When** I operate the selected UI on desktop/mobile, keyboard or assistive technology,
**Then** the approved soft Flashcards canvas, single white rounded front/back card, actual counter, Previous/Next, answer-side source link and matching end/restart treatment follow DESIGN/EXPERIENCE without a new visual direction,
**And** at widths up to 540px card prompts/answers/help/counts/notices/actions and short status/error boxes use the selected centred treatment while original source excerpts stay left aligned; 320px reflow, long text and zoom work without horizontal page scrolling,
**And** meaningful native action labels, natural keyboard/reading order, announced reveal/loading/error states, 3px visible focus and 44×44px minimum touch targets are preserved; source dialogs contain/restore focus using the existing pattern,
**And** normal text meets 4.5:1 and large text/control/focus boundaries 3:1, meaning is not colour-only, and existing reduced-motion rules apply without adding decorative flip animation,
**And** interface labels remain English, answers use selected study language and filenames/excerpts remain original, with concise student-facing failures instead of technical keys/schema details.

**Given** reviewed accepted assets and clearly labelled owned positive/negative fixtures,
**When** integrated request → recall/reveal → sources → navigation/end/restart and cross-function checks run,
**Then** coverage includes both languages and both Summary levels, all actual card positions, one-card/reduced sets, newly displayed front state, return-from-Summary/Quiz showing the front, source-close preserving the back, and same-set restart without content calls,
**And** both Summary → Quiz → Flashcards and Summary → Flashcards → Quiz orders preserve existing content/practice; no Quiz completion is required to start cards and no card action changes Quiz confirmations/results,
**And** malformed structures reject before filtering, any invalid reference removes its whole card, valid subsets have honest totals/notices, and zero-usable/missing sets never become empty practice or synthetic success,
**And** tests cover repeated clicks, stale result/flip events, retry preservation, Cancel/confirmed New session, expiry/wake/reload without revival, hostile literal text, focus/keyboard/screen-reader/mobile/zoom and native/optional-Docker delivery,
**And** recorded behaviour/accessibility findings remain separate from Story 3.1's original-PDF correctness/support review; only Camilla's later approved final PDF/sets qualify as final material, not fixtures or prototypes,
**And** this story does not declare full FR-42 demo/README/platform/observed-UJ-1 acceptance complete; the combined saved-demo handoff is reviewed separately before Epic 3 closure, and real PDF/AI integration remains Epic 4.

**Traceability:** Implements runtime FR-7, FR-30, FR-31, FR-32 and FR-33, extends FR-3 cross-function content/progress retention and uses FR-37/FR-11/FR-12/FR-34/FR-35 validated-card/source behaviour. Fixed-session/ending/late-result rules under FR-4/FR-5/FR-14/FR-15/FR-17/FR-18/FR-21 remain binding, and existing Quiz FR-13/FR-24–FR-27 behaviour is preserved. Contributes to full saved-demo FR-42 without closing it here. Applies NFR-1–NFR-5; AR-1–AR-4, AR-7, AR-13–AR-14, AR-19–AR-21, AR-24–AR-28, AR-31 for the current saved scope; SR-1–SR-4; EV-3–EV-4, EV-6–EV-9; UX-DR5, UX-DR7–UX-DR9, UX-DR12–UX-DR14, UX-DR16–UX-DR25 for introduced card/source/shared-session states. Full UJ-1/delivery acceptance and live evaluation remain distinct follow-up.

**Scope and sequencing:** Depends only on approved 1.3–1.5/2.3/3.1 and their earlier prerequisites. Add the Flashcards view/reveal/navigation/end state to the one existing React controller, reuse the canonical accepted-set service and source/status/New session components, and keep the selected UX. All card operations work independently of a future combined-demo acceptance task or live generator; they require neither a separate backend design nor another session-state owner. Native startup stays usable without Docker. Camilla's later personal final-PDF approval before 1.2 implementation remains binding, and synthetic fixtures remain labelled tests only. No actual PDF processing, provider calls, billing or runtime model integration is introduced.

**Review status:** Approved by Camilla on 1 December 2026 with the seven criteria/scope unchanged. This is the review snapshot; the canonical approved story is in [epics.md](../epics.md#story-32-practise-recall-with-front-back-cards-and-resume-the-same-set). No card UI/code, final PDF/assets or app evidence is approved/produced by this planning decision.
