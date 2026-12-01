---
epic: 2
story: "2.1"
status: approved-for-planning
dependsOn: ["1.2", "1.3", "1.5"]
updated: 2026-11-28
---

### Story 2.1: Prepare reviewed saved quiz sets with strict structure and source acceptance

As a student,
I want the demo Quiz to use reviewed questions in my chosen study language with unambiguous answers and inspectable original support,
So that the later practice flow can test understanding using reliable saved material without new PDF or AI processing.

**Acceptance Criteria:**

**Given** Camilla's separately selected/approved final demo PDF, its accepted original-page snapshot and the existing Summary/source contracts from Epic 1,
**When** the demo owner prepares saved Quiz material,
**Then** there is a reviewed saved set for Norwegian Bokmål and one for English, tied to that approved document and permitted local/demo/repository/packaging uses,
**And** private T1–T3 files, arbitrary alternative documents, prototype questions and synthetic test fixtures cannot become the approved demo material merely by being available,
**And** source passages keep their original language/page identity and are checked against the actual original PDF; deliberate review evidence has its own owner/access/review-deletion conditions,
**And** preparation uses no provider/model/token/billing request, private AI key or cost file under this story's authority; any proposed external generation would require separate explicit authorisation.

**Given** the approved document's meaningful source-supported content,
**When** each language's saved set is authored,
**Then** the normal target is ten correct, varied questions, each with four alternatives and exactly one unambiguous correct answer, without padding unsupported content or repetition,
**And** factual, understanding and simple-application questions follow the material without fixed percentages or extra modes,
**And** the data supports a short selected-study-language explanation of a wrong answer and the correct answer, with individually inspectable original references to the required explanation/answer claims,
**And** when the source supports fewer than ten good questions, the smaller nonempty set has an honest limitation notice and actual count rather than fabricated fillers,
**And** Brief/Detailed affects Summary only: both session detail levels reuse the same accepted Quiz set for their fixed study language.

**Given** candidate saved Quiz data,
**When** the backend contract owner defines and applies the canonical Quiz contracts,
**Then** pure typed schemas distinguish untrusted candidates from accepted results, define required fields/types/lengths/four-option shape/correct-answer references, freeze question/option indexing and app-owned accepted identities, and derive corresponding frontend types before practice consumers depend on them,
**And** the whole required structure is validated before any source filtering; malformed shape, invalid answer keys, missing required fields or illegal values rejects the complete reply,
**And** model-like content cannot own session identity, filename, study choices, published counts, scores or actions, and text/markup remains inert data for the existing renderer,
**And** contracts/serialization/frontend/demo fixtures stay consistent with the existing single authority; no separate Quiz schema or independently managed session store is added.

**Given** an otherwise structurally valid set and the immutable original-page snapshot,
**When** the reusable accepted-set validator checks every required source,
**Then** it reuses the existing page-local exact-then-NFC/collapsed-whitespace matching and original-highlight segment resolution, without translation/fuzzy matching/punctuation/hyphen/case/number changes,
**And** any invalid reference removes its entire question, including when another reference on that question is valid; it never removes just the bad citation and retains the unsupported question,
**And** a nonempty valid subset is accepted with its real count and omission notice; zero usable questions is a failure, never an empty scored Quiz,
**And** sources remain separately inspectable and acceptance is atomic: no malformed/invalid fragments, automatic regeneration/repair/refill or replacement by another language/level,
**And** page/excerpt matching establishes location only; human review still determines whether individual and combined passages support the associated claims.

**Given** fixed session language/detail choices and the saved asset catalogue,
**When** the local demo-data verifier selects a Quiz candidate for acceptance,
**Then** it selects only that language's approved Quiz set, independent of Summary detail, and uses the same strict structure/source validator intended for the later saved adapter,
**And** missing/rejected assets produce safe typed unavailable/invalid outcomes without wrong-variant fallback, synthetic success, automatic retry or live generation,
**And** accepted output contains ordered questions, explanations, complete original-source records, evidence-based notices and app-derived actual count, without a precomputed attempt score or previous-attempt history,
**And** no future Quiz view, answer-confirmation component, database, PDF worker or provider account is needed to run this local verification operation,
**And** accepted test fixtures are never promoted to final demo sets and prior validation cannot become a trusted-content bypass in later runtime loading.

**Given** reviewed bilingual assets and clearly labelled owned positive/negative fixtures,
**When** local Quiz-data verification and manual source/answer review are performed,
**Then** checks cover malformed whole replies before filtering, four-option/key errors, missing variants, wrong-page/empty/nonmatching excerpts, one bad reference among several, mixed valid/invalid items, zero-valid sets, reduced counts and Unicode/original-highlight boundaries,
**And** manual evidence checks correctness/unambiguous keys, language/readability/variety and every contributing reference plus combined support against the original PDF, using the existing per-case at-least-9/10 thresholds (all if fewer) and same-item joint correctness/source-support rule, without pooling away failures,
**And** sampling/counting is fixed before scoring, known defects are corrected/retested despite a numerical threshold pass, and no location-only check is described as factual verification,
**And** evidence records relevant asset/schema/validator revisions and first defects/corrections/retests separately from ordinary app logs; raw study content, credentials or private paths do not leak through verification failures,
**And** future questions/answers/feedback/result/review/restart UI and actual live model evaluation remain explicitly unimplemented by this data-preparation story.

**Traceability:** Establishes saved-data/acceptance portions of FR-8, FR-9, FR-28, FR-29 and FR-37, with original-source support under FR-11/FR-34/FR-35 and future complete demo FR-42. Runtime answer confirmation, navigation/resumption, scoring/review/restart and Summary-to-existing-Quiz routing (FR-10/FR-13/FR-19/FR-24–FR-27) remain subsequent Epic 2 stories, not completed by this draft. Applies NFR-1–NFR-5 to the introduced typed-data/credential/permissions/log boundaries; AR-7, AR-19–AR-21, AR-27, AR-31; SR-2–SR-4; EV-3–EV-4, EV-6–EV-7 and the data/source portions of UX-DR10–UX-DR12, UX-DR16–UX-DR19. Live 12+6+6 evaluation remains Epic 4; reviewed saved material follows the same applicable rubric.

**Scope and sequencing:** First story of the approved Quiz epic. Depends only on approved 1.2/1.3/1.5 (and their earlier prerequisites), with no future Epic 2 story dependency. Deliver two reviewed saved Quiz sets, minimal canonical Quiz/accepted-set contracts, reusable whole-shape/item-source validator and local verification/evidence. Reuse the one source validator and session/result ownership boundaries; do not redesign the approved UX or add runtime PDF/AI processing, an app mode selector or a credential form. Camilla's final-PDF selection/approval before 1.2 implementation remains binding. Native/optional-Docker packaging will consume the same approved assets as the practice flow is introduced; Docker remains optional.

**Review status:** Approved by Camilla on 28 November 2026 with all six criteria/scope, retaining structure/correctness/source-reference rules and use of only her later-approved final demo PDF. This is the review snapshot; the canonical approved story is in [epics.md](../epics.md#story-21-prepare-reviewed-saved-quiz-sets-with-strict-structure-and-source-acceptance). No final PDF, questions, code or test evidence is approved/produced by this story decision.
