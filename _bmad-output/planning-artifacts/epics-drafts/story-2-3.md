---
epic: 2
story: "2.3"
status: approved-for-planning
dependsOn: ["2.1", "2.2"]
updated: 2026-12-01
---

### Story 2.3: See my quiz result, review answers and restart the same questions

As a student,
I want to see my completed Quiz result, review my answers and their original sources, and restart the same accepted questions,
So that I can understand mistakes and practise again without changing the previous result during review or requesting new material.

**Acceptance Criteria:**

**Given** the current attempt has an accepted set of N ≥ 1 questions from Stories 2.1–2.2,
**When** every accepted question has an explicitly confirmed answer and I follow the selected transition from final feedback to results,
**Then** the selected result surface shows C correct out of actual N and 100 × C / N percent, derived only from this attempt's locked answers and accepted answer keys,
**And** the final question retains the same immediate confirmed-answer feedback/source access before this transition, preserving the approved question flow,
**And** source-filtered/omitted questions never enter the denominator, draft/unconfirmed answers cannot complete an attempt, and duplicate confirmation cannot count twice or repeatedly complete it,
**And** displayed percentage uses a documented consistent display precision without changing exact correct/total counts or comparison logic,
**And** the result lists this attempt's incorrectly answered questions; an all-correct result has no invented wrong questions and an empty/invalid set never produces a score, percentage, divide-by-zero or fabricated success.

**Given** a completed result and its immutable confirmed answers,
**When** I review questions, including the listed wrong answers, and inspect their explanations/sources,
**Then** I can review the accepted question, my confirmed option, correct answer, reviewed explanation and original source references without editing an answer, altering the correct count or changing the result,
**And** the same existing source panel keeps contributing passages separately inspectable with filename/1-based physical page/highlighted original-language excerpt, without translated quotations or a factual-verification badge,
**And** source Close/Escape preserves the current review position, locked answers and result, restoring focus to the actual review/source trigger,
**And** review/source navigation reuses attached accepted records without generation, replacement questions, separate source-content fetching or a new attempt.

**Given** a completed Quiz in a still-valid session,
**When** I explicitly choose the existing restart-same-Quiz action,
**Then** only this Quiz attempt's draft/confirmed answers, position and result are cleared and a fresh app-owned practice-attempt identity/revision starts at the first unconfirmed question,
**And** the same accepted ordered questions, alternatives, answer keys, explanations and sources are reused without reloading/generating/refilling/reordering the set,
**And** PDF-session identity, fixed language/detail, acknowledgement, accepted Summary and unrelated function state remain intact; this is not New session and requires no new upload or acknowledgement,
**And** earlier-attempt answers/results are not retained as history or merged into the new score; delayed old-attempt confirmation/review callbacks cannot restore them,
**And** the first new question again requires explicit selection/Confirm before feedback and moves focus to its visible question/answer area, rather than exposing old answer selection or outcome.

**Given** the current result/review or a restarted attempt,
**When** I navigate through Summary/Home/Continue, cancel/confirm New session, return from uncertain wake or receive an expired/ended/unknown identity,
**Then** normal function navigation and Continue restore the same active result/review position or current new attempt without restart, answer mutation, lost progress or new content request,
**And** Cancel preserves the entire active Quiz state, while confirmed ending synchronously clears it with the other browser session state and invokes existing idempotent backend ending,
**And** current PDF-session/result/practice-attempt relevance is checked before every mutation; stale events cannot modify a newer restart/session, reopen old sources or force navigation,
**And** existing lease/wake checks apply before uncertain reuse; expiry/reload/close restores no results/answers/history and returns to empty startup as already specified,
**And** valid accepted Summary/Quiz state is preserved on unrelated failures, and local validity/control checks do not become provider/model/token/billing/budget requests.

**Given** the selected Quiz result/review/restart components and untrusted literal content,
**When** I use them on desktop/mobile, keyboard or assistive technology,
**Then** the existing selected Quiz visual identity and result/wrong-question/review/action treatment are reused; English interface labels remain distinct from selected-study-language explanations and original-language excerpts,
**And** at widths up to 540px result/feedback/notices/actions retain centred Quiz treatment while source excerpts stay left aligned, with usable 320px reflow, long text and zoom,
**And** meaningful labels, natural keyboard order, announced completion/result, 3px visible focus, source-dialog focus containment/restoration and 44×44px minimum touch targets are preserved,
**And** actual normal text meets 4.5:1 and large text/control/focus boundaries 3:1, outcome meaning is not colour-only and existing reduced-motion rules apply,
**And** typed content remains inert without executable HTML/Markdown, remote images/links or model-directed actions; no advanced statistics, mastery score, gamification, prior-attempt history, new mode selector or credential form is introduced.

**Given** reviewed accepted sets and clearly labelled owned boundary/failure fixtures,
**When** the end-to-end request → selection/Confirm → feedback/source → completion → review → restart flow is verified,
**Then** checks include N=8/C=6 displaying 6/8 and 75% with two wrong questions, accepted reduced totals such as nine valid questions rather than ten, one-question 0%/100% cases, all-correct/all-wrong sets and zero-usable rejection,
**And** tests prove no premature completion with an unconfirmed answer, no duplicate score increment, no answer/result edits during review, and no source/summary navigation resetting progress,
**And** repeated full attempts reuse the same set yet begin with cleared answers/result; events from a previous attempt cannot affect the new one, and no restart/review/navigation operation makes generation or source-content requests,
**And** tests cover both study languages and both Summary levels, original/multiple-source inspection, native and optional-Docker delivery, keyboard/screen-reader/mobile/zoom behaviour, Cancel/confirmed ending and expiry/reload without revival,
**And** scoring evidence is separate from Story 2.1's original-PDF correctness/support review and never treats a numeric Quiz score or location match as proof of factual support or learning gain,
**And** only Camilla's later-approved final demo PDF and reviewed saved sets qualify for final demo acceptance; test fixtures remain tests, logs/errors expose no study content/credentials/private paths, and no live model/actual PDF processing is performed by this saved-practice flow.

**Traceability:** Completes Quiz-context FR-10, FR-26 and FR-27, extends FR-13/FR-25 resumption/progress to result/review/restart, and preserves FR-8/FR-9/FR-19/FR-24/FR-28/FR-29/FR-37 and FR-11/FR-12/FR-34/FR-35 source/answer acceptance. Shared fixed-session/ending/late-result constraints under FR-3/FR-4/FR-5/FR-14/FR-15/FR-17/FR-18/FR-21 remain binding. Complete saved Quiz/Flashcards demo under FR-42 remains Epic 3. Applies NFR-1–NFR-5; AR-1–AR-4, AR-7, AR-13–AR-14, AR-19–AR-21, AR-24–AR-28, AR-31 in the current saved-practice scope; SR-1–SR-4; EV-3–EV-4, EV-6–EV-9; UX-DR5, UX-DR7–UX-DR8, UX-DR10–UX-DR14, UX-DR16–UX-DR25 for introduced Quiz/result/review/source/session states. Actual PDF/model/provider/cost behaviour remains Epic 4.

**Scope and sequencing:** Depends only on approved Stories 2.1–2.2 and their earlier prerequisites. Extend the existing one-controller Quiz state machine and selected result/review/restart surfaces; source matching, data contracts, accepted set, session authority and source panel are reused rather than independently redesigned. The completion transition extends Story 2.2's truthful last-question feedback checkpoint to its approved final result flow. No future Flashcards, backend live adapter or separate data model is required. Native startup remains available without Docker. Camilla's personal final-PDF selection/approval remains required before 1.2 implementation; no current prototype/synthetic content or story approval fulfils that condition.

**Review status:** Approved by Camilla on 1 December 2026 with all six criteria and proposed scope, preserving approved UX/PRD result/review/same-Quiz restart behaviour. This is the review snapshot; the canonical approved story is in [epics.md](../epics.md#story-23-see-my-quiz-result-review-answers-and-restart-the-same-questions). No app implementation/test evidence or final demo PDF is approved/produced by this planning decision.
