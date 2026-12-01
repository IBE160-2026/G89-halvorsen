---
epic: 1
story: "1.5"
status: approved-for-planning
dependsOn: ["1.2", "1.3", "1.4"]
updated: 2026-11-28
---

### Story 1.5: Inspect original supporting passages without losing my reading place

As a student,
I want to open the original passages supporting a Summary explanation and return to the same reading place,
So that I can judge the explanation against its sources without losing my temporary session or requesting new content.

**Acceptance Criteria:**

**Given** the current unexpired session displays a Summary accepted through Stories 1.2–1.4,
**When** I activate View source for a supported Summary passage,
**Then** the existing selected white sidepanel opens with the app-owned PDF filename, physical page counted from 1 and the short original-language excerpt highlighted in its attached original text context,
**And** the panel uses the complete accepted source record already held with the Summary, including backend-resolved original highlight segments, rather than a raw model quotation, translated substitute or unlabelled Python/JavaScript offset,
**And** the excerpt remains in the original source language even if the Summary uses the other study language, and no full-page context is invented when the accepted surrounding context is empty,
**And** source opening does not require a PDF viewer, new PDF extraction, page download or new content generation.

**Given** one Summary explanation draws on several accepted original passages,
**When** I inspect its sources,
**Then** every contributing passage remains separately inspectable with its own original excerpt, true physical page and filename; passages from different pages are not merged into an invented quotation,
**And** only references belonging to that accepted explanation/current result can be opened, preserving the canonical app-owned source associations,
**And** a located excerpt is presented as supporting material for my review, without a factual-verification badge, a whole-PDF-coverage claim or a claim that page matching proves semantic correctness,
**And** interpretations/paraphrases are supported by the original wording rather than replacing it with the generated explanation, and known omission notices remain available without guessed missing content.

**Given** the panel was opened from a Summary source control,
**When** I read within it and then use Close or Escape,
**Then** Summary remains at the same reading/scroll position with the same accepted material and session choices,
**And** opening moves focus into the meaningfully named panel, focus stays contained while it is open and returns to the actual invoking source control on close, without unexpectedly resetting the page or moving to another function,
**And** opening/closing the panel does not supersede a valid preparation/function attempt, clear its cache, initiate a retry or force navigation on a later result,
**And** the reusable source interaction preserves its caller's answer/progress state; later Quiz/Flashcards stories must test their own confirmation/revealed-answer behaviour, without being prerequisites for this Summary story.

**Given** the panel uses the current controller/session and its acknowledged lease state,
**When** source access follows normal reading, an uncertain wake or an ended/expired/superseded session/result,
**Then** ordinary open/close uses attached accepted memory records without a separate source-content fetch or provider/model/token/budget call; uncertain lease validity is checked through the existing local control protocol before reuse,
**And** current session/result/source associations are checked before displaying or mutating panel state, so stale source references and delayed callbacks cannot reopen an ended result or display another session's passages,
**And** confirmed ending or expiry clears the panel and its session-held source copies along with browser working state, with focus going to the visible empty-startup destination rather than reviving a removed trigger,
**And** backend restart/expired identity never reconstructs old excerpts, while permitted shared demo assets and the original device file remain untouched,
**And** the interaction preserves the existing per-upload acknowledgement/lease rules and introduces no live transfer, runtime PDF processing or new persistent source history.

**Given** the selected source panel and potentially hostile/long/mixed-language filename or excerpt text,
**When** I operate it on desktop, a narrow screen, keyboard or assistive technology,
**Then** the white desktop sidepanel becomes the selected full-width narrow-screen reader; original excerpts remain left aligned, including at widths up to 540px, and long content reflows at 320px without horizontal page scrolling,
**And** meaningful English View source/Close controls and source labels, original excerpt language, natural reading order, dialog naming/focus containment, 3px visible focus and at least 44×44px touch targets are preserved,
**And** text/highlight/control states meet the existing 4.5:1 normal-text and 3:1 large-text/control/focus contrast targets with readable zoom and labels beyond colour alone,
**And** filenames, excerpts and literal markup/code render inertly through existing components, without HTML/script execution, Markdown interpretation, automatic links/images/remote requests or model-directed actions,
**And** selected design tokens/spacing/type are reused without an alternative source layout, hover-only required action, unnecessary motion, technical cause codes or added page-jump/PDF-viewer workflow.

**Given** permitted accepted assets and clearly labelled owned negative fixtures,
**When** the integrated Summary → View source → Close journey and failure boundaries are verified,
**Then** checks cover both Summary languages/levels, original-language excerpts, distinct multi-page contributions, Unicode/whitespace-to-original highlighting, empty surrounding context, long filenames/text, preserved scroll/focus and repeated open/close,
**And** malformed/missing/wrong-page/nonmatching references still withhold the entire candidate Summary through the existing validator before publication; the UI never invents a page/excerpt or silently repairs/refills invalid content,
**And** an unexpected obsolete/missing source pointer produces safe existing recovery without exposing invalid content or clearing another valid active result; a stale callback is ignored rather than treated as new evidence,
**And** session end/expiry/wake/restart and hostile literal content tests prove no source revival, unsafe rendering, provider calls, credential leaks or study-content logging,
**And** actual browser/device/keyboard/screen-reader/zoom findings are recorded, separately from manual factual-support review; synthetic tests are not final demo material, observed-use evidence or a substitute for Camilla's final-PDF selection/approval.

**Traceability:** Implements Summary-context FR-11, FR-12, FR-34 and FR-35, preserving FR-36 pre-publication Summary validation and FR-18/FR-17 session boundaries. Full cross-function FR-12/FR-13/FR-32 behaviour is extended and tested in Epics 2–3; complete FR-42 saved demo remains Epic 3, actual PDF/live processing Epic 4. Applies NFR-1–NFR-5; AR-3–AR-4, AR-7, AR-13–AR-14, AR-19–AR-21, AR-27, AR-31; SR-1–SR-4; EV-3–EV-4, EV-6–EV-7, EV-9; UX-DR8, UX-DR12, UX-DR19–UX-DR24 and the Summary/source-inspection part of UX-DR25. Strict location checks do not replace the human semantic-support rubric.

**Scope and sequencing:** Depends only on approved Stories 1.2–1.4 (and transitively 1.1). Add working Summary source controls and one reusable source sidepanel using the existing accepted-source payload/controller/lease rules. The source validator, original-text segmentation, saved assets and session authority are reused, not independently redesigned. No future Quiz, Flashcards, Docker or model integration is required to use/verify this flow. The final PRD and DESIGN/EXPERIENCE pair govern behaviour and appearance; no source UI redesign or extra product capability is introduced. Camilla must still choose/approve the final demo PDF before Story 1.2 implementation; no current fixture or story approval satisfies that gate.

**Review status:** Approved by Camilla on 28 November 2026 with all six criteria and the proposed scope. The source panel retains approved UX/source reliability. This is the review snapshot; the canonical approved story is in [epics.md](../epics.md#story-15-inspect-original-supporting-passages-without-losing-my-reading-place). No UI implementation, app test or final demo-PDF selection is claimed.
