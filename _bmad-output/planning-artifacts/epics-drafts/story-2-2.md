---
epic: 2
story: "2.2"
status: approved-for-planning
dependsOn: ["1.3", "1.4", "1.5", "1.6", "2.1"]
updated: 2026-11-28
---

### Story 2.2: Answer saved quiz questions with explicit confirmation and source feedback

As a student,
I want to request the saved Quiz for my session, answer one question at a time and explicitly confirm before seeing feedback and original sources,
So that I can test understanding and continue the same locked attempt after checking an explanation or visiting Summary.

**Acceptance Criteria:**

**Given** an active unexpired session with accepted Summary and the approved saved Quiz assets/contracts from Story 2.1,
**When** I open Quiz from the top menu, the Summary-to-Quiz route or active Home Continue studying,
**Then** every route opens the same existing Quiz function/attempt rather than creating a post-Summary question set or a new practice mode,
**And** the first visit with no accepted Quiz offers one explicit Quiz request action; navigation alone does not request or generate a set,
**And** an existing accepted Quiz is resumed at its current question with draft selection and locked answers preserved, without a new content request,
**And** the session language selects only its matching saved set; Brief/Detailed does not alter questions or wrong-answer explanations,
**And** only the final demo PDF Camilla later selects/approves and its reviewed sets may supply real demo content; synthetic fixtures are labelled tests rather than accepted material.

**Given** I explicitly request a not-yet-available saved Quiz,
**When** the existing controller/session service admits and completes that function attempt,
**Then** it uses the canonical Story 2.1 types and strict whole-shape-before-item-source validator, publishing the complete accepted questions/explanations/original sources/notices atomically for the current session/attempt,
**And** repeated activation cannot admit duplicate work; only a nonempty valid set becomes practice material, with its actual count and any applicable reduced-set notice,
**And** a missing/malformed/zero-usable set or unavailable local operation ends truthful saved-loading status with the existing concise Quiz error/information treatment, preserving accepted Summary/Quiz material and practice state,
**And** another appropriate failed-operation attempt requires explicit Try again, with no automatic retry/repair/refill, other language/level substitution or synthetic success; configuration/asset errors are not presented as fixed by repeated generation,
**And** the path performs no PDF upload/extraction/provider/model/token/billing/budget call or live cost-file initialisation, even if the environment has a key; saved loading is not labelled as live AI generation.

**Given** a current unconfirmed question from the accepted set,
**When** I select one of its four separate alternatives and then activate Confirm answer,
**Then** selection alone shows the selected state without correctness, explanation or answer-revealing source controls; Confirm remains unavailable/neutral until a choice exists,
**And** explicit confirmation locks the selected answer once for this attempt and immediately displays English-labelled correct/incorrect feedback,
**And** an incorrect answer reveals the correct option, the reviewed short explanation of the mistake/correct answer in the fixed study language, and source access from the accepted payload,
**And** repeated Confirm cannot change a locked answer, count it twice or create another attempt, while unconfirmed choices remain editable,
**And** displayed content uses inert typed components and app-owned question/option associations; filenames/text/markup cannot execute HTML/scripts, load remote content or change choices, rules or actions.

**Given** at least one displayed question and any draft or confirmed answers,
**When** I use question navigation, visit Summary/Home or return through Continue studying,
**Then** Next question advances only after the current question's feedback, earlier confirmed questions remain reviewable with immutable answers/feedback, and current/actual-total progress uses the accepted set size rather than assuming ten,
**And** the same current question, unconfirmed draft choice, previous locked answers and accepted set remain in the single React session/controller state; navigation never restarts an attempt or requests another set,
**And** publication of a valid pending function result while another view is selected does not force navigation or erase this practice state,
**And** at the last confirmed question the current feedback and actual N/N position remain available with only working navigation; result/review/restart presentation is a subsequent story, without a fabricated score, empty scored Quiz or nonworking finish/result control,
**And** this incremental question/feedback loop can be exercised without a later result page, Flashcards or live generator; those final v1 requirements remain in the plan.

**Given** feedback with one or more accepted original source records,
**When** I open View source and close it with Close or Escape,
**Then** the existing selected panel presents each contributing filename/physical page/original-language highlighted excerpt separately using attached original segments, without translation, reconstruction or a factual-verification badge,
**And** I return to the same question/selected locked answer and feedback with focus restored to the actual trigger; source inspection neither confirms an unconfirmed answer nor mutates progress,
**And** opening/closing uses existing session-validity checks and accepted memory data without new source-content fetching or generation,
**And** whole-question exclusion for any invalid reference, complete-reply rejection for malformed structure and zero-usable failure remain enforced before the practice view; the UI cannot repair a missing citation or retain the unsupported question.

**Given** the existing session ending/lease rules and any pending saved Quiz operation,
**When** New session is cancelled/confirmed, expiry is acknowledged, a wake requires validation or a late/duplicate/wrong-session response arrives,
**Then** Cancel preserves the accepted Quiz, draft/locked answers, position and Summary; confirmed ending synchronously clears Quiz identity/content/progress alongside all browser session state and invokes idempotent backend ending,
**And** current session/function-attempt/result associations are checked before every mutation; stale responses cannot repopulate an ended/new session, change locked answers or force navigation,
**And** the existing heartbeat/wake gates apply without server work renewing itself; expired/unknown/ended identity returns to empty startup and reload/close restores no Quiz/answer history,
**And** failure or manual retry never clears valid accepted practice merely because an operation starts, and ordinary logs/errors reveal no question/excerpt/answer content, credentials or private paths,
**And** no competing session store, permanent attempt history, active-session choice editor, app mode selector or credential form is added.

**Given** the introduced Quiz request/question/confirmation/feedback/navigation/source states,
**When** integrated positive/negative and accessibility checks exercise the saved flow,
**Then** tests cover both languages and both Summary detail choices, correct/incorrect/unconfirmed answers, repeat confirmation, draft resumption, locked earlier answers, actual reduced-set counts, multiple sources, native and optional-Docker delivery and both Summary-to-Quiz entry/resumption routes,
**And** negative tests cover malformed structures before filtering, bad-reference whole-item omission, zero-usable sets, missing variants, duplicated clicks, stale results, manual retry preservation, Cancel/confirmed ending and expiry/reload without revival,
**And** the selected Quiz canvas/tokens, four separate rounded answer boxes, tinted selection, neutral disabled Confirm and labelled feedback follow DESIGN/EXPERIENCE; at widths up to 540px prompts/options/help/progress/feedback/notices/actions are centred while source excerpts remain left aligned,
**And** native labelled answer controls, natural keyboard/reading order, contained/restored source-dialog focus, announced statuses, 3px visible focus and 44×44px minimum touch targets remain usable with long text/zoom/screen readers and 320px reflow without horizontal page scrolling,
**And** actual rendered text/control/focus states meet the existing 4.5:1 normal-text and 3:1 large-text/control/focus targets, with reduced-motion treatment of the existing transition and outcomes labelled beyond colour,
**And** evidence separates automated behaviour checks from manual original-PDF correctness/source-support review and observed use, without treating fixtures as final demo material or a location match as semantic proof.

**Traceability:** Implements the question/feedback/runtime portions of FR-8, FR-9, FR-13, FR-19, FR-24 and FR-25, with FR-28/FR-29/FR-37 accepted-set behaviour and source inspection under FR-11/FR-12/FR-34/FR-35. Preserves fixed choices, state/late-result/ending rules under FR-3/FR-4/FR-5/FR-14/FR-15/FR-17/FR-18/FR-21 and contributes to later complete saved-demo FR-42. FR-10/FR-26/FR-27 result/review/restart completion remains a subsequent Epic 2 story. Applies NFR-1–NFR-5; AR-1–AR-4, AR-7, AR-13–AR-14, AR-19–AR-21, AR-24–AR-28, AR-31 within the saved practice scope; SR-1–SR-4; EV-3–EV-4, EV-6–EV-9; UX-DR5, UX-DR7–UX-DR8, UX-DR10, UX-DR12–UX-DR14, UX-DR16–UX-DR24 and the Quiz confirmation/source/resumption subset of UX-DR25. UX-DR11 completion/results remain later; real PDF/model/provider/cost controls remain Epic 4.

**Scope and sequencing:** Depends only on approved 1.3–1.6 and 2.1 and their earlier prerequisites. Extend the existing typed local saved adapter/session service and one React controller with the Quiz question/answer state machine, request action and existing source/error components. Accepted set contracts/validation from 2.1 are reused, not redefined. The selected Quiz/source UX is preserved. This story delivers the complete per-question confirmation/feedback/navigation/resumption loop; the separate result/review/restart story extends it without becoming a prerequisite for this loop to work. Native startup remains usable without Docker. Only Camilla's later-approved final demo PDF may supply final material; no document or synthetic content is approved by this story decision. No actual PDF processing or AI calls are introduced.

**Review status:** Approved by Camilla on 28 November 2026 with all seven criteria/scope, retaining the approved confirmation/locked-answer/source-reference/progress UX. This is the review snapshot; the canonical approved story is in [epics.md](../epics.md#story-22-answer-saved-quiz-questions-with-explicit-confirmation-and-source-feedback). No implemented Quiz, app tests or final demo PDF is approved/produced by this planning decision.
