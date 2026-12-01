---
epic: 1
story: "1.2"
status: approved-for-planning
dependsOn: ["1.1"]
updated: 2026-11-28
---

### Story 1.2: Prepare permitted, source-checked saved summaries for the demo

As a student or examiner,
I want the demonstration to have an approved PDF and reviewed saved summaries in both study languages and detail levels,
So that the later reading flow can use meaningful source-backed material without private keys or runtime PDF/AI processing.

**Implementation prerequisite — Camilla selects the final PDF:** Camilla must personally select and explicitly approve the final demo PDF before implementation of this story begins. Approval of this story and its six criteria is not approval of any document. Do not choose an arbitrary substitute or treat synthetic/example content, existing prototype text, private T1–T3 files or their derivatives as approved final demo material. Synthetic owned fixtures may be used solely as clearly labelled automated test data; they are not the selected PDF, final saved summaries or acceptance evidence for the real demo. Record the final document and Camilla's approval before starting Story 1.2 implementation or preparing/publishing its final assets. No final PDF has been selected or approved in this planning conversation. Any "demo owner selects" wording below means configuring Camilla’s already-approved file, never selecting the final document on her behalf. Planning of subsequent stories may continue.

**Acceptance Criteria:**

**Given** the native bootstrap from Story 1.1 and a proposed shareable demo document,
**When** the demo owner selects the single predefined PDF,
**Then** the PDF's permitted local, demo, repository and later packaging uses are recorded and checked before those uses, with evidence owner, access and review/deletion conditions where applicable,
**And** private T1–T3 test files or their derived text are not treated as approved demo assets,
**And** the selected document can support meaningful source-grounded study under the existing quality rules without requiring ten padded items or an invented minimum length,
**And** if the necessary document/permissions are unavailable, the content task is explicitly blocked rather than substituting an unapproved file or claiming the demo is ready.

**Given** the approved original PDF,
**When** its demo source material is prepared and reviewed,
**Then** there is an immutable pre-prepared physical-page map preserving every page slot from 1, with original-language text and an explicitly identified source-eligible scope,
**And** every passage used by a saved summary is checked against the original PDF's readable text and linked to its true physical page,
**And** any known excluded fragment or observed graphical/table omission is recorded honestly without reconstructing content or promising full-PDF coverage,
**And** this is preparation of a permitted saved asset, not a runtime upload/parser/AI feature or permission to process private PDFs externally.

**Given** the approved page snapshot and source-eligible material,
**When** saved Summary assets are authored and reviewed locally,
**Then** the dataset contains exactly the four matching variants needed for Norwegian Bokmål/English × Brief/Detailed, each identified by its fixed nb|en and brief|detailed values,
**And** Brief presents central points/key concepts while Detailed adds supported explanation/examples, with clear headings, typed prose/lists and the selected study language,
**And** each saved factual claim is checked against the original PDF for correctness, relevance, readability and support; an unresolved factual error, unsupported addition or unclear judgment prevents acceptance,
**And** coverage expectations are fixed from readable native text in the original PDF before viewing/scoring the saved outputs: five Brief core points and ten Detailed eligible points, with Brief covering all five and Detailed those five plus at least three additional points; any short-source adaptation is fixed beforehand, without deriving the baseline solely from the page snapshot or removing missing expected points after review,
**And** contributing source passages remain separately inspectable in original language, with the app-owned filename and physical page; a located excerpt is never labelled proof of factual correctness,
**And** authoring/review makes no provider/model/token/billing request or paid account use under this story's authority; any proposed external generation would need separate explicit authorisation.

**Given** the four variants and their page/source data,
**When** the backend contract owner defines this story's saved-data and accepted-Summary contracts,
**Then** pure backend-owned typed contracts distinguish untrusted candidates from accepted results and constrain the required fields, types, lengths, enums, heading/prose/list/emphasis shapes and source records before consumers depend on them,
**And** canonical serialization/type tooling derives corresponding frontend types, with no separate hand-maintained competing schema,
**And** IDs, filename, settings and original highlight/context segments remain app-owned; text cannot change rules, actions or settings and markup/code is data for later inert components rather than executable HTML/Markdown,
**And** only contracts needed for this saved-Summary/source slice are introduced; worker/live/Quiz/card contracts remain owned prerequisites before their later consumers, without databases or additional state owners.

**Given** a saved candidate and the immutable original-page snapshot,
**When** the reusable local acceptance validator checks the candidate,
**Then** it validates the complete strict Summary shape before sources, rejects malformed content as a whole, and withholds the entire candidate for any missing/empty/invalid/wrong-page/nonmatching reference,
**And** nonempty excerpt matching is page-local, exact first and then NFC plus collapsed whitespace only, without translation, fuzzy matching or punctuation/hyphen/case/number changes,
**And** normalized matches resolve to original-language highlight segments without exposing unlabelled Python/JavaScript offsets,
**And** the accepted result carries all verified passages and evidence-based notices together, never invalid fragments or automatic repair/refill,
**And** owned fixtures cover missing variants, malformed typed blocks, wrong pages, empty excerpts, multi-reference failure and Unicode/whitespace/original-span boundaries; hostile literal markup and instruction-like text remain data rather than authority,
**And** these reusable checks remain mandatory for the later saved-content adapter rather than making a permanent trusted-content bypass.

**Given** the asset set and validator are available,
**When** a contributor runs the documented local demo-data verification command,
**Then** each required language/detail variant is reported as valid or rejected/missing using the same pure validator, with acceptance evidence and original-PDF review results recorded separately from ordinary app logs,
**And** a missing/rejected variant is not silently replaced by a different language/level, live output, placeholder success or an automatically repaired answer,
**And** only separately approved PDF/page-map/summary assets are available for later packaging, while credentials, private files and unrelated evidence stay excluded,
**And** verification requires no running session, future UI feature, runtime PDF parser, provider request, API key, cost file or later story to work,
**And** this task does not claim that Home selection, Summary rendering, source panels, sessions or the complete FR-42 demo are already implemented.

**Traceability:** Contributes to FR-4, FR-5, FR-6, FR-11, FR-34, FR-35, FR-36 and FR-42 through the saved data/source foundation; whole parent FR completion still requires the later integrated flows and the full Epic 3 demo. Applies NFR-1–NFR-5 to the data/contract/credential/permissions boundaries introduced here; AR-7, AR-19, AR-20, AR-27, AR-31; SR-2–SR-4; EV-2 (saved-demo coverage expectations; the full T1/live pilot remains Epic 4), EV-3, EV-6, EV-7 and content/source portions of UX-DR8, UX-DR12, UX-DR17–UX-DR19. Source location and strict schema acceptance do not replace the human factual-support review.

**Scope and sequencing:** Depends only on approved Story 1.1. Deliver one permitted demo PDF and original-page snapshot, four reviewed Summary variants, the minimal canonical saved-Summary/source contracts and reusable local verifier. No new runtime UI, session or content endpoint is required; contributors can inspect the permitted assets and execute the verification command independently. Complete startup/session/reader/source interactions and optional Docker remain subsequent Epic 1 stories. Quiz/card saved sets belong to Epics 2–3. Actual runtime PDF processing and AI generation remain Epic 4. No original material is selected, generated or transferred during this planning step.

**Review status:** Approved by Camilla on 28 November 2026, with her explicit final-PDF selection/approval required before Story 1.2 implementation. This is the review snapshot; the canonical approved story is in [epics.md](../epics.md#story-12-prepare-permitted-source-checked-saved-summaries-for-the-demo). No final PDF or synthetic/example content is approved by this story acceptance.
