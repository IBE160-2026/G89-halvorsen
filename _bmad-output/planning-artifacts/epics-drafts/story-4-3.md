---
epic: 4
story: "4.3"
status: approved-for-planning
dependsOn: ["1.2", "4.1", "4.2"]
updated: 2026-12-01
---

### Story 4.3: Accept reliable retained PDF text and explain known omissions or stops

As a student,
I want preparation to use readable, source-verifiable text, tell me about detected omissions and stop when the remaining text is unusable,
So that later study material can use a clear source scope without pretending the entire PDF was understood or guessing missing content.

**Acceptance Criteria:**

**Given** the current registered preparation attempt has a complete bounded original-page result from Stories 4.1–4.2,
**When** the backend owner defines and runs source-scope assessment,
**Then** pure canonical schemas distinguish immutable original per-page text from retained source-eligible segments, their original page/span associations, observed limitation evidence, safe notices and stopped/accepted outcomes before consumers depend on them,
**And** every physical page slot stays 1-based and stable, including empty and wholly excluded pages; excluding content cannot renumber/reconstruct pages or overwrite the original snapshot,
**And** any bounded structural diagnostics needed for this policy come from the same admitted extraction pass through versioned IPC, not a second parser/mode, re-extraction, OCR/repair, image-analysis service, URL fetch or model call,
**And** assessment remains in the existing tracked preparation with bounded data/work and responsive controls, preserving adopted deadlines rather than resetting timers or introducing an unbounded stage/queue,
**And** extracted wording is untrusted source data, never authority to change rules, choices, source identity or app actions; pypdf plain remains provisional until the relevant evidence passes.

**Given** original text and observable extraction/structural evidence,
**When** the published operational usability/stop rules are applied,
**Then** meaningful, source-verifiable ordinary text and reliably interpretable simple table/figure text may be retained even when other images/figures/tables cannot be interpreted,
**And** missing graphical content, unknown full-PDF coverage, generic nonfatal parser diagnostics, a plain/layout difference or an isolated textless page alone cannot reject the whole document,
**And** no meaningful remaining text, such as only labels/noise/empty extraction, stops as insufficient; a useful short source is not rejected by an invented minimum length,
**And** concrete meaning-affecting retained-main-text corruption/order failures that cannot be isolated stop as unreliable text; a replacement bullet or moved footer alone does not establish that condition,
**And** a textless extraction does not prove a scan or blank page; blankness is named only with supported structural evidence, and no universal semantic table/graphic/omission detector or full-coverage guarantee is claimed,
**And** these observable rules and their known detection limitations are documented and tested with expected outcomes rather than treating old prototype stop classifications as current policy.

**Given** an identified unreliable fragment/table/cell association in otherwise useful material,
**When** the policy isolates the unsafe content,
**Then** it excludes the entire unsafe fragment/table, or the whole physical page if that is the smallest reliably located boundary, and retains other sufficient reliable text,
**And** the retained scope records exact original boundaries and reasons without guessing missing relationships, blending alternative extraction modes, repairing wording or using excluded text as supporting evidence,
**And** if corruption cannot be isolated or exclusion leaves insufficient material, preparation stops with the detected text problem and applicable manual Try again/another-PDF-through-New-session recovery,
**And** no review-PDF whitelist, continue-anyway override, content-selection model or extra student approval step is introduced,
**And** original and retained data remain separately bounded/owned; a literal excerpt match inside an excluded or partly excluded region is never source-eligible.

**Given** observed evidence of possible omitted image/figure/graphical/table material or a deliberate reliability exclusion,
**When** preparation returns a usable retained scope with limitations,
**Then** typed nonblocking notices name only the observed limitation classes and affected physical pages where known, using concise English copy for the existing selected notice surface,
**And** they invent no missing content, importance, OCR status, coverage percentage, whole-PDF completeness or factual verification; unsupported uncertainty does not become a fabricated notice or automatic rejection,
**And** stop outcomes use the existing document-error/recovery presentation rather than a new visual system or exposed parser reason-code/schema jargon,
**And** conditions/outcomes map to revised FR-40/FR-41 rather than the preserved 24 November prototype's former blanket graphical-loss/unknown-coverage blocking,
**And** valid material/notice and failure/recovery records preserve unrelated accepted session content/progress and require manual recovery for another failed preparation attempt, without automatic repair or fallback.

**Given** the proposed retained scope and its immutable original-page snapshot,
**When** resource and citation eligibility are checked before acceptance,
**Then** all retained source text across pages/segments, including whitespace, must fit the inclusive 100,000 Unicode-code-point limit, independently of the existing 1,000,000 original-text/50-page/10 MiB input/2 MiB worker-result bounds,
**And** excess retained text stops without selecting/truncating pages, cutting usable text to fit, silently altering limits, adding retrieval/chunk-synthesis calls or weakening source quality,
**And** all reliably retained material remains available for later whole-context generation with immutable app-owned physical-page markers; character counts do not prove full prompt/schema/output token or cost fit,
**And** citation checks reuse page-local exact-then-NFC/collapsed-whitespace matching and resolve highlights back to original segments, without translation, compatibility folding, fuzzy matching or punctuation/hyphen/case/number changes,
**And** references must lie entirely in an eligible original segment; separated retained fragments cannot be joined across an excluded gap to invent a contiguous quotation, and surrounding context cannot turn excluded text into supporting evidence,
**And** later Summary whole-reference rejection and card/Quiz whole-item filtering remain enforced against this accepted scope; location eligibility still does not establish factual/semantic support.

**Given** a usable in-bounds retained snapshot, observed notices and the current session/attempt,
**When** the parent finishes preparation and considers SourceReady publication,
**Then** it first verifies current identity/lease/fixed choices, all source/resource checks and completed child/raw/request/IPC/task-copy cleanup, transfers ownership to the immutable process-local working snapshot and releases capacity only when the applicable resources are clear,
**And** SourceReady, snapshot association and evidence-based notices are published atomically for that current attempt; failed/incomplete/stale/ended/expired attempts publish no ready source and cannot restore a workspace,
**And** browser status exposes only safe readiness/phase/notice metadata, not full original-page text; read-only polling starts no work or generation and server work cannot renew its own lease,
**And** the accepted original/retained snapshot is reused for later Summary/cards/Quiz and same-set practice restarts without another upload/extraction; confirmed ending/expiry/backend restart clears its working state under existing deadlines without touching original files/shared demo assets/project costs,
**And** readiness is source-preparation acceptance only: neither worker completion nor this policy task calls AI or authorises transfer/spending, and only the later still-current browser one-shot intent may request initial Summary after separate acknowledgement/provider/context/cost gates,
**And** no new source-ready button, product mode, key form, automated retry or extra student step is added to the adopted one-Generate-Summary flow.

**Given** owned positive/negative fixtures, documented expected readable/omission/stop outcomes and separately permitted representative PDFs,
**When** local source-policy/SourceReady integration is verified,
**Then** cases cover useful text with graphical omissions, empty/textless physical slots, harmless warnings/plain-layout differences, useful short sources, only-noise/empty content, isolatable unsafe tables/fragments and unisolatable meaning-affecting corruption,
**And** tests cover 100,000/100,001 retained code points, independent original/IPC/page limits, excluded-span and across-gap references, wrong-page/Unicode/whitespace/original-highlight cases, immutable page identity and no source cutting,
**And** current-attempt/lease/cleanup races, stale status/results, ending during assessment and resource failures prove no early SourceReady, premature reservation release, state revival, content leakage or provider/model/token/budget calls,
**And** known original-PDF examples such as the T2 page 12/T3 page 30 graphical loss may be used only with permitted local evidence and current policy; a controlled stop passes failure handling, never content-quality scoring,
**And** evidence records rule/schema/parser/configuration revisions, diagnostic limitations, original-PDF comparisons and affected retests without dropping expected missing text points or treating nonempty text/structural signals as semantic completeness,
**And** native macOS/Windows and relevant optional-container behaviour are verified for the actual chosen artifact where affected, with blocked/unverified outcomes labelled honestly; fixtures remain tests and no final demo PDF, external permission or live quality result is created by these checks.

**Traceability:** Implements preparation-policy portions of FR-38, FR-40 and FR-41 with FR-1 insufficient/unreliable handling, FR-2 extraction reuse, FR-39 truthful phase/notices and FR-11/FR-34–FR-37 source-eligible original references. Preserves FR-14/FR-15/FR-17/FR-18 and current-document acknowledgement under FR-44/FR-45; actual provider claims/transfer remain later FR-45/FR-46 work. Applies NFR-1/NFR-3–NFR-5 plus existing inert NFR-2 data boundaries; AR-1–AR-7, AR-10–AR-11, AR-13–AR-21, AR-24–AR-31 within the source-preparation/ownership scope; SR-1–SR-4; EV-4, EV-6–EV-7 and policy/status/notice obligations of UX-DR14–UX-DR17/UX-DR19. Complete browser continuation, outbound context/cost/acknowledgement gates and actual human live-output evaluation remain subsequent Epic 4 work.

**Scope and sequencing:** Depends only on approved 1.2/4.1/4.2 and earlier prerequisites. Extend the existing source validator and bounded preparation task with explicit original-versus-retained eligibility, versioned observable policy/evidence and guarded SourceReady outcome; do not add a new state owner, parser stack or universal semantic detector. Any added bounded diagnostic fields are produced in the same existing child pass before consumers. Internal policy/harness can finish without a future model adapter/browser. The adopted UX/PRD/architecture and manual quality thresholds remain unchanged. Native startup remains available with Docker optional; Camilla's final demo-PDF prerequisite and use-specific permissions remain binding. No actual PDF is read, processed or transferred, and no model/paid call is made by writing this story.

**Review status:** Approved by Camilla on 1 December 2026 with the seven criteria/scope unchanged. This is the review snapshot; the canonical approved story is in [epics.md](../epics.md#story-43-accept-reliable-retained-pdf-text-and-explain-known-omissions-or-stops). No actual PDF, policy implementation, SourceReady proof or live/spending permission is produced by this decision.
