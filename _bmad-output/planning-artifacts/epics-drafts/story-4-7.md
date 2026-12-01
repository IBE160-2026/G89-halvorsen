---
epic: 4
story: "4.7"
status: approved-for-planning
dependsOn: ["1.4", "1.5", "2.3", "3.2", "4.2", "4.3", "4.6"]
updated: 2026-12-01
---

### Story 4.7: Start from my PDF and continue through the same temporary study journey

As a student,
I want one Generate Summary action to prepare my acknowledged PDF and request its summary, then let me explicitly request and practise Quiz and Flashcards,
So that I can study my own material through the approved interface with truthful status, inspectable sources and preserved progress.

**Acceptance Criteria:**

**Given** ordinary empty Home and an explicitly configured, separately authorised live backend,
**When** I select one PDF, Norwegian Bokmål or English, and Brief or Detailed,
**Then** the existing illustrated Home/upload/labelled-choice layout provides visible concise external-AI sharing restrictions and temporary-session information, with an initially unchecked acknowledgement tied to this selected upload,
**And** Generate Summary stays disabled until file, choices and active acknowledgement exist; changing/reselecting the file before acceptance resets acknowledgement, while cancelled selection cannot restore an ended session or bypass a required fresh acknowledgement,
**And** frontend format/10 MiB checks assist only: actual format, password, byte/page/text/resource and source eligibility decisions remain backend-owned, with no browser extraction, external token/content check or file-derived authority,
**And** the controller captures the current startup intent and fixed choices once; after session registration another PDF/language/detail uses confirmed New session rather than editing active settings,
**And** default native/optional-Docker startup remains labelled saved playback; a host key alone cannot enable live requests, and unavailable own-PDF/fresh-generation capability uses existing demo information/setup errors without a student mode switch, key form or silent adapter substitution.

**Given** a complete acknowledged own-PDF startup form and one explicit Generate Summary activation,
**When** the single existing React controller runs the staged preparation protocol,
**Then** it first registers app-owned session/preparation-attempt identity, then sends only that registered bounded upload and observes the parent's immediately started preparation through typed read-only local status,
**And** it uses the canonical API/types rather than an alternative session owner or browser task queue, with no separate extraction button, additional generation confirmation, SSE requirement or raw full-page source endpoint,
**And** duplicate activation/effect replay/rerender cannot register repeated work or upload another body; backend duplicate/admission checks remain required in addition to disabled UI controls,
**And** status reflects actual Checking PDF or Extracting text phases and truthful terminal metadata; polling starts no extraction/generation, shows no invented percentage/time estimate and does not renew an expired identity,
**And** the 30-second upload clock including pre-body admission, separate 30-second child clock and server SourceReady/resource-cleanup gates remain authoritative; slow reads or progress cannot restart them,
**And** the browser File is retained only for required current preparation/manual recovery, then released on accepted extraction, final rejection or ending; no file/text/progress is written to persistent browser storage, caches or ordinary logs.

**Given** a typed SourceReady outcome after full source/resource acceptance and cleanup,
**When** the still-current startup intent considers the initial Summary continuation,
**Then** the controller checks current session/preparation intent, source identity and server lease outcome and consumes its continuation once before requesting exactly one initial Summary attempt through Story 4.6,
**And** repeated/out-of-order status replies, remount/effect replay or duplicate callbacks cannot consume it again; worker completion and read-only status endpoints grant no generation authority, and only the separately guarded current browser intent can dispatch the continuation, with backend duplicate rejection independently required,
**And** an ended/expired/superseded startup or a replaced source cannot send a continuation or mutate newer state; the backend still rechecks acknowledgement/context/policy/cost and durably reserves before any transfer,
**And** if another operation wins the heavy slot after SourceReady, the accepted snapshot/choices/acknowledgement remain available and only manual Try again may request the failed Summary, without reuploading/reextracting or polling for automatic admission,
**And** failed/lost registration, upload or generation responses do not cause blind replay; show a safe detected failure or read-only known-attempt status where supported, with useful explicit recovery and existing backend abandoned-attempt cleanup,
**And** Generating summary is shown only for the actual generation operation, ending on accepted completion/failure; source-ready or an eligible request alone is never presented as a completed Summary or proof that content was sent.

**Given** a timely complete accepted Summary or an active session with another pending/accepted function,
**When** I read it, open Quiz/Flashcards, inspect sources or continue from active Home,
**Then** the controller accepts only the current typed complete result/sources/notices and uses the existing inert Summary/source components at the fixed language/level, with original-language excerpts and individually inspectable contributing references,
**And** navigating to an unrequested Quiz or Flashcards view offers the existing explicit request action; navigation alone generates nothing, and each explicit function request uses the same accepted PDF snapshot/acknowledgement with no new upload/extraction or dependency on completing the other practice function,
**And** accepted sets resume from React memory without another content request; Summary detail affects neither cards, Quiz nor wrong-answer explanations, and counts/scores use the actual accepted set size,
**And** Quiz retains explicit Confirm answer, locked answers, draft/current position, wrong-answer explanation/sources, C/N and 100×C/N, review and same-set restart; Flashcards retain front-first recall, position, answer-side sources and same-set restart without grading/mastery/history,
**And** source close preserves reading/practice including a revealed card back, while function return preserves card position and shows its front; source panels/restarts/answer confirmation never generate or fetch separate source content,
**And** navigation leaves valid pending function work relevant and completion never forces navigation or clears another function's practice; active Home keeps read-only settings and Continue studying returns to the last learning view under the existing focus rules.

**Given** document/preparation/generation failure, an accepted limited result or unavailable live setup,
**When** the current operation finishes or manual recovery is chosen,
**Then** the existing document-error/generation-error/nonblocking-notice/demo-information patterns show the detected reason and useful next action in English, end loading and keep other accepted material/progress available,
**And** unsupported/damaged/password/insufficient-or-unreliable-text errors follow backend evidence without a password field, OCR/repair, inferred scan or blanket rejection for graphical omissions/unknown full coverage; another PDF uses New session,
**And** accepted reliable text can carry only known omission classes/physical pages, and a valid reduced card/Quiz subset carries its actual count/notice; malformed/invalid Summary/zero-item failures never expose invalid fragments or an empty scored Quiz,
**And** manual Try again targets only the failed operation with a distinct attempt and required current data/acknowledgement; after accepted extraction, generation retry reuses the snapshot rather than the released File, while any required fresh file selection uses the ordinary upload controls and fresh acknowledgement,
**And** setup/policy/budget problems offer available material/setup guidance rather than implying repeated generation fixes configuration; no automatic retry/repair/refill, alternate language/route, hidden queue or fallback demo success is introduced,
**And** messages/telemetry contain no raw parser/provider errors, private paths, credentials, prompts/source content or financial/schema internals; schema/location acceptance is never labelled factual verification, complete-PDF coverage or proven learning benefit.

**Given** current preparation/polling/continuation/generation or accepted learning state,
**When** I cancel or confirm New session, navigate away within the app, reload/close, or return after a possible lease expiry,
**Then** the shared confirmation explains loss of PDF/content/progress; Cancel/Escape preserves the session and valid pending intent/work and restores focus, while confirmation synchronously invalidates and clears browser identity/File/choices/acknowledgement/content/practice/continuations/polls before awaiting backend ending,
**And** browser cancellation/response handlers cannot restore cleared state, continue an old Summary or publish into a new session even when end delivery fails; backend invalidation/cancellation/copy cleanup and incurred-cost accounting remain its responsibility,
**And** the empty Home permits stopping without another upload; subsequent startup requires fresh file/choices/acknowledgement, including for the same device file, and the original file is unaffected,
**And** existing text-free local heartbeat every 60 seconds and server-owned 30-minute lease/wake checks apply independently of typing; blur alone does not end a session and server work cannot renew itself,
**And** expiry/unknown-session/backend-restart outcomes clear unavailable browser working state rather than restoring ordinary history; reload/close restores no PDF/content/progress, with no promise of timed erasure by suspended JavaScript or stopped provider billing,
**And** original source working copies follow the existing five-second release/31-minute orphan-cleanup rules while the service operates, and no client action resets/deletes the persistent numeric project cost state.

**Given** the integrated built frontend and backend with owned labelled source/candidate fixtures and an in-process fake provider transport,
**When** the own-PDF journey is verified without real external calls,
**Then** checks exercise all four Summary choices, both languages for cards/Quiz, both Summary → Quiz → Flashcards and Summary → Flashcards → Quiz orders, source inspection and active Home/Continue, using the existing practice/focus assertions rather than duplicating an entire QA framework,
**And** instrumented tests prove one registration/upload/preparation and one initial Summary continuation per current startup, explicit later function requests, no generation from status/navigation/practice, and no cross-session writes after double click/effect replay/late status/reload/confirmed ending,
**And** failures at registration/body/extraction/source-ready/generation/publication, busy after SourceReady, missing setup, reduced sets, zero items, malformed sources, manual retry and cancelled/confirmed ending verify actual visible status, File release and accepted progress preservation; provider and real-ledger calls remain zero,
**And** changed/affected surfaces preserve approved tokens/logo/type/layout, Summary 17px/1.8/max 68ch, active Home action dimensions and source reader; check 320px reflow, ≤540px centred Quiz/cards/status with Summary/source text left aligned, long text and zoom,
**And** native labels/keyboard order, meaningful status announcements, ≥44×44px targets, 3px visible focus, dialog trap/Escape/actual-trigger return, text/control contrast and reduced motion are tested in the built app, with real-device/screen-reader/observed UJ-1 evidence recorded honestly as verified or pending,
**And** native macOS/Windows and affected optional-Docker checks are distinguished, and the default saved demo remains provider/key/account/token/budget/ledger-free even with a dummy host key; fixtures are not Camilla's final demo PDF, real provider/quality/cost proof or completion of full live evaluation.

**Traceability:** Integrates FR-1/FR-2/FR-38–FR-41/FR-43 own-PDF preparation, actual FR-39 status and FR-44/FR-45 acknowledgement over Story 4.6's FR-46 gates. Preserves FR-3–FR-15/FR-17–FR-19/FR-21/FR-24–FR-37 learning/session/source semantics and FR-42 independent saved playback. Applies NFR-1–NFR-5; AR-1–AR-4/AR-11/AR-13/AR-14/AR-17/AR-19–AR-21 and AR-24–AR-31, especially AD-17 browser-owned one-shot continuation; existing provider/context/accounting gates AR-8–AR-12/AR-22–AR-23 remain mandatory. SR-1–SR-4, EV-4/EV-6–EV-9 and applicable UX-DR1–UX-DR25 govern changed integration surfaces. Actual full live matrix/semantic quality/time comparison/provider/account/platform evidence is not established by fixture integration.

**Scope and sequencing:** Depends only on approved 1.4/1.5/2.3/3.2/4.2/4.3/4.6 and earlier prerequisites. Extend the existing startup/controller/typed client and reusable status/error/learning components over the approved preparation and generation services; no new backend owner, state architecture, product mode, UI redesign or future evaluation component is required for local integrated tests. Reuse existing practice/source checks and verify newly connected behaviour, failures and affected UX. Actual provider calls require separately applicable material/spending/configuration authority and verified gates, not story approval or a key's presence. Native startup remains available and Docker optional; Camilla must personally choose/approve the final demo PDF before Story 1.2 implementation. Drafting performs no file processing, UI/code implementation, app/platform/provider test, real ledger/account access, model/token call, purchase or publication.

**Review status:** Approved by Camilla on 1 December 2026 with all seven acceptance blocks and proposed scope unchanged. The canonical approved story is in [epics.md](../epics.md#story-47-start-from-my-pdf-and-continue-through-the-same-temporary-study-journey). This records planning approval, not a built/tested journey, selected final demo PDF, verified account/provider/material facts or transfer/spending authority.
