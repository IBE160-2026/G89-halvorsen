---
epic: 3
story: "3.1"
status: approved-for-planning
dependsOn: ["1.2", "1.5", "2.1"]
updated: 2026-12-01
---

### Story 3.1: Prepare reviewed saved flashcards with source-backed answers

As a student,
I want the demo to have reviewed Flashcards in my chosen study language with original sources supporting every answer,
So that the later recall flow can use reliable saved material without new PDF processing or AI generation.

**Acceptance Criteria:**

**Given** Camilla's separately selected/approved final demo PDF, its accepted original-page snapshot and the existing source/accepted-set foundations,
**When** the demo owner prepares saved Flashcards,
**Then** there is one reviewed Norwegian Bokmål set and one reviewed English set tied only to that approved document and permitted local/demo/repository/packaging uses,
**And** the final PDF must have been personally selected and explicitly approved by Camilla before Story 1.2 implementation; approval of this story, a prototype, arbitrary alternative document, private T1–T3 file or synthetic fixture cannot satisfy that prerequisite,
**And** deliberate review evidence has an owner, allowed uses/access and review/deletion conditions, separately from ordinary app logs,
**And** preparation uses no provider/model/token/billing request, private AI key or cost file under this story's authority; no final document or card content is selected/generated during planning.

**Given** the approved PDF's meaningful source-supported material,
**When** each language's saved cards are authored and reviewed,
**Then** the normal target is ten cards covering central concepts, definitions and relationships without unnecessary repetition, each with a term/question on the front and a document-grounded answer on the back,
**And** a smaller nonempty set is used with an honest limitation notice and actual count when the source cannot support ten good cards, without unsupported filler,
**And** front and answer fields are explicitly separate, with original source records associated with the answer side so later source access can appear only after recall/reveal,
**And** answers use the fixed study language while original filenames/excerpts retain their source language, and each contributing passage remains separately inspectable,
**And** Brief/Detailed affects Summary only: both session detail levels use the same accepted card set for that session's fixed nb|en language, without additional card modes or variants.

**Given** candidate saved card data,
**When** the backend contract owner defines and applies the canonical Flashcards contracts,
**Then** pure typed schemas distinguish candidates from accepted results, constrain the required front/answer/source fields, types, lengths and ordering, and define stable app-owned accepted card/source associations before the later practice UI depends on them,
**And** corresponding frontend types are derived through the same canonical tooling, without a competing schema, session store or copy of the source validator,
**And** the whole required structure is checked before item-source filtering; malformed fields/types/shape or illegal values reject the entire reply rather than salvaging cards from a malformed structure,
**And** the per-function card shape reuses common source/accepted-set primitives without adding Quiz-only alternatives/answer keys, model-owned settings/identities/counts/actions, mastery ratings or advanced tracking,
**And** text and literal markup/code remain inert data for the later existing renderer, never app authority, executable HTML/Markdown or instructions to fetch remote content.

**Given** an otherwise structurally valid candidate set and the immutable original-page snapshot,
**When** the reusable accepted-set pipeline checks each card's required references,
**Then** it reuses page-local exact matching followed only by NFC plus collapsed whitespace and backend-resolved original highlight segments, without translation, compatibility folding, fuzzy matching or punctuation/hyphen/case/number edits,
**And** a literal match inside a declared excluded/non-source-eligible fragment remains invalid; known exclusions and omissions are not reconstructed or used as answer support,
**And** any invalid reference removes its entire card, even alongside valid references, rather than retaining an unsupported answer after deleting only the bad citation,
**And** a nonempty valid subset is accepted atomically with its actual count/notice and complete original sources; zero usable cards is a failure and cannot become an empty practice set,
**And** no automatic repair/regeneration/refill, invented quotation/page, wrong-language replacement or live fallback is used,
**And** location validation does not establish factual support; manual review must still assess every contributing reference and combined support for the answer.

**Given** the saved catalogue and fixed language/detail choices,
**When** a contributor runs local Flashcards data verification,
**Then** only the matching language's approved saved set is selected, independent of Summary detail, and the same strict validator is used as will be required by the later saved adapter,
**And** accepted output contains the ordered front/back records, original source segments, app-derived actual total and evidence-based notices without attempt history, ratings, scores or practice-progress data,
**And** missing/rejected assets return safe typed unavailable/invalid outcomes without another language/level, automatic retry, synthetic success or provider call,
**And** this command works independently of future card rendering/navigation/restart UI, a running study session, PDF worker, database or provider account,
**And** clearly labelled synthetic owned fixtures are tests only, never final demo material or a permanent trusted-content bypass for runtime loading.

**Given** reviewed bilingual assets and labelled owned boundary/failure fixtures,
**When** local verification and original-PDF answer/source review are performed,
**Then** checks cover malformed whole replies before filtering, missing variants, empty/missing/wrong-page/nonmatching references, one invalid source among several, mixed valid/invalid cards, zero-usable failure, reduced counts and Unicode/whitespace-to-original highlighting,
**And** manual review inspects all demo cards for answer correctness, clarity, language, concept coverage/repetition and original-PDF support; per-case answer/reference and same-card joint correctness/source-support thresholds remain at least 9/10 or all for smaller sets, with every displayed source location verified,
**And** item/reference sampling/counting is fixed before scoring, separate and joint results are reported without pooling away failures, and known defects are corrected/retested despite a numerical threshold pass,
**And** evidence records relevant asset/schema/validator revisions, first defects/corrections/retests and material permissions separately from ordinary logs; failures do not leak study content/credentials/private paths,
**And** no behaviour test or source-location match substitutes for factual/semantic review, no learning gain/mastery is claimed, and actual front/back reveal, source-only-on-back, position/resumption and same-set restart are explicitly left to the subsequent card-practice story.

**Traceability:** Establishes saved-data/acceptance portions of FR-7, FR-30 and FR-32, with valid reduced-set rules under FR-37 and original-source support under FR-11/FR-34/FR-35, contributing to later complete-demo FR-42. Runtime card navigation/position/resumption/restart under FR-3/FR-31/FR-33 and visible front/back/source interactions remain subsequent Epic 3 work. Applies NFR-1–NFR-5 to introduced typed-data/authority/credentials/permissions/log boundaries; AR-7, AR-19–AR-21, AR-27, AR-31; SR-2–SR-4; EV-3–EV-4, EV-6–EV-7 and data/source portions of UX-DR9, UX-DR12, UX-DR16–UX-DR19. The same applicable quality/source rubric governs saved material; full live T1–T3 evaluation remains Epic 4.

**Scope and sequencing:** First story of the approved Flashcards/complete-demo epic. Depends only on approved 1.2/1.5/2.1 and their earlier prerequisites; the reusable accepted-set/source pipeline is extended by card-specific pure contracts rather than copied or redesigned. Deliver two reviewed saved card sets, minimal canonical contracts/types and standalone verifier/evidence. No future card UI, completed full demo, live adapter, PDF parser or extra infrastructure is required for this local content task. The selected Flashcards/source UX and final PRD govern later consumers. Native startup stays available with Docker optional. Only Camilla's later selected/approved final demo PDF may supply final material; no prototype or synthetic content is approved by this planning decision.

**Review status:** Approved by Camilla on 1 December 2026 with the six criteria and proposed scope unchanged. This is the review snapshot; the canonical approved story is in [epics.md](../epics.md#story-31-prepare-reviewed-saved-flashcards-with-source-backed-answers). This approves neither final demo material nor card/code production or app tests.
