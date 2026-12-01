---
epic: 1
story: "1.4"
status: approved-for-planning
dependsOn: ["1.1", "1.2", "1.3"]
updated: 2026-11-28
---

### Story 1.4: Choose fixed demo settings and read the matching saved summary

As a student,
I want to choose the approved demo PDF, study language and Summary detail on Home and open the matching saved Summary in a temporary session,
So that I can read the material, return through Home and finish safely without an API key or actual PDF/AI processing.

**Acceptance Criteria:**

**Given** the running app from Story 1.1, Camilla's separately approved final PDF/accepted assets from Story 1.2 and the local session service from Story 1.3,
**When** I open empty Home,
**Then** the selected white Home card on the neutral canvas offers the predefined approved PDF within the existing PDF-selection area, labelled Norwegian Bokmål/English and Brief/Detailed choices, visible temporary-session information and unchecked acknowledgement,
**And** the document choice uses the canonical app-owned demo asset reference rather than treating an arbitrary uploaded file or filename match as the approved document,
**And** the page clearly labels saved playback and explains that own PDFs/fresh generation require separately configured live operation, without a mode switch, credential form or silent fallback,
**And** external-processing/material restrictions remain visible and accurate: the current demo loads pre-saved material without external processing; live use sends extracted text externally and excludes sensitive/confidential/non-permitted material, without unsupported storage/training/deletion promises,
**And** selecting an unsupported own-file action explains the demo limitation without uploading/reading/extracting its PDF contents or substituting another document; synthetic test files are not offered as final demo material.

**Given** no active session and my startup selections,
**When** document, language, detail or acknowledgement changes and I activate Generate Summary,
**Then** Generate Summary is available only with the approved document, both explicit choices and active acknowledgement for that document selection; a new document-selection instance resets acknowledgement,
**And** one React session/startup controller sends one explicit local start intent through the typed API client to the existing session service and saved-material operation, with current session/attempt identity tracked before saved loading can publish,
**And** repeated activation cannot admit duplicate sessions/attempts, the service's fixed choices cannot be edited after admission, and later changes use confirmed New session,
**And** visible loading announces only the saved work actually running, such as Loading saved summary, ending on completion/failure; it never claims runtime Checking PDF, Extracting text or live Generating summary when those operations did not run,
**And** this flow starts no PDF upload/parser/model/provider/token/budget request or cost-file initialisation, even when the host environment contains a key.

**Given** the current start attempt returns a complete accepted saved Summary with attached verified sources/notices,
**When** the controller accepts it for this unexpired session,
**Then** Summary shows only the matching nb|en and brief|detailed variant, the filename/fixed choices, clear headings/key concepts/explanations and honest saved-demo information,
**And** the selected white reading card uses the Summary canvas, original type family, 17px/1.8 reading text, maximum 68ch, 20px paragraph rhythm and left-aligned reading/notices,
**And** typed headings/prose/lists/controlled emphasis render through inert components: literal code/markup, filenames and instruction-like text cannot execute HTML/scripts/Markdown, load images, request URLs or alter app settings/actions,
**And** original source segments remain attached in memory without translation/fabricated references or a new source-content fetch; the later source-panel story will complete View source interaction, and this checkpoint exposes no nonworking source controls,
**And** starting initially opens Summary; later acceptance while I am viewing another implemented view does not force navigation, discard accepted content or regenerate it.

**Given** missing/rejected saved data, full capacity, a failed local request or a delayed/duplicate/wrong-session response,
**When** the controller handles the service outcome,
**Then** it shows the existing concise information/error treatment with a reason and applicable manual recovery, ending the loading indicator without fabricated success, invalid fragments, a different variant or live substitution,
**And** any already accepted valid material and reading state in the active session remain intact while a failed attempt is pending/retried; only explicit Try again requests another appropriate attempt,
**And** backend structure/source acceptance remains mandatory; any invalid new Summary reference withholds the whole new Summary,
**And** current identity/attempt/expiry is checked before every state mutation, so a stale callback cannot change an ended/new session, restore settings/acknowledgement or force navigation,
**And** failures do not expose provider keys, raw content/private paths or technical schema/reason-code jargon; configuration/asset problems are not presented as fixable by repeatedly trying generation.

**Given** an active Summary session,
**When** I visit Home, Continue studying or New session,
**Then** active Home replaces the startup form with read-only filename/fixed settings and the selected Continue studying/New session actions; Continue returns to the accepted Summary without loading/generating it again and moves focus to its visible destination,
**And** New session is visible from active Home and beside the document information on Summary, using one shared confirmation explaining lost working material/progress and preservation of the original device file,
**And** Cancel/Escape preserves PDF choice, fixed settings, acknowledgement, accepted Summary and reading state, and restores focus to the actual trigger,
**And** confirmation synchronously invalidates/clears browser identity/material/progress before awaiting the idempotent service end request, returning ordinary empty Home without requiring another PDF,
**And** a later cancelled/rejected selection or unreachable/delayed end response cannot restore the ended session; a fresh start requires fresh document/settings/acknowledgement even for the same predefined PDF,
**And** no separate Clear action, active-session language/level editor or durable ordinary history is added.

**Given** an active session, quiet reading or a suspended/disconnected/reloaded browser,
**When** the controller sends its best-effort 60-second local heartbeat, handles wake/action or loads afresh,
**Then** heartbeat is independent of clicks/typing and transfers no study text to a provider; only the server's accepted renewal/contact establishes the 30-minute lease,
**And** before reuse after uncertain wake/action the controller verifies acknowledged validity; a confirmed expired/unknown/ended identity clears old material and returns empty startup instead of renewing or reconstructing it,
**And** a temporary inability to validate is handled honestly without displaying uncertain cached state as a currently valid session or silently issuing a new generation,
**And** blur alone does not end the session, while reload/close restores no document/content/progress from browser persistence; use no localStorage/IndexedDB/service-worker study cache or automatic recovery,
**And** suspended JavaScript is not claimed to erase itself on time; the existing service cleanup deadline remains the backstop and current-identity checks reject late results.

**Given** the introduced Empty Home/active Home/Summary/status/dialog surfaces and positive/negative fixtures,
**When** the complete startup → saved reading → Home/Continue → Cancel/confirmed New session journey is verified,
**Then** tests cover all four approved variants, incomplete startup/unchecked acknowledgement, missing or invalid variants, duplicate clicks, stale/late results, manual retry preservation, expiry/wake and empty startup after ending/reload,
**And** the selected three-layer logo, golden upload cloud/dark PDF arrow, Home illustration/card and function colour/type/spacing/radii follow DESIGN; active-Home actions use the approved 56px height, 16px/500 labels, 15px corners, 14px gap, green Continue and light-neutral #f2f3f5 New session, with equal desktop columns and full-width narrow-screen stacking,
**And** at widths up to 540px short empty/loading/error boxes use the centred mobile treatment while Summary prose/notices remain left aligned; navigation/document information retain the selected wrapping and decoration simplifies on narrow screens,
**And** labelled native controls/dialogs follow keyboard/reading order, dialog focus is contained and restored, status is announced, touch targets are at least 44×44px, focus is visibly 3px and decoration is hidden from assistive technology,
**And** actual introduced states meet 4.5:1 normal-text, 3:1 large-text/control/focus contrast targets, 320px reflow without horizontal page scrolling, long-text/zoom handling and reduced-motion treatment of the existing 200ms canvas transition,
**And** browser/device/keyboard/screen-reader findings and observed configurations are recorded honestly; synthetic automation alone does not claim a completed observed user study or full product accessibility certification,
**And** Quiz/Flashcards/source-panel controls not yet implemented remain truthful incremental omissions; the final four-tab IA and later required practice/source flows are retained in the plan, without presenting placeholder interactions as working features.

**Traceability:** Implements the introduced browser portions of FR-4, FR-5, FR-6, FR-14, FR-15, FR-17, FR-18, FR-21, FR-36, FR-44 and current-document acknowledgement under FR-45, plus saved-demo contributions to FR-39/FR-42. Real upload/external-transfer behaviour still belongs to Epic 4 and complete saved-practice demo to Epic 3; source inspection under FR-11–FR-12/FR-34–FR-35 is completed in the later source-panel story, while this reader preserves accepted source data. Applies NFR-1–NFR-5; AR-1–AR-4, AR-13–AR-14, AR-19–AR-21, AR-27, AR-31; SR-1–SR-4; EV-4, EV-6–EV-7, EV-9; UX-DR1–UX-DR8, UX-DR13–UX-DR14, UX-DR16–UX-DR24 and the introduced Summary/Home/session subset of UX-DR25. These references do not claim unfinished source/practice/live requirements are complete.

**Scope and sequencing:** Depends only on approved Stories 1.1–1.3. Integrate the existing canonical service/accepted assets with one React controller, the startup/active Home/Summary views and shared New session/status components; no parallel state owner or new backend design is required. All introduced reading/start/end operations work without a future source panel, Quiz, cards, Docker or live adapter. The source panel follows as a separate story; final source access is not removed. Camilla's final demo-PDF approval is still required before Story 1.2 implementation, and synthetic fixtures remain tests only. This story introduces only approved saved playback; real PDF processing and AI generation remain Epic 4.

**Review status:** Approved by Camilla on 28 November 2026 with all seven criteria and proposed scope, retaining the approved UX and PRD. This is the review snapshot; the canonical approved story is in [epics.md](../epics.md#story-14-choose-fixed-demo-settings-and-read-the-matching-saved-summary). No UI implementation, browser tests or final demo-PDF selection is claimed.
