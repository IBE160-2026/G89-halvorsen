---
stepsCompleted: [step-01-validate-prerequisites, step-02-design-epics, step-03-create-stories, step-04-final-validation]
inputDocuments:
  - "_bmad-output/planning-artifacts/prds/prd-G89-halvorsen-2026-11-03/prd.md"
  - "_bmad-output/planning-artifacts/prds/prd-G89-halvorsen-2026-11-03/addendum.md"
  - "_bmad-output/planning-artifacts/ux-designs/ux-G89-halvorsen-2026-11-14/DESIGN.md"
  - "_bmad-output/planning-artifacts/ux-designs/ux-G89-halvorsen-2026-11-14/EXPERIENCE.md"
  - "_bmad-output/planning-artifacts/architecture/architecture-G89-halvorsen-2026-11-26/ARCHITECTURE-SPINE.md"
backgroundDocuments:
  - "_bmad-output/planning-artifacts/architecture/technology.md"
status: complete
workflowStep: complete
documentSelectionConfirmed: true
requirementsExtraction: complete
requirementsConfirmed: true
epicDesign: approved
epicsConfirmed: true
storyDesign: complete
storyCoverageReview: validated-in-step-04
workflowMenu: none
finalValidation: passed
finalValidationDate: 2026-12-01
workflowCompleted: true
workflowCompletionDate: 2026-12-01
postCompletionHelp: provided
nextRecommendedWorkflow: bmad-sprint-planning
developmentReadiness: sequenced-plan-with-recorded-prerequisites
currentEpic: 4
currentStory: "4.10"
currentStoryStatus: approved-for-planning
testApiCostApproval: required-from-Camilla-before-testing
testApiCostApprovalGranted: false
approvedStories: ["1.1", "1.2", "1.3", "1.4", "1.5", "1.6", "2.1", "2.2", "2.3", "3.1", "3.2", "3.3", "4.1", "4.2", "4.3", "4.4", "4.5", "4.6", "4.7", "4.8", "4.9", "4.10"]
completedEpicDesigns: [1, 2, 3, 4]
epic1Continuation: user-authorised-next-story-after-all-six-approvals
epic2Continuation: user-authorised-next-story-after-all-three-approvals
epic3Continuation: user-authorised-next-story-after-all-three-approvals
updated: 2026-12-01
---

# AI Study Buddy - Epic Breakdown

## Overview

This document provides the complete epic and story breakdown for AI Study Buddy, decomposing the requirements from the PRD, UX Design if it exists, and Architecture requirements into implementable stories.

**Current stage:** Camilla selected the terminal C on 1 December 2026. The bmad-create-epics-and-stories workflow is complete, with all four steps saved, all six final validation areas passed, four approved epics, 22 approved stories and 145 unchanged acceptance blocks. All 42 active FRs and the supporting requirements have concrete approved owners. The plan is ready for sequenced development planning under its recorded prerequisites; this completion starts no implementation or test. Personal final-demo-PDF selection/approval before 1.2 and prior approval of concrete test API calls/costs remain required and ungranted. Post-completion bmad-help supplies the next workflow recommendation.

**Authority and scope:** The final PRD/addendum govern product behaviour; the final DESIGN/EXPERIENCE pair governs UX; the final architecture binds implementation. technology.md is background adapted through the architecture, not a wholesale source of extra services/features. Later adopted AD decisions resolve older handoff wording describing technical limits as open. No new runtime pins, DTO field lengths, support guarantees or model/provider facts are selected here. This planning document authorises no implementation or live calls.

**Binding test-execution prerequisite — Camilla approves API calls and costs:** Camilla must explicitly approve the concrete test plan's API calls and costs before testing is carried out. This applies to the bounded T1 pilot, the full evaluation and additional API-backed checks/manual retests; account/provider/token checks cannot silently consume that authority. Planning/story approval is not approval to execute calls or incur costs, and no such approval has been given in this planning workflow. The T1 pilot stays bounded and precedes the frozen-protocol full evaluation with unchanged quality thresholds. Documentation review/drafting neither performs nor authorises those test calls.

## Requirements Inventory

### Functional Requirements

Source: [final PRD](prds/prd-G89-halvorsen-2026-11-03/prd.md). All **42 active FRs** retain their source IDs and complete wording. FR-16/FR-20/FR-22/FR-23 are retired/replaced and are deliberately excluded, without renumbering. Shared acceptance rules below also apply.

FR-1: **Upload a study document.** Accept text-based academic PDFs, such as notes, slides, articles and compendia. Reject unsupported formats, damaged files and files without usable text with a detected reason and next step. No-text errors must not claim every such file is a scan.

FR-2: **Reuse the uploaded PDF.** Switching learning functions requires no new upload.

FR-3: **Retain content and progress.** Function switches preserve generated content and practice progress. Quiz resumption follows FR-13; card answer visibility follows FR-31.

FR-4: **Choose output language.** Before generation, select Bokmål or English independently of source language. The choice applies to every learning function for this session; excerpts remain in their original language.

FR-5: **Choose summary detail.** Before generation, select Brief (main points/key concepts) or Detailed (fuller explanations and relevant source-grounded examples). Keep that level for the session; it affects neither cards, quiz questions nor wrong-answer explanations.

FR-6: **Read a structured summary.** Present headings, key concepts and explanations at the selected level. Keep one summary variant in the session.

FR-7: **Recall before revealing.** Show one card at a time with a term/question on the front and answer on the back. Clicking flips it; every newly displayed card starts on the front.

FR-8: **Test understanding.** Normally produce ten document-based questions, each with four alternatives and one correct answer. Reduced counts follow FR-28/FR-37.

FR-9: **Explain incorrect answers.** After confirmation, show correct/incorrect feedback immediately. Wrong answers reveal the correct option, a short explanation of the mistake and correct answer, and source access.

FR-10: **Report the result.** A completed quiz with N ≥ 1 questions and C correct answers shows C, 100 × C / N percent and its incorrectly answered questions. Use actual set size and that attempt's confirmed answers; reviewing does not change the result.

FR-11: **Inspect references.** Display filename, physical page and a short original-language excerpt. Generated translations/paraphrases do not replace the original excerpt.

FR-12: **View sources in a sidepanel.** Show those fields and highlight the excerpt. Closing preserves position/progress, including a revealed card answer. No PDF viewer, direct page navigation or highlighting inside the PDF is required.

FR-13: **Resume an unfinished quiz.** Returning from another function or closing View source preserves the same position and previous answers.

FR-14: **Use one active PDF.** A session contains one PDF and fixed output choices, not multiple documents or variants.

FR-15: **Confirm New session.** Provide New session as the single explicit action for ending the current session, including when the student is finished or wants different PDF/output choices. Changing the document, language or level requires this confirmed flow. Explain that the active PDF, content and progress will be lost and request confirmation. The original device file is unaffected. Apply the shared session rules below; starting another session is optional.

FR-17: **Explain temporary sessions.** State that reload/closing ends the session. A fresh load restores no PDF, generated content or practice progress. A guaranteed reload/closing warning is not required.

FR-18: **Ignore ended-session results.** Late results must neither repopulate an ended session nor appear in another session.

FR-19: **Continue to Quiz.** Provide navigation from Summary to the existing Quiz function, preserving any current attempt. Do not create a separate post-summary question set or mode.

FR-21: **Start a new session for different choices.** Changing language or summary level uses the same confirmed New session flow as changing the document. Return to ordinary startup and select the PDF, language and level again, even for the same file.

FR-24: **Confirm an answer.** Present one question at a time. Selection shows no feedback until explicit confirmation; confirmed answers stay locked for that attempt.

FR-25: **Navigate and follow progress.** After feedback, Next question advances. Show current/actual-total progress; earlier questions and confirmed answers remain reviewable and locked.

FR-26: **Review completion.** After completion, allow review of questions, answers, explanations and sources, including wrong answers.

FR-27: **Restart the same quiz.** Restart the same questions without generation, clearing answers/progress/result for a new attempt. No earlier-attempt history is required.

FR-28: **Prioritize question quality.** Produce fewer than ten with a notice when the source cannot support ten correct, varied questions. Do not pad with unsupported content or repetition.

FR-29: **Adapt the question mix.** Use factual, understanding and simple-application questions as the material supports, without fixed percentages or additional modes.

FR-30: **Prioritize card quality.** Normally produce ten cards, fewer with a notice when the source cannot support ten. Cover central concepts, definitions and relationships without unnecessary repetition; every answer is document-grounded and cited.

FR-31: **Navigate and resume cards.** Provide forward/back and current/actual-total counts. Returning from Summary or Quiz keeps the position and shows the front.

FR-32: **Show sources after recall.** Source references appear only on the back with the answer.

FR-33: **Repeat the same cards.** At the end, restart the same set at the first card's front without generation. No mastery ratings or advanced tracking are required.

FR-34: **Separate location from support.** A page/excerpt match establishes location, not factual correctness or semantic support. Do not label it factual verification.

FR-35: **Cite supporting passages.** Interpretations, simplifications and paraphrases cite original supporting wording. Where several passages contribute, provide their separate inspectable references.

FR-36: **Withhold invalid summary references.** Check cited pages and excerpts. Missing/invalid pages, empty/missing excerpts and excerpts not verifiable on the cited page cannot be published as valid references. Any invalid reference withholds the entire new summary; show an error and manual Try again. Do not regenerate automatically.

FR-37: **Deliver usable items only.** In an otherwise structurally valid set, omit an entire card/question if any reference is unverifiable, even alongside valid references. Deliver a nonempty valid subset with a notice and actual count; this is a usable result. Zero usable items means error and manual Try again. Do not fill the set automatically. Malformed structures follow NFR-3.

FR-38: **Use reliable extracted material.** Use ordinary text and simple table/figure content only when reliably extracted and interpretable with source support. Never reconstruct information available only in an unreadable image.

FR-39: **Show processing and failure status.** Display a loading indicator and the operation actually running: Checking PDF, Extracting text, Generating summary, Generating flashcards or Generating quiz. End the indicator on completion/failure. Use no artificial percentage or implication that all functions generate automatically.

FR-40: **Disclose text-scope omissions.** Generate study material from readable, source-verifiable PDF text even when images, figures or tables cannot be interpreted. Where observable evidence indicates content may not have been included, show a short nonblocking notice naming only the known limitation and affected physical pages where known. Never infer excluded information or imply complete-PDF coverage.

FR-41: **Stop on insufficient or unreliable text.** Stop generation when insufficient usable text remains for meaningful source-grounded study material, or concrete extraction failures make the retained main text unusable or its meaning unreliable. Explain the detected problem and offer applicable manual retry or another PDF through New session. Missing graphical/table content, unknown full-PDF coverage, generic parser warnings or a plain/layout difference alone do not require rejecting the whole PDF. Verify operational stop criteria in Architecture; detection of every omission is not promised.

FR-42: **Run a labelled key-free demo.** Supply one shareable predefined PDF and saved summaries at both levels plus card/quiz sets in both languages. Startup selects the session's language/level; load only matching saved content. Different choices require New session. Core learning/source flows run from README without private keys or paid accounts. Label playback as demo; own PDFs/fresh generation require live mode. Explain unsupported actions. Apply the same content/source rubric to demo content and validate live integration separately.

FR-43: **Reject password-required PDFs.** Reject before generation with a message naming the password problem and suggesting another file. Provide no password-entry or unlocking workflow.

FR-44: **Explain external processing.** Before first generation, visibly explain that extracted PDF text goes to an external AI service. Tell students to exclude sensitive personal data, confidential material and content not permitted for external sharing. A privacy-policy-only notice is insufficient.

FR-45: **Require current-upload acknowledgement.** Block every extracted-content transfer to external AI, including external checks, until active acknowledgement of FR-44. Each accepted upload requires it, even for the same file. Function switches and manual retries in the same session reuse it; an ended session does not.

FR-46: **Support provider claims.** Claim no storage, no training use or automatic deletion only when documented and upheld by the selected service/configuration. App cleanup does not imply provider deletion. Verify terms and configuration before real transfer.

### NonFunctional Requirements

All **five source NFRs** are retained verbatim. Numeric resource/performance/cleanup/cost obligations are indexed under AR, and quality measures under EV; none are omitted because they are outside the PRD security list.

NFR-1: **Separate content from authority.** PDF/model content is study data and cannot change app rules, settings or actions. Give the model no shell, arbitrary-file or URL-fetch tools.

NFR-2: **Render untrusted content inertly.** Text, excerpts and filenames cannot execute HTML/scripts, load remote images automatically or trigger external requests. Safe headings, emphasis and lists are allowed.

NFR-3: **Validate generated structures.** Check required fields, types, lengths, four-option structure, answer keys and app-owned source locations. Reject malformed replies as a whole using shared failure rules. FR-37 filtering applies only to otherwise valid structure.

NFR-4: **Protect credentials.** Keep private credentials out of PDF/model content, browser-delivered code and exposed errors/payloads. Apply content/rendering boundaries to demo content too.

NFR-5: **Bound working data.** No permanent history of ordinary PDFs, extracted text or generated content. Confirmed New session removes app-owned working copies; other ended sessions have an Architecture-defined/tested cleanup deadline. Exclude study material from ordinary app/SDK/error logs. Deliberately saved permitted evaluation/demo evidence has separate owner, access and review/deletion conditions. Provider retention follows FR-46.

### Additional Requirements

Source: [Architecture](architecture/architecture-G89-halvorsen-2026-11-26/ARCHITECTURE-SPINE.md), [PRD shared acceptance/evaluation/handoff](prds/prd-G89-halvorsen-2026-11-03/prd.md) and [PRD addendum](prds/prd-G89-halvorsen-2026-11-03/addendum.md). AR identifiers index adopted technical obligations; SR and EV preserve unnumbered acceptance and evaluation obligations. They do not introduce new product features.

**Starter requirement for future Epic 1 Story 1:** use the official Vite `react-ts` starter with React/TypeScript and a small Python/FastAPI backend. The bootstrap owner must pin compatible supported runtimes/dependencies and canonical lock/version files before dependent feature work (AD-1). Exact versions are not selected by this inventory.

- AR-1 (AD-1; dependency rules): Implement a client-server modular monolith with one FastAPI state owner and one React session/startup controller. Views dispatch through a typed API client; routes delegate to services. Only services compose storage, PDF supervision, adapters, validation and cost controls. Adapters return data without mutating state/publishing. Pure contracts perform no I/O or service/bootstrap imports; the extraction child imports only extraction/pure IPC contracts. No database, Redis, object store or generic orchestration framework is required.
- AR-2 (AD-2): Extract once per session into immutable original physical-page text and a separate retained generation scope. Backend memory owns fixed choices/acknowledgement and opaque identity; each browser tab holds its accepted content/practice in React memory. Reload/close/backend restart restore no workspace. Keep the browser File only through required preparation/manual recovery; release it on accepted extraction, rejection or ending. Release backend raw/spooled uploads and parser handles on every outcome; preserve the device file.
- AR-3 (AD-3): Confirmed New session synchronously invalidates/clears browser identity/content/progress and returns empty startup. Backend ending is idempotent and invalidates before cancellation/deletion, including task-held copies. Unknown/ended identities cannot reconstruct state. An unreachable cleanup request cannot restore the browser session. Check current acknowledgement before transfer and current session/attempt before publication.
- AR-4 (AD-3): Relevance belongs to preparation/function attempts, not the currently selected tab. Navigation/source opening must not cancel valid work, erase accepted caches or force navigation when results publish. Explicit superseding attempts/cancellation/ending can invalidate work; late results cannot mutate a newer session. Stale output must still settle incurred cost.
- AR-5 (AD-4): Keep pypdf plain provisional; verify retained-text policy using owned negative/boundary fixtures and representative PDFs. Reject unsupported/protected/password/damaged/fatal decoding/resource failures. Stop on insufficient meaningful text or meaning-affecting retained-text corruption/order errors that cannot be isolated. Missing graphical/table material alone does not block useful reliable text. Do not infer scans/blank pages from empty extraction, reject useful short material by an invented minimum, or treat generic diagnostics/plain-layout differences as failure proof.
- AR-6 (AD-4): Preserve all physical-page slots, starting at 1. Isolate/exclude a demonstrated unsafe fragment/table, or whole page when that is the smallest reliably located boundary, from generation and source eligibility. Continue with remaining sufficient reliable text and evidence-based notices naming only observed classes/pages. No guessed table relationships, OCR, repair, automatic parser/mode switching/blending, universal detector promise, coverage percentage, demo whitelist or continue-anyway override.
- AR-7 (AD-4, AD-13): Validate each nonempty original-language excerpt on its cited physical page: exact matching first, then NFC plus collapsed whitespace only. No translation, compatibility folding, punctuation/hyphen/case/number edits or fuzzy matching. Resolve normalized matches back to original text segments on the backend; never apply unlabelled Python offsets directly in JavaScript. A location match does not prove semantic support.
- AR-8 (AD-5): Use backend-owned HTTPX and Pydantic through OpenRouter with one fixed model and explicit upstream endpoint. Disable transport/application retries, provider/model fallback, tools, output repair/regeneration/refill. One explicit generation/manual-retry attempt allows one outbound generation request. Keys/routing are backend-only; failed live output cannot silently become demo content.
- AR-9 (AD-6): Gemini 3.5 Flash Lite (`google/gemini-3.5-flash-lite`, proposed `google-vertex/global`) is an evaluation candidate, not a finally verified model. Before separately authorised calls verify actual endpoint/account policies/settings, permissions, current-upload acknowledgement and all limits. Candidate failure returns to a coached choice without substitution or weakened evaluation. Dated advertised capabilities/prices and old trials do not establish current availability, quality or fit.
- AR-10 (AD-7): Supply the whole accepted retained original-language text with immutable app-owned physical-page markers on each explicit Summary/cards/Quiz attempt. Separate instructions from untrusted content. No RAG, retrieval, separate selection model/tool, chunk/synthesis calls or replacing sources with generated aids. Before transfer independently verify complete instructions/text/markers/schema, output/reasoning reservation, context and total cost; character counts do not prove tokens. Stop without cutting/selecting pages or extra calls if full input cannot fit.
- AR-11 (AD-8): Enforce inclusive backend limits of 10 MiB upload, 50 physical pages including empty/textless pages, and 100,000 retained-generation Unicode code points including whitespace. Frontend checks only assist. Never partially accept/truncate to fit. Busy rejects without a hidden queue. Generation has one total 120-second deadline from admission through response/source validation, not a timeout renewed per read; timeout withholds late output but does not prove provider billing stopped.
- AR-12 (AD-9): Preserve a project-wide US$5 model/API usage budget and `max_tokens=8192` per attempt. Verify reasoning/visible output semantics, fixed route and maximum US$0.30 input/US$2.50 output rates per million tokens before authorised tests; unverifiable/higher rates/missing required parameters stop without fallback. Configure/verify a separate project key's US$5 lifetime limit/no reset before live tests. No automatic increase or reset by session/reload/restart/schedule. Purchase fees/taxes are separate; no all-in guarantee is implied. If budget/output limits block the full matrix, report blocked cases for explicit user decision without shrinking quality/case requirements.
- AR-13 (AD-10): Server time owns a renewable 30-minute lease from last accepted contact/renewal. Check expiry before every access/renewal; never renew unknown/expired identities. Local text-free/provider-free heartbeats every 60 seconds are independent of clicks, best effort while hidden. Server work cannot renew itself; blur alone does not end a session. Check validity on wake/action before reuse and clear expired state. Suspended JavaScript is not promised timed erasure; no absolute four-hour cutoff is adopted.
- AR-14 (AD-10): Implement/verify a 30-second sweep and five-second cancellation/release target, leaving deletion margin within 31 minutes after last accepted contact while service operates. Include task/parser/upload copies. New session invalidates immediately rather than waiting for expiry. Verify scheduling/crash/cancellation and whole-system cleanup deadlines.
- AR-15 (AD-11): Start one fresh extraction-only Python child per attempt under asynchronous standard-library supervision, with fixed interpreter/worker and app-owned arguments. No shell, user-controlled commands/paths, pickle/shared session state, pool, external queue, credentials or provider access in the child. Parent owns child/attempt/deadline/uploads; validate complete current-attempt physical-page JSON, rejecting partial/malformed/failed/stale results. Bound complete result receipt before buffering/decoding and bound diagnostic drains without retaining raw source/PDF/stderr content; StreamReader.limit alone is insufficient.
- AR-16 (AD-11, AD-16): Timeout/cancel must terminate, bound wait, asynchronously reap and close pipes/handles/copies. POSIX may escalate SIGTERM to SIGKILL; Windows terminate/kill both use TerminateProcess. Never depend on killed-child finally. Verify parent-loss detection, child lifetime and startup leftover cleanup, deleting only app-owned resources. No Unix-only signal/fork assumptions or thread-parser fallback.
- AR-17 (AD-12): Enforce separate total 30-second upload and 30-second child clocks, the latter including startup/transfer through complete result. Admit one shared heavy-work slot for upload/PDF OR generation, and at most two total reserved/active/awaiting-cleanup workspaces, without queue/eviction. Reserve workspace/slot atomically before unbounded body spooling; release only after child/tasks/copies clear. Controls/heartbeat/invalidation/cleanup remain responsive outside that slot and long-held session locks.
- AR-18 (AD-12): Bound all original text, including excluded pages/whitespace, to 1,000,000 code points and received child JSON to 2 MiB UTF-8 before decode. Independently sample registered live-child RSS every 250 ms and stop at observed 256 MiB; sampling may overshoot and is not a hard cap. Handle child-exit races; unreadable monitoring of a running child fails the attempt. psutil is provisional; peak RSS/address-space limits/container limits do not substitute. Failures release failed-attempt resources and preserve unrelated valid content without truncation.
- AR-19 (AD-13): Represent Summary as typed headings/paragraphs/lists/controlled emphasis and cards/Quiz as ordered typed records. Attach backend-verified original sources to each accepted Summary passage/item/explanation in the same complete response; separate passages remain inspectable and empty surrounding context is allowed. Models cannot own identity, filename, choices, counts, score or actions. Render inert components without HTML/CSS/Markdown interpretation, remote images, automatic links or model-directed actions; literal source code/markup stays plain text.
- AR-20 (AD-13): Validate whole required shape/strict fields/types/lengths/four options/answer keys before source filtering. Malformed structures reject the entire reply; any invalid Summary reference withholds the whole new Summary. In otherwise valid card/Quiz sets, any invalid reference removes its entire item even beside valid references. Publish only a nonempty accepted subset with actual count/notice, or fail at zero. Publish accepted result/sources/notices atomically for the current attempt; preserve accepted state on failure and never auto-repair/refill.
- AR-21 (AD-13): Practice, reveal/confirm, draft/locked answers, C/N scores, review/restart and View source operate on accepted memory records without generation or a separate source-content fetch. Preserve source-close versus function-return card visibility and current lease/wake gates. No PDF viewer/full-page download.
- AR-22 (AD-14): Parent alone owns `.local/ai-study-buddy-costs/budget.json`, with known cost amounts and pending reservations only. Exclude study/session/filename/provider/user identifiers, prompts/text/content/progress, personal data/IP/timestamps/key fingerprints/credentials. Ignore the complete directory/lock/atomic sidecars in Git. Cost state survives ending/cleanup/reload/backend restart and cannot restore study history or silently reset/delete spending.
- AR-23 (AD-14): Persist reservations atomically before transfer using exact or conservatively rounded-up amounts. Missing expected/corrupt/version-invalid state is not zero. Settle actual account charges even for failed/stale/ended attempts, release only reconciled unused amounts, and hold unknown settlement or block new live calls. Settlement cannot retain study task objects. Independently verify every billed dimension, full context, lifetime limits/usage/remaining allowance and settlement delay. US$0.35 is only a conditional seed if the verified conservative full bound fits, never authority to spend/increase limits. Reconcile documented account usage.cost rather than model text/upstream estimates. Demo requires no key/provider-budget check/cost-file initialisation; setup/reconciliation stays outside learning UI.
- AR-24 (AD-15): Develop with Vite and one FastAPI process; native demo serves built frontend/API on host loopback and same origin with no separate Node runtime after build. Provide portable prerequisites/build/start instructions and verify API precedence/client routing with pinned versions. Cloning does not supply ignored dist files. No public launch, extra API workers, database/cache/proxy stack or remote image publication.
- AR-25 (AD-15): Provide optional Docker delivery of the same app via one multi-stage Node/Vite-to-Python image/service, backend/built UI/approved demo assets, non-root runtime, exec/signal forwarding/init and verified bounded shutdown. Publish host loopback only; internal binding is separate. Docker is not required for native demo. Before context transfer/build caching, `.dockerignore` plus narrow COPY allowlists exclude private PDFs/extractions, .env/secrets, cost directory/sidecars, .git, logs and unrelated plans/caches. Gitignore/later-layer deletion is insufficient.
- AR-26 (AD-15): Use ephemeral scratch (e.g. supported tmpfs), without ordinary study-data volumes; stopped container layers do not erase themselves. Verify stop/kill/restart/parent-loss cleanup. Later authorised live Docker use mounts the existing persistent project cost DIRECTORY outside image/layer so recreation does not reset spending. Demo needs no mount. Never run simultaneous native/container live instances for the same project; container/VM limits prove neither native parity nor hard child-RSS limits.
- AR-27 (AD-15): Both delivery paths default to labelled saved playback of one separately approved shareable PDF, matching Brief/Detailed summaries and card/Quiz sets in both languages, under identical validation/source/UX rules. Build/start/health/core demo require no key, account, provider/token/budget call or cost-file initialisation, even when a host key exists. Missing/invalid variants, own PDFs and fresh-generation requests get honest information/errors without wrong variants, silent live fallback, app mode selector or key form. Private T1–T3 are not approved demo assets.
- AR-28 (AD-16): Target native macOS and Windows, plus optional Linux-container packaging on documented hosts/CPUs. Verify portable setup/build/start, both languages/levels, sources/ending/expiry, upload/IPC/RSS/cancel/forced-stop/parent-loss/temp cleanup on each native target, and numeric atomic-cost behaviour with content-free owned fixtures. Demo uses one API process/no autoreload; verify Windows Proactor subprocess support with exact pins. Baseline Windows development uses manual backend restart with Vite HMR until another path is verified. Set minimum OS/CPU/image support before support claims; native Linux is not an additional mandatory target.
- AR-29 (AD-17): One Generate Summary action registers opaque workspace/attempt identity before body processing, uploads/checks bounded input and starts one tracked parent-owned preparation task. Parent owns raw copies before request handles close; source-ready follows complete source/resource validation and child/raw cleanup. Read-only local status polling starts no work/model calls. Only the still-current browser intent requests the initial Summary once; worker completion cannot trigger generation.
- AR-30 (AD-17): Registration/admission starts the existing 30-second upload clock, including abandoned pre-body reservations. Retain preparation reservations until resources clear; keep parser/generation clocks distinct. If another job wins the slot after preparation, retain the accepted snapshot and require manual Try again, not queue/poll retries. Consume continuation once; backend rejects duplicate admission. Ending/expiry/reload invalidates continuations/polls; check relevance before mutation and acknowledgement/scope/context/cost before transfer. Saved loading must not pretend actual extraction/live AI work.
- AR-31 (bootstrap contract): Before dependent features, bootstrap owner pins runtime/package/image baselines/locks and launch/proxy/origin rules. Then backend contract owner publishes pure Pydantic API/model/result/child-IPC contracts, OpenAPI and generated frontend types, including untrusted candidates versus accepted results, lease wire clocks/units, phases/errors/lengths/schema versions and tooling. Use UTF-8 JSON/camelCase, app-owned opaque IDs, summary|flashcards|quiz, nb|en, brief|detailed, 1-based pages, backend code-point/byte/MiB units and original highlight segments. Freeze Quiz indexing/keys/source-error classes; update server/frontend/demo together. No independent latest or competing contracts.

#### Shared acceptance rules

- SR-1 (PRD shared rules): Cancel/Escape in New session preserves PDF, fixed choices, acknowledgement, accepted content and progress. Confirmation clears working state and returns ordinary empty startup; stopping there is valid. Starting later requires fresh PDF/settings/acknowledgement even for the same file. Cancelled/rejected later file selection must not restore ended content; original device files remain unchanged.
- SR-2 (PRD shared rules): Missing live setup, unavailable service, timeout, failed generation, invalid structure or no usable content ends processing with a detected reason and applicable setup/manual retry/another-PDF action. Preserve accepted active-session content/progress; no fabricated success or empty scored quiz.
- SR-3 (PRD shared rules): Manual Try again alone authorises another failed-operation attempt. No automatic repeat/repair/refill; navigation and restarting accepted sets never generate. A nine-item accepted subset displays nine; eight questions with six correct scores 6/8 and 75%, listing two wrong questions.
- SR-4 (PRD boundaries): Keep one temporary PDF/fixed output language/one Summary level and English UI. Exclude non-PDF input, accounts/login, synchronization, ordinary persistent history/reload recovery, learning plans, written-answer assessment, OCR/repair/advanced figure-table interpretation, advanced stats/gamification/adaptation/spaced repetition/mastery. Later language/level variants/browser persistence are not v1 commitments.

#### Evaluation and delivery obligations

- EV-1 (SM-1, AD-6): Run 12 separate-session Summary cases: T1–T3 × Bokmål/English × Brief/Detailed; six card and six Quiz cases: T1–T3 × both languages. T1=10 pages, T2=24, T3=40 are local ignored test inputs, not upload limits/shareable assets. Parser pilots are not model/app evidence. Set expected readable/omission/stop outcomes before testing; controlled stops can pass failure handling, never content-quality scoring. Record blocked cases.
- EV-2 (manual protocol, AD-6): After the T1 evaluation pilot and before full scoring/viewing outputs, freeze five Brief native-readable original-PDF core points and ten Detailed eligible points. Brief covers all five; Detailed covers those five plus at least three additional points. Fix smaller-source lists/thresholds before scoring. Never derive expectations solely from parser output or drop missing expected points after viewing outputs. Report graphical/table omissions separately without full-PDF-coverage claims.
- EV-3 (SM-1–SM-4): Review every Summary factual claim against original PDF; no unresolved factual error, unsupported addition or unclear judgment passes. Assess language/organization/relevance/repetition/detail. Per card case require at least 9/10 correct reviewed answers, all if smaller. Per Quiz case require at least 9/10 correct unambiguous keys, all if smaller. Every displayed source location must verify; per case require at least 9/10 reviewed supporting references, all if smaller, and the same threshold for joint answer-correctness/source-support on the same sampled item. Freeze sampling/counting; inspect each reference and combined support; report separate/joint/per-case results without pooling away failures.
- EV-4 (SM-5): Verify wrong-answer feedback, navigation/results/review/restart, cancelled/confirmed New session, empty startup without another upload, fresh acknowledgement, manual retry, late results, invalid structure/source and unusable PDF cases. Verify key-free demo and live separately. Fix/retest known defects despite numeric quality passes; apply current FR-40/FR-41 rather than obsolete prototype blocking conditions.
- EV-5 (SM-6): Compare equivalent manual/app-assisted tasks including review/correction/failures; freeze tasks and provisional time target after the T1 pilot before full evaluation. Record usefulness/corrections and familiarity/order effects without claiming achieved savings or learning gains before evidence.
- EV-6 (PRD/addendum, AD-6): Record model/provider/prompt/schema/parser/configuration revisions and permitted first outputs, failures, omissions, defects, corrections and affected retests. Apply the same content/source rubric to saved demo separately from live. Select samples before review. Original-PDF checks include known figure-loss examples T2 p12/T3 p30; previous parser/source probes neither finalise candidates nor prove app isolation/quality.
- EV-7 (FR-44–FR-46, addendum): Verify material permissions separately for local/API/demo/repository evidence, and actual provider/account retention/training/sharing/deletion/region/access/payment settings before real transfer. Permitted saved evaluation/demo evidence has an owner, allowed uses/access and review/deletion conditions, outside ordinary app/SDK/error logs. App cleanup never promises provider deletion; current planning creates no account/key/spending authority.
- EV-8 (handoff/addendum): Verify original assignment/full marking rubric and exact deadline before delivery claims; the supporting 70% functionality/30% reflection description is unverified context. Deliver README explaining stack/parser/model rationale, native/optional-Docker demo setup, separate live/cost configuration and credential-free .env.example where applicable. Retain permitted AI/prompt/decision/code-quality/test/reflection evidence, challenges/solutions, and distinguish plans from completed checks.
- EV-9 (UX follow-up): In the built app verify real devices, zoom, long text, full keyboard/screen-reader behaviour and observe an actual UJ-1 walkthrough covering preferred Summary → Quiz → Flashcards plus the alternative order. Prior automated synthetic prototypes/visual inspection are not production cleanup/accessibility/observed-usability evidence; permitted demo content still needs preparation and review.

### UX Design Requirements

Sources: [DESIGN.md](ux-designs/ux-G89-halvorsen-2026-11-14/DESIGN.md) and [EXPERIENCE.md](ux-designs/ux-G89-halvorsen-2026-11-14/EXPERIENCE.md). Preserve their selected identity and current processing semantics; linked mocks are visual references and historical fixture counts are not product limits.

UX-DR1: Implement the complete semantic colour token set from DESIGN frontmatter: home/summary/flashcards/quiz canvases #edeef2/#eef5ef/#fbf7e5/#edf4fc, white surfaces, ink #29372f, supporting ink #56615b, brand ink #343a40, headline #171a19, three brand colours, answer outcome surfaces and all function action/ink/focus tokens. Use neutral Home tab/focus, white coordinated secondary controls and neutral disabled controls; function states combine text and colour.

UX-DR2: Preserve the original three-layer logo geometry/strokes/responsive sizes on every tab, illustrated PDF with dark arrow and exactly golden upload cloud, selected soft shadows/corner forms and calm professional Notatkort/Atlas-inspired style. Empty Home keeps illustration left and three pastel learning cards right without covering heading/form; simplify/hide decoration on narrow screens. Decorative elements are not sole instructions and are hidden from assistive technology.

UX-DR3: Implement Avenir Next/Avenir/Segoe UI/system sans-serif fallback, 16px/1.6 body, near-black Make studying easier at selected responsive 56/48/35px scale, and Summary 17px/1.8 with maximum 68ch and 20px paragraph rhythm. Preserve selected headings and readable measure, without a new type direction.

UX-DR4: Implement 22px learning-group spacing; 10px standard-control, 14px answer, 16px learning-card and 34px Home-card radii. Active Home actions retain 15px corners. Preserve soft Home/illustration shadows and calm learning surfaces.

UX-DR5: Build one wrapping Home/Summary/Flashcards/Quiz navigation with rounded active state and function-themed visible focus. Learning tabs require an active session; navigation never generates or discards content/progress. Keep document information and the visible New session action on learning views without hover-only controls.

UX-DR6: Build Empty Home's centred introduction/white card, dashed rounded PDF upload zone, two labelled language/detail choices, visible concise external-sharing/material-restriction/temporary-session copy and unchecked per-upload acknowledgement. Generate Summary is disabled until one PDF, choices and acknowledgement exist; no external checks/transfers before acknowledgement.

UX-DR7: Build Active Home with read-only filename/locked settings, Continue studying and New session. Use equal-column desktop buttons and equal full-width mobile stack, 56px height, 16px/500 labels, 15px radii and 14px gap; Continue is green and New session light neutral #f2f3f5. Continue returns to the last learning tab (initially Summary) with preserved progress and focus at the visible destination.

UX-DR8: Build Summary as one selected-level white reading surface with clear headings/prose, original-source access and a route to the existing Quiz attempt. Keep reading/notices left aligned and preserve reading position when source inspection closes.

UX-DR9: Build Flashcards as one white front/back card with actual current/total count, Previous/Next and answer-side source access only. New cards and function returns show the front; function returns keep position. Clicking/keyboard reveal flips; source close preserves a revealed answer. End/restart reuses the accepted set from first front without generation.

UX-DR10: Build Quiz with four separate rounded answer controls, clear selection and explicit Confirm answer. Confirm stays neutral until selection; selection alone gives no feedback. Confirmation locks the answer and shows labelled correct/incorrect feedback; wrong answers show generated explanation in the fixed study language and source access. Next follows feedback; earlier confirmed answers remain reviewable/locked; drafts and position survive navigation.

UX-DR11: Build Quiz result/review with C/N, 100×C/N and wrong-question list using actual accepted count; never score an empty set. Review cannot alter result/confirmed answers. Restart clears only the current attempt and reuses the same accepted questions without generation or prior-attempt history.

UX-DR12: Build View source as a white sidepanel/full-width narrow-screen reader with filename, 1-based physical page, highlighted original-language excerpt and individually inspectable contributing passages. Preserve original excerpt language and left alignment; do not add a PDF viewer or factual-verification badge. Opening/closing preserves learning position/answer/progress; Close/Escape restores actual trigger focus.

UX-DR13: Build one shared white New session confirmation from active Home and learning tabs, explaining loss of PDF/session content/progress while preserving the device file. Cancel/Escape keeps all state and restores focus; confirm returns ordinary empty Home without forcing another upload. Subsequent startup needs fresh file/choices/acknowledgement; no separate Clear or active-session settings editor.

UX-DR14: Build one reusable rounded processing/status card. Announce only the actual Checking PDF, Extracting text, Generating summary, Generating flashcards or Generating quiz operation, with a real loading indicator ending on completion/failure. No fake percentage/time estimate, fabricated success or automatic retry; saved loading cannot imply extraction/live generation that did not occur.

UX-DR15: Reuse a document-error surface for detected unsupported/damaged/password/no-usable-text input and current insufficient/unreliable retained-text stops. Name only the detected condition and applicable manual retry/another-PDF recovery. No password field, unlocking/OCR/repair, inferred scan or blanket block on unknown full coverage/graphical omissions/generic diagnostics.

UX-DR16: Reuse a generation-error surface with concise Flashcards could not be created / Quiz could not be created wording as applicable, reason and manual Try again only where useful, plus access to ready functions. Preserve accepted Summary/cards/Quiz/progress during failed/retried operations. Missing setup offers available-material/setup guidance; retry cannot fix configuration. Technical cause codes/schemas/keys stay internal.

UX-DR17: Build a distinct nonblocking usable-content notice with short heading/explanation, actual remaining count or only an observed omission class/page. Keep it with accepted reliable text or valid reduced sets; never imply whole-PDF/factual verification. Reject malformed structures/invalid Summary/zero-item sets using error surfaces without invalid partial publication. Use four reusable outcome presentations (document error, generation error, notice, demo info) plus processing; historical 17-case/13-error counts do not freeze current policy.

UX-DR18: Build visibly labelled saved-demo information, matching language/level and ordinary source/practice flows without private keys/accounts. Explain own-PDF/fresh-generation limitations through existing information/error treatment; do not add a product mode switch, credential form, silent live fallback or wrong-variant substitution.

UX-DR19: Use concise direct English sentence-case interface text and consistent Home, Summary, Flashcards, Quiz, Norwegian Bokmål, English, Brief, Detailed, Try again and New session terminology. Interface feedback stays English while generated explanations use selected study language; filenames/source excerpts keep original language. No UI-language switch, technical jargon, unsupported retention/training/deletion/support claims or prototype review selectors in product flows.

UX-DR20: Implement labelled native file/select/checkbox/radio/button controls with natural keyboard/reading order, meaningful names, visible 3px function-themed focus and effective touch targets at least 44×44px. No required hover-only action; decorative illustration/logo icons are excluded from assistive reading.

UX-DR21: Contain focus while New session/source dialogs are open; support Escape, meaningful Close/Cancel/confirm controls and restoration to their actual triggers. Continue studying moves focus to its visible destination. Preserve revealed-card versus function-return distinctions and full progress through these focus changes.

UX-DR22: Provide labelled/announced processing and outcome statuses; never use colour alone for selection/function/success/failure. Verify actual rendered normal text ≥4.5:1, large text ≥3:1 and essential control/focus boundaries ≥3:1 across hover/selected/error/zoom states. Native labels/reading order/source language must remain usable with screen readers.

UX-DR23: Use one desktop-first responsive app. Stack startup fields/actions and simplify decoration on narrow screens; retain selected navigation/document wrapping and desktop placement. At widths ≤540px centre Flashcards/Quiz prompts, options/help/counts/feedback/results/notices/actions and short empty/loading/error cards, with mobile status icon above centred text. Keep Summary prose/notices and source excerpts left aligned. Essential controls reflow at 320px without horizontal page scrolling; verify zoom/long text.

UX-DR24: Retain only the existing 200ms canvas-colour transition and respect reduced motion. Avoid extra decorative animation, crowded/gamified styling, invented features and changes to selected identity; allow only small evidence-led spacing/copy refinements.

UX-DR25: Verify full UJ-1: empty startup → current-upload acknowledgement → truthful preparation/Summary → source inspection → Quiz request/explicit confirmation/wrong-answer sources/result/review/restart → Flashcards recall/sources/restart → active Home/Continue → cancelled and confirmed New session/empty Home. Also support Summary → Flashcards → Quiz; failed generation preserves other accepted work. Observe actual use and test real device/zoom/full keyboard/screen-reader behaviour in the built app rather than treating prototype automation as final evidence.

### FR Coverage Map

**Approved epic responsibility map.** Each active FR has one primary epic responsible for its domain implementation/completion. Earlier epics establish reusable parts; later epics must apply inherited requirements to their new functions and adapters. A primary assignment is not a waiver of a requirement in another flow, nor evidence that it has already been implemented. Full FR-42 completion belongs to Epic 3, after both practice functions exist; live validation remains separately owned by Epic 4.

| Requirement | Primary epic | Required outcome |
| --- | --- | --- |
| FR-1 | Epic 4 | Upload a study document |
| FR-2 | Epic 4 | Reuse the uploaded PDF |
| FR-3 | Epic 3 | Retain content and progress |
| FR-4 | Epic 1 | Choose output language |
| FR-5 | Epic 1 | Choose summary detail |
| FR-6 | Epic 1 | Read a structured summary |
| FR-7 | Epic 3 | Recall before revealing |
| FR-8 | Epic 2 | Test understanding |
| FR-9 | Epic 2 | Explain incorrect answers |
| FR-10 | Epic 2 | Report the result |
| FR-11 | Epic 1 | Inspect references |
| FR-12 | Epic 1 | View sources in a sidepanel |
| FR-13 | Epic 2 | Resume an unfinished quiz |
| FR-14 | Epic 1 | Use one active PDF |
| FR-15 | Epic 1 | Confirm New session |
| FR-17 | Epic 1 | Explain temporary sessions |
| FR-18 | Epic 1 | Ignore ended-session results |
| FR-19 | Epic 2 | Continue to Quiz |
| FR-21 | Epic 1 | Start a new session for different choices |
| FR-24 | Epic 2 | Confirm an answer |
| FR-25 | Epic 2 | Navigate and follow progress |
| FR-26 | Epic 2 | Review completion |
| FR-27 | Epic 2 | Restart the same quiz |
| FR-28 | Epic 2 | Prioritize question quality |
| FR-29 | Epic 2 | Adapt the question mix |
| FR-30 | Epic 3 | Prioritize card quality |
| FR-31 | Epic 3 | Navigate and resume cards |
| FR-32 | Epic 3 | Show sources after recall |
| FR-33 | Epic 3 | Repeat the same cards |
| FR-34 | Epic 1 | Separate location from support |
| FR-35 | Epic 1 | Cite supporting passages |
| FR-36 | Epic 1 | Withhold invalid summary references |
| FR-37 | Epic 2 | Deliver usable items only |
| FR-38 | Epic 4 | Use reliable extracted material |
| FR-39 | Epic 4 | Show processing and failure status |
| FR-40 | Epic 4 | Disclose text-scope omissions |
| FR-41 | Epic 4 | Stop on insufficient or unreliable text |
| FR-42 | Epic 3 | Run a labelled key-free demo |
| FR-43 | Epic 4 | Reject password-required PDFs |
| FR-44 | Epic 1 | Explain external processing |
| FR-45 | Epic 4 | Require current-upload acknowledgement |
| FR-46 | Epic 4 | Support provider claims |

#### Cross-cutting and supporting coverage

The following assignments keep the non-FR inventory visible in story design. Every epic verifies applicable security, accessibility, responsive, source, session and manual-retry boundaries for its own increment; these are acceptance obligations throughout, not a separate final hardening epic. Where one inventory entry spans several capabilities, the table identifies the foundation and the later completion/extension explicitly.

| Requirement set | Foundation / completion responsibility |
| --- | --- |
| NFR-1–NFR-5 | Epic 1 establishes content/authority, inert rendering, strict accepted-result validation, credential-free saved operation and temporary-state/log boundaries. Epics 2–3 extend these to practice. Epic 4 completes untrusted PDF/model, provider/credential and real-resource verification. |
| AR-1, AR-3–AR-4, AR-7, AR-19–AR-21, AR-31 | Epic 1 establishes the shared architecture/controller/contracts, session identity/lease-safe publication, source matching/original segments and typed Summary rendering. Epic 2 adds strict Quiz/set/source filtering; Epic 3 extends cards. Epic 4 adds worker/live contracts and proves cancellation/cost relevance on actual pipeline failures. |
| AR-2, AR-13–AR-14 | Epic 1 implements saved-session ownership, renewable server lease and cleanup of its actual working copies; Epic 4 extends the same lifecycle to browser File, uploads, extraction/worker tasks and raw copies with end-to-end deadline proof. No parser copy can be exempted because expiry existed earlier. |
| AR-5–AR-6, AR-8–AR-12, AR-15–AR-18, AR-22–AR-23, AR-29–AR-30 | Epic 4 owns reliable-text extraction/stops, isolated child/IPC/RSS/admission, staged one-shot startup, complete-context single-call live generation, durable numeric budgets/settlement and current terms/candidate evaluation. Earlier epics reuse applicable result/source/error rules and never simulate live work or initialise live accounting. |
| AR-24–AR-26, AR-28 | Epic 1 supplies the runnable Summary increment through native macOS/Windows and optional Docker, with portable README, loopback, protected context/approved assets and appropriate platform tests. Epics 2–3 extend that same package without new services. Epic 4 completes real-process/IPC/RSS/native-platform cleanup and numeric-cost persistence tests, including later-authorised live Docker directory mounting. Runtime/image locks and support targets are owned prerequisites, not success claims in this plan. |
| AR-27 | Epic 1 establishes safe default saved playback and permitted Summary assets in both languages/levels; Epic 2 supplies reviewed bilingual Quiz sets; Epic 3 supplies reviewed bilingual cards and verifies the complete key-free native/Docker demo. Epic 4 keeps live opt-in outside the learning UI without silent fallback. |
| SR-1–SR-4 | Applicable in every epic: fixed session scope, no restoration on ending, manual retry, state preservation, honest counts and v1 exclusions. Epic 1 establishes the shared lifecycle/error conventions; practice semantics complete in Epics 2–3; real upload/live failure paths complete in Epic 4. |
| EV-1–EV-2, EV-5 | Epic 4 owns the separately authorised T1 pilot, frozen source points/sampling/timing protocol, full 12+6+6 live matrix and effort comparison. Permission checks precede relevant material use. Blocked cases remain explicit; budget pressure cannot reduce thresholds/cases. |
| EV-3–EV-4, EV-6–EV-7 | Epic 1 applies permitted saved Summary/source/content/security/failure checks and evidence ownership; Epic 2 applies the same rubric to Quiz, Epic 3 to cards and the complete saved journey. Epic 4 completes real-PDF/live/provider/combined-source/negative checks and per-case quality evidence. Model/source review is never deferred for demo material simply because live evaluation comes later. |
| EV-8 | Epic 1 records initial README/stack rationale and checks assignment/rubric/deadline before delivery claims; each epic maintains permitted AI/decision/code-quality/test/reflection evidence. Epic 3 completes demo instructions, Epic 4 live/cost instructions and final reflection/acceptance evidence. |
| EV-9, UX-DR25 | Epic 1 verifies its actual Summary/source/Home/session journey, devices/keyboard/accessibility; Epic 2 adds the Quiz flow; Epic 3 observes/verifies complete saved UJ-1 in both practice orders; Epic 4 repeats affected real-PDF/live paths. Synthetic prototype acceptance is not substituted for actual built-app evidence. |
| UX-DR1–UX-DR7, UX-DR12–UX-DR14, UX-DR16–UX-DR24 | Epic 1 establishes selected tokens/identity, shell/Home/session/source/status/error/notice/demo components, accessible focus/controls, reflow and motion rules for the working Summary increment. Epics 2–3 extend component states and function tokens to their real practice views. Epic 4 completes document/live processing and failure variants. Essential unavailable future functions are never presented as working at an incremental checkpoint. |
| UX-DR8, UX-DR10–UX-DR11 | Epic 1 delivers the selected-level Summary reader; Epic 2 completes Summary-to-existing-Quiz navigation plus complete Quiz/feedback/result/review/restart behaviour. |
| UX-DR9 | Epic 3 owns front/back cards, answer-only sources, position/visibility rules, completion and same-set restart. |
| UX-DR15 | Epic 4 completes detected document-error/insufficient-text/unreliable-text handling on the real PDF pipeline, reusing the existing status surface. |

## Epic List

**Approved structure:** Four end-to-end user outcomes. Each increment is usable on its own after its stated prerequisites, and no epic requires a later epic to function. These are development checkpoints, not new product modes or a reduction of the final v1 scope. All four epics remain required for the agreed v1; Epic 3's complete saved demo does not establish live readiness. **Explicit user clarification:** Epic 3 means a key-free demonstration with pre-saved content only. Real PDF upload/checking/extraction and AI generation are implemented in Epic 4; no real parser, PDF processing, provider call, token/budget query or paid generation is a prerequisite for Epics 1–3. Demo original-page snapshots are permitted, pre-prepared assets checked against the approved PDF, not results of a runtime PDF parser. Saved loading must never be labelled as actual extraction or live generation.

### Epic 1: Read and verify a summary in a key-free temporary session

A student or examiner can run the app locally without credentials, choose the approved demo PDF and fixed language/detail, read a reviewed saved Summary, inspect original passages, return through Home/Continue, and cancel or confirm New session with the correct preservation/cleanup outcome. The increment provides a complete Summary/source/session journey without Quiz, Flashcards or external generation being prerequisites.

**FRs covered (primary):** FR-4, FR-5, FR-6, FR-11, FR-12, FR-14, FR-15, FR-17, FR-18, FR-21, FR-34, FR-35, FR-36, FR-44.

**Dependency:** None. This is the first runnable vertical increment.

**Implementation and UX boundaries:** Begin with the official Vite react-ts starter and FastAPI bootstrap, with compatible owned pins/locks before dependent features; this remains the required starting scope for future Epic 1 Story 1, not a separate technical epic. The backend contract owner defines pure canonical schemas/types before consumers, including future dependent contracts as required by the architecture. Build the single session/startup controller, immutable permitted demo original-page snapshot, reviewed Brief/Detailed Summary variants in both languages, shared source/shape validators, original-highlight rendering and server lease/cleanup. Apply the selected design tokens, Empty/Active Home, source and session dialogs, keyboard/focus/status/mobile rules. Clearly label saved playback; unsupported own-PDF/fresh-generation actions explain their live requirements. Saved operation, health and start/build must stay free of provider calls/keys/budget-file initialisation, even if a key exists in the host environment. Shared information/acknowledgement remains honest about what the demo actually does.

**Delivery and evidence within this epic:** Provide a working native macOS/Windows Summary increment and optional Docker packaging of that same codebase, approved assets only, loopback/same-origin service, safe build context and portable README. Verify the implemented lifecycle/cleanup, strict Summary/source failure cases, inert hostile-content rendering, accessible Summary journey and demo material permissions/quality. Do not defer security or source inspection to Epic 4. Full practice assets/FR-42 completion belong to Epic 3; real upload/worker/live evidence belongs to Epic 4. Earlier parser probes are not a substitute for either.

### Epic 2: Check understanding with Quiz and source-backed feedback

A student can move from Summary to the existing Quiz function, explicitly request its matching saved set, select and confirm answers, understand wrong answers through explanations/original passages, navigate/review locked answers, see the actual score and wrong-question list, and restart the same questions. Returning to Summary or sources preserves draft choices, confirmed answers and position.

**FRs covered (primary):** FR-8, FR-9, FR-10, FR-13, FR-19, FR-24, FR-25, FR-26, FR-27, FR-28, FR-29, FR-37.

**Dependency:** Epic 1's accepted session, source validator/reader, typed API and saved delivery. No dependency on Flashcards or live generation.

**Implementation and UX boundaries:** Extend the existing contracts/services/saved adapter and controller for reviewed bilingual Quiz sets; do not create another session store or generation path. Keep four separate options, explicit Confirm, immutable confirmed answers, wrong-answer explanation/source access, actual C/N percentage, completion/review and same-set restart. Define whole-structure rejection before item-source filtering, whole-item exclusion for any bad reference, nonempty reduced sets with real counts/notices and zero-item failure. Reuse shared notices/errors/session ending and focus rules; loading saved assets must not claim a live AI operation. Navigation/review/restart never makes generation calls.

**Evidence within this epic:** Review saved question correctness, variety/unambiguous keys and separate/combined source support under the same rubric as live material. Verify reduced/zero/malformed/late sets, 6/8 = 75%, manual retry preserving Summary/Quiz state, source-close focus, keyboard/320px mobile and inherited native/Docker execution. Cards are not needed to demonstrate the complete Quiz domain.

### Epic 3: Practise recall with Flashcards and complete the key-free study journey

A student can request matching saved cards, recall before revealing the answer, inspect sources only on the back, move through the actual set, return from another function at the same card's front, close sources without hiding a revealed answer, and restart the same cards. The examiner can now run the complete labelled Summary/Quiz/Flashcards/source/Home/New session demo in both languages and Summary levels without a key or paid account.

**FRs covered (primary):** FR-3, FR-7, FR-30, FR-31, FR-32, FR-33, FR-42.

**Dependency:** Epic 1's shared session/source/delivery; Epic 2's validated-set acceptance and working Quiz for the complete integrated demo. No dependency on the live adapter/PDF worker.

**Implementation and UX boundaries:** Add reviewed bilingual card sets through existing canonical contracts and saved adapter, reusing the strict-structure/source-subset pipeline. Keep counter/navigation/end/restart, front/back accessibility, answer-side source visibility and different function-return versus source-close semantics. Verify navigation retains both practice states. Complete the approved shareable demo asset matrix and README on the already-runnable native/optional-Docker package. No new app mode selector, credential form, wrong-language/level fallback or silent live calls.

**Evidence within this epic:** Verify each saved card's correctness/source support and actual reduced counts. Exercise and observe complete UJ-1 in Summary → Quiz → Flashcards and Summary → Flashcards → Quiz order, both languages/levels, source interactions, Home/Continue, Cancel and confirmed ending. Check real devices/zoom/long text, keyboard/screen-reader behaviour and setup/build/start on stated targets; report actual supported/tested configurations. This completes saved-demo FR-42 delivery; it does not pass the separate live integration/quality gate.

### Epic 4: Create reliable study material from an own PDF within verified limits

A student with explicitly configured live operation can upload a permitted own PDF, receive a source-backed Summary and request cards/Quiz from the same accepted extraction, using the complete existing learning/source/session flows. Actual preparation/generation status, evidence-based omission notices, insufficient/unreliable-text stops, manual recovery and protected state make failures understandable. Transfers and charges remain bounded by current acknowledgement, provider/material permissions, full-request context checks and restart-safe project accounting.

**FRs covered (primary):** FR-1, FR-2, FR-38, FR-39, FR-40, FR-41, FR-43, FR-45, FR-46.

**Dependency:** Epics 1–3's complete learning flows, canonical accepted results, source checks and state/validation/delivery foundation. This is the separate parser/live/cost/educational-quality risk boundary; it enables own-PDF operation without rewriting the saved demo.

**Implementation and UX boundaries:** Complete backend-owned API/model/worker IPC contracts and validated runtime dependencies before their consumers. Implement registered one-shot startup, bounded upload, asynchronously supervised extraction child, original-versus-retained page scope, exact/NFC-whitespace source matching, truthful read-only phase polling and current-browser continuation. Enforce all byte/page/text/time/workspace/shared-slot/soft-RSS bounds and responsive controls. Add the fixed-route single-request OpenRouter adapter for all three functions, full retained-context preflight, no automatic retries/fallback/tools/repair/refill, per-upload acknowledgement and current-session atomic publication. Implement durable content-free numeric reservations/settlement, no-reset US$5/8192 ceilings, provider lifetime limits and actual terms/settings checks. Missing setup remains an honest failure with available saved material, never a silent substitute for failed live output. Preserve native/Docker isolation/scratch and a persistent external cost directory only when relevant live use is authorised; demo remains independent.

**Evidence and completion gates:** Use owned boundary/failure/hostile fixtures to prove wrong-page/Unicode/source rejection, reliable-text omissions/stops, duplicate/stale intents, process hangs/crashes/parent loss, upload/parser/generation deadlines, soft RSS monitoring failures, capacity/admission, lease wake/expiry, raw/task cleanup and atomic cost corruption/restart/unknown settlement on actual target platforms. Before any external content transfer or cost, obtain the separate live-call/material authorisation and verify endpoint/account/context/cost gates; this plan itself grants none. Then run the T1 pilot, freeze the manual evaluation protocol, and complete/report the unchanged 12 Summary + 6 card + 6 Quiz matrix and usefulness/timing evidence. pypdf and Gemini/Vertex remain provisional until their relevant evidence passes. Record blocked cases without shrinking thresholds/cases/budget, complete README/reflection/delivery evidence and retest affected full journeys.

### Sequencing, shared files and approval boundary

The approved order is **Epic 1 → Epic 2 → Epic 3 → Epic 4**. Each checkpoint must work using only its own and completed earlier functionality. First bootstrapping/pins and then canonical contracts precede dependent features inside these epics; they are not separate backend/frontend/setup epics. Individual stories will be ordered in Step 3 so none requires a future story to function.

**Overlap review:** All epics touch canonical contracts and the single controller for integration. That is necessary shared ownership, not a reason to duplicate them. Upload/status/permissions/extraction/cancellation/live accounting belong together in Epic 4 because they share the preparation/session/worker services and failure gates; they are not split into technical-layer epics. Quiz and Flashcards share accepted-set validation, navigation and source components but have distinct practice state machines and independently useful learning outcomes. Implement common set validation in Epic 2 and reuse it in Epic 3, while the backend contract owner keeps schemas/frontend/demo consistent. Packaging begins in Epic 1 and evolves with the same app rather than becoming a separate last-minute infrastructure epic. Actual learning-flow feedback from Epics 1–3 can inform local refinements before the live integration risk is taken on, without reopening accepted product requirements.

**Epic approval recorded:** Camilla approved all four epics, explicitly clarified saved key-free demo versus real PDF/AI scope, and selected C for story creation. All 42 FRs remain assigned; NFR/source/UX obligations are inherited by every applicable story. Approval covers planning only.

**Story review protocol:** All 22 stories (1.1–1.6, 2.1–2.3, 3.1–3.3, 4.1–4.10) are approved and appended below with their original acceptance blocks unchanged. No story or workflow menu awaits approval. The four epic reviews, consolidated coverage tables and Step 4 final validation are complete, and Camilla's terminal C completed the workflow. Applicable security/source/UX checks belong to each introducing story and are not deferred to final handoff. Personal final-PDF selection, prior API-call/cost approval, approved UX/PRD/source reliability, native startup and optional Docker remain binding. Planning has executed no app implementation, real tests/provider calls or publication.

## Epic 1: Read and verify a summary in a key-free temporary session

A student or examiner can use reviewed pre-saved Summary material in a fixed-language/detail temporary session, inspect original passages, return through Home/Continue and confirm or cancel New session. Native and optional Docker delivery remain key-free. Real PDF processing and AI generation belong to Epic 4.

**Story progress:** All six Epic 1 stories are approved for planning. The coverage review at the end of this epic records all 14 primary FRs, applicable security/source/UX obligations and later extensions. Camilla authorised the next story after approving 1.6; Epic 2 now begins. This marks story planning complete for Epic 1, not implemented feature/platform readiness. The final-PDF prerequisite on 1.2 remains open and Docker remains optional.

### Story 1.1: Run the local app without private credentials

As a student or examiner,
I want to build and start the local app from documented commands without an API key or paid account,
So that I can open the starting screen and know the saved-content demonstration can run on my computer.

**Acceptance Criteria:**

**Given** a clean checkout and the documented prerequisites,
**When** the bootstrap owner creates the first runnable application,
**Then** it uses the official Vite `react-ts` starter with React/TypeScript and one small Python/FastAPI API process,
**And** compatible supported Python/Node/package versions and canonical version/lock files are verified and recorded before dependent feature work, without independent `latest` choices,
**And** the increment contains only the modules/contracts required for this bootstrap, without databases, cache services, additional API workers, a PDF parser or a model SDK.

**Given** this application has been built,
**When** I run the documented native demonstration command,
**Then** one FastAPI process serves the built frontend and a minimal API health response on host loopback and the same origin, without a separate Node frontend runtime,
**And** API routes and frontend asset/client routing resolve correctly with the chosen versions,
**And** the API health response has a minimal pure backend-owned contract and matching frontend type wherever consumed, without introducing feature schemas or values that this story does not use.

**Given** I open the running app,
**When** Home is displayed without an active session,
**Then** I see the English AI Study Buddy identity and a clear saved-content demo label using the selected Home colours/type and the wrapping Home/Summary/Flashcards/Quiz navigation,
**And** Home is the active view and the learning links are unavailable without a session,
**And** implemented controls have meaningful labels, natural keyboard order, visible focus and usable 320px reflow, without implying that PDF processing, study content or not-yet-implemented functions are already working.

**Given** no private key/paid account/cost file exists, or a test environment contains an unrelated dummy provider key,
**When** build, startup, health checks and Home rendering run,
**Then** they make no provider/model/token/billing/budget requests and require or initialise no live cost file,
**And** an environment key cannot enable live behaviour or appear in browser bundles, HTML, responses, exposed errors or ordinary logs,
**And** runtime configuration, private test PDFs, extracted study data and local budget/sidecar files are excluded from committed or browser-served assets.

**Given** a contributor is running local development,
**When** they follow the documented Vite and single-FastAPI development commands,
**Then** development requests use explicit local proxy/origin rules and do not create another session-state owner,
**And** the documented Windows baseline uses manual backend restart with Vite HMR rather than relying on autoreload/multiple-worker subprocess behaviour,
**And** shutdown leaves no app-owned bootstrap process running and a restart requires no hidden service or provider dependency.

**Given** the native bootstrap is ready for review,
**When** its build/start/health/Home smoke checks are performed on native macOS and Windows,
**Then** README records the exact prerequisites, canonical install/build/development/demo commands, tested OS/runtime combinations and observed results,
**And** a missing prerequisite or local startup failure is explained without exposing credentials or claiming that provider setup/retry will fix it,
**And** unavailable platform evidence is reported as unverified or blocked, never a passing support claim; the story is not accepted as verified on both targets until the native checks pass,
**And** first installation/build may download public dependencies, without promising an internet-free first setup.

**Traceability:** FR-42 contributes the key-free local-start foundation only; complete Summary/Quiz/Flashcards demo acceptance remains in Epic 3. Applies NFR-4 (credential boundary), NFR-5 (no ordinary study-data persistence/logging in the introduced paths), AR-1, AR-24, AR-27, AR-28, AR-31, SR-4, EV-8 and the applicable shell/control portions of UX-DR1, UX-DR3, UX-DR5, UX-DR18–UX-DR20, UX-DR22–UX-DR24. These references do not claim the entire parent requirements are completed by this bootstrap.

**Scope and sequencing:** First story; no story prerequisite. This is the architecture-required starter/bootstrap increment. It delivers native key-free startup and a truthful accessible shell only. Full upload/settings/session interactions, saved content/source acceptance, detailed component visuals and optional Docker are subsequent stories inside Epic 1; this story can run and be tested without them. Real PDF parsing/extraction and AI generation belong to Epic 4. Future Docker/image choices must be pinned before their packaging consumers, without changing the native locks independently.

**Planning approval:** Approved by Camilla on 28 November 2026. This approves the story and its acceptance criteria for later implementation; no implementation or platform test is claimed.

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

**Planning approval:** Camilla approved Story 1.2 and its six acceptance criteria on 28 November 2026, subject to the explicit final-PDF prerequisite above. No implementation, final document choice, saved asset preparation or app test is claimed.

### Story 1.3: Keep a demo study session isolated, temporary and safe to end

As a student,
I want my selected demo PDF, fixed study choices and accepted material to belong to one temporary session that expires or ends safely,
So that another tab, an expired session or a late response cannot revive or overwrite my study state.

**Acceptance Criteria:**

**Given** the native app from Story 1.1 and the approved assets/contracts/validator from Story 1.2,
**When** the backend contract owner implements the local session service and its typed control/accepted-material operations,
**Then** the pure backend-owned contracts and derived frontend types define opaque session/attempt identities, fixed nb|en and brief|detailed choices, current-upload acknowledgement, lease wire clock/unit semantics and safe typed outcomes before any consumer depends on them,
**And** one FastAPI-owned process-local store is the only session authority; client filenames/IDs, saved-content instructions and model-like text cannot create ownership or mutate the fixed choices,
**And** the service can be exercised through independent local integration tests without a future Home/Summary view, PDF worker, model/provider call, private key, database or cost-file initialisation,
**And** only Camilla's separately selected/approved final demo PDF and Story 1.2 accepted assets may serve as real demo material; synthetic owned fixtures are clearly labelled tests and cannot establish final demo acceptance.

**Given** a valid request for the approved predefined demo PDF, one language/detail pair and active acknowledgement,
**When** the service admits a session,
**Then** it assigns a fresh app-owned identity and fixed choices, records acknowledgement for that accepted document instance and uses only its permitted immutable original-page snapshot,
**And** a new session for the same PDF still requires fresh choices/acknowledgement; settings cannot be edited or borrowed from another tab/session after admission,
**And** each tab can hold a distinct identity; at most two reserved/active/awaiting-cleanup workspaces exist, with atomic admission and no eviction or hidden queue,
**And** missing choices/acknowledgement, an unapproved demo document or full capacity returns a safe typed failure without altering another valid session,
**And** no PDF is uploaded/extracted and no external request is made by this saved-demo admission.

**Given** an admitted session and server-owned time,
**When** access, renewal or expiry is evaluated,
**Then** expiry is checked before every access/renewal against 30 minutes since the last server-accepted contact/renewal; unknown or expired identities cannot renew or reconstruct a workspace,
**And** the control contract supports a text-free local heartbeat every 60 seconds for the later browser consumer, without waiting for typing/clicks or invoking a provider,
**And** server work and client-supplied timestamps cannot extend the lease, blur alone is not an end command, and no absolute four-hour cutoff is added,
**And** owned-clock tests verify accepted renewal, the exact expiry boundary, delayed/wrong-session heartbeats and quiet-reading versus expired/wake cases without a real 30-minute test wait,
**And** expiry/cleanup of actual session-held copies meets the 30-second sweep plus five-second release target and deletion within 31 minutes after last accepted contact while the service operates; this does not promise timed JavaScript erasure while a browser is suspended.

**Given** an admitted session and either cancellation of the student's end-confirmation or a confirmed end command,
**When** the service receives only the commands authorised by that outcome,
**Then** cancellation sends no destructive command and leaves accepted document/choices/acknowledgement/material untouched,
**And** confirmed ending invalidates immediately before cancellation/release, is idempotent, releases that session's in-memory references/tasks and returns a typed ended outcome; awaiting-cleanup capacity is not released early,
**And** later reads/renewals cannot restore the ended identity, including after an unreachable/delayed end response or backend restart,
**And** ending cannot delete the original device file, the separately approved shared demo assets or project cost state, and stores no ordinary session history,
**And** the contract requires the later browser consumer to clear its own identity/content/progress synchronously on confirmed New session, but this story does not claim that future confirmation UI is already implemented.

**Given** a current session/attempt and a saved Summary candidate selected only from that session's fixed choices,
**When** the local saved-material service validates and publishes it or receives a delayed/duplicate result,
**Then** it reuses Story 1.2 strict whole-Summary/source checks and publishes accepted content, attached original sources and evidence-based notices atomically only for the current session/attempt,
**And** it withholds an invalid Summary entirely and preserves any previously accepted valid material on failure, without fallback to a different language/level, live output, automatic repair or automatic repeat,
**And** explicit newer attempts, ending or expiry make older results stale; stale/duplicate/wrong-session results cannot mutate or reconstruct working state,
**And** relevance is independent of the later selected view: local navigation/source inspection must not cancel valid work, clear cached accepted material or force navigation on publication,
**And** a failed attempt can be retried only by an explicit fresh caller intent; saved loading never claims real PDF extraction or live AI generation.

**Given** independent clients and owned positive/negative fixtures,
**When** local session integration checks exercise creation, reading, accepted-material publication, renewal, ending, restart and cleanup,
**Then** tests cover distinct tab identities, two-workspace capacity including cleanup, fixed choices/fresh acknowledgement, unknown/expired/ended IDs, delayed/duplicate attempts, source/shape rejection and accepted-state preservation,
**And** ordinary app/SDK/error logs and exposed failures contain no credentials, raw PDF/page text, Summary/excerpt content or private paths; internal causes map to safe typed outcomes for the future UI,
**And** startup/health/control/saved-material paths remain provider-free and do not create a budget file even if a host environment has a dummy key,
**And** a backend restart restores no workspace or ordinary study history; shared approved demo assets remain available only for a fresh admission,
**And** native checks document observed behaviour without claiming that future browser practice, parser processes, Docker or live generation have been implemented or verified.

**Traceability:** Establishes the service/contract portions of FR-14, FR-15, FR-17, FR-18, FR-21, FR-36 and FR-44–FR-45, plus saved-session contributions to FR-4–FR-6, FR-11, FR-35 and FR-42. Complete user-facing/session/practice and actual external-transfer flows still need later stories/Epics 2–4. Applies NFR-1, NFR-3–NFR-5; AR-1–AR-4, AR-7, AR-13–AR-14, AR-19–AR-21, AR-27, AR-31 and the two-workspace admission portion of AR-17; SR-1–SR-4; EV-4, EV-6–EV-7 and applicable interaction/state obligations of UX-DR5–UX-DR8, UX-DR13–UX-DR14, UX-DR16–UX-DR19. The final-PDF prerequisite from Story 1.2 remains binding and is not satisfied by synthetic tests.

**Scope and sequencing:** Depends only on approved Stories 1.1–1.2. Deliver the minimal independent local session/control/saved-Summary service, pure schemas/types and owned-clock/multi-client integration checks. This foundational story protects session data before the browser reader depends on it; it is not a separate backend epic. No later UI is needed to run/verify these operations. Home settings/start/confirmation rendering, the React controller's visible transitions, Summary reading/source panel and their full accessibility checks are subsequent Epic 1 stories; they must consume this one authority and implement the stated client-clear/heartbeat/wake rules. No worker/upload/runtime parser/model adapter, paid calls or persistent ordinary study data is introduced. Actual extraction/process/task cleanup extends these verified session rules in Epic 4.

**Planning approval:** Camilla approved Story 1.3, its six acceptance criteria and proposed scope on 28 November 2026. This approves planning only; no service implementation, app tests or final demo-PDF approval is claimed.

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

**Planning approval:** Camilla approved Story 1.4 with all seven acceptance criteria and the proposed scope on 28 November 2026, explicitly retaining alignment with the approved UX and PRD. This is planning approval, not implemented UI, browser-test evidence or final demo-PDF approval.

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

**Planning approval:** Camilla approved Story 1.5 with all six acceptance criteria and the proposed scope on 28 November 2026, explicitly retaining the approved source-panel UX and source-reliability requirements. This is planning approval, not implemented UI, verified app behaviour or approval of the final demo PDF.

### Story 1.6: Run the same key-free summary demonstration with optional Docker

As a student or examiner,
I want a documented optional Docker way to run the same saved Summary/source/session demonstration as the native app,
So that I can use a suitable local setup without private AI credentials, a paid AI account or a different learning experience.

**Acceptance Criteria:**

**Given** the runnable native Summary/source/session increment from Stories 1.1–1.5 and Camilla's separately approved final demo PDF/assets,
**When** the bootstrap/delivery owner prepares container packaging,
**Then** compatible exact Node/Python/base-image/platform baselines are verified and pinned before packaging consumers, using the same canonical application dependency locks as native operation,
**And** a dedicated `.dockerignore` and narrow COPY allowlist exclude private T1–T3/test PDFs, private extracted artifacts, .env/secrets, the whole local cost directory/sidecars, .git, session logs, unrelated planning and caches before any context transfer/build cache/image creation,
**And** only the selected approved PDF/page snapshot/saved Summary variants and required application build inputs enter the intended stages; synthetic fixtures cannot stand in for Camilla-approved final demo assets,
**And** context inclusion is checked before the first actual build using owned sentinel/manifest checks; Git ignore or deleting a secret in a later image layer is not accepted as protection,
**And** no provider credentials or local private data are passed as image build arguments, copied from broad workspace roots or embedded in layers.

**Given** the verified packaging inputs,
**When** the optional local image is built and started through the documented one-service wrapper or equivalent command,
**Then** a Node/Vite build stage produces the frontend and a Python runtime stage contains only the backend, built UI and approved demo resources required at runtime,
**And** one FastAPI process serves UI/API on the same origin without a separate Node frontend runtime, extra API workers, database/cache/proxy services or a PDF worker in this saved-only increment,
**And** runtime uses a non-root user and an exec-form application launch with appropriate init/signal forwarding/reaping, with API/static-route precedence verified,
**And** published host access is explicitly loopback-only; the container's internal listening address is documented separately and does not imply public host binding,
**And** required file/scratch permissions work for that non-root user without granting broad host filesystem access.

**Given** a host with no AI key, paid AI account, budget file or cost-directory mount, or a test environment containing a dummy provider key,
**When** build, startup, health and the saved Summary/source/Home/New session flow run,
**Then** the app remains explicitly in labelled saved playback with no provider/model/token/billing/budget request, live cost-file initialisation or environment-key-triggered live behaviour,
**And** all four reviewed nb|en × brief|detailed Summary variants use the same strict source/shape acceptance, selected interface, original excerpts and source-panel focus/reading-state rules as native operation,
**And** missing/rejected variants or own-PDF/fresh-generation actions receive the existing honest information/error treatment, without another language/level, synthetic success, automatic repair or silent live fallback,
**And** no app mode selector, credential form, new source-quality claim or divergent container-specific UX is introduced,
**And** this increment is the Summary/source/session demo only; the complete saved Quiz/Flashcards demonstration remains Epic 3 and real PDF/AI processing remains Epic 4.

**Given** running saved sessions and any app-owned temporary state,
**When** confirmed New session, expiry, graceful container stop, forced stop or container restart/recreation occurs,
**Then** the existing immediate invalidation and lease/release/cleanup rules apply to resources this increment actually creates, with tested bounded shutdown rather than assuming init alone proves cleanup,
**And** session data is memory-only or uses verified ephemeral scratch such as supported tmpfs, never an ordinary study-data volume or retained session artifacts in a stopped container's writable layer,
**And** a new process/container restores no PDF/session identity, accepted Summary/excerpts or practice state from a previous working session; approved shared demo assets and original device files remain unchanged,
**And** stop/kill/restart checks verify actual signal handling, process termination and absence of retained app-owned working copies without depending on process finally blocks alone,
**And** demo requires no cost mount and never deletes/resets project costs; future separately authorised live Docker operation must mount the persistent project cost DIRECTORY outside image/layer and permit only one live API instance, native or container, without claiming that future path is implemented here.

**Given** native and optional Docker delivery of this same codebase,
**When** an examiner follows README from a clean checkout,
**Then** README documents prerequisites and canonical native install/build/start commands for macOS/Windows plus the optional Docker build/start/stop commands, local URL, approved saved-content scope and concise setup/troubleshooting guidance,
**And** native operation continues to work without Docker and built frontend assets are produced by the documented build rather than assumed present in the clone,
**And** setup records actually tested native OS/runtime and Docker host/CPU/image combinations; unsupported or unavailable evidence is labelled unverified/blocked instead of inferring native Windows support from a Linux-container pass or container support from a native pass,
**And** first setup may download public dependencies/base images, without a claim of internet-free first installation or a promise that container/VM limits prove native parser/RSS behaviour,
**And** README maintains source/quality/session/privacy boundaries and relevant stack/delivery rationale for permitted reflection evidence; it does not require or claim live account configuration, calls or paid access for the demo.

**Given** the optional container artifact and existing native positive/negative checks,
**When** the delivery owner verifies the runnable Summary/source increment,
**Then** evidence covers both languages/levels, exact selected variants, source location/original highlighting/multiple references, Home/Continue, Cancel/confirmed New session, expiry/restart and accessible responsive behaviour through the same app,
**And** malformed/bad-source/missing assets remain rejected, ordinary logs/errors expose no study content/credentials/private paths, and source matching is never presented as factual verification,
**And** context/stage/final-image inspection verifies approved inclusions and private sentinel exclusions, non-root operation, loopback publication, provider-free default and actual scratch/process shutdown behaviour,
**And** findings identify the exact versioned artifact/host configuration and distinguish automated checks from manual source-support/accessibility/observed-use review; synthetic fixtures remain tests rather than final demo material,
**And** private resources are not transferred to a remote builder or image registry, and no public launch/image publication is part of this story's delivery,
**And** parser-child/IPC/soft-RSS/parent-loss/live-cost evidence remains explicitly deferred to Epic 4 instead of being declared passed by saved-only container tests.

**Traceability:** Contributes native/optional-Docker delivery to FR-42, while complete saved Quiz/Flashcards acceptance remains Epic 3. Preserves the implemented FR-4–FR-6, FR-11–FR-12, FR-14–FR-15, FR-17–FR-18, FR-21 and FR-34–FR-36 behaviour without changing it. Applies NFR-1–NFR-5; AR-1, AR-3–AR-4, AR-13–AR-14, AR-19–AR-21, AR-24–AR-28, AR-31; SR-1–SR-4; EV-3–EV-4, EV-6–EV-9; inherited UX-DR1–UX-DR8, UX-DR12–UX-DR14, UX-DR16–UX-DR25 for the introduced Summary/source/Home/session surfaces. AR-26's future live-cost mount and AR-28's real parser/platform proofs are preserved requirements, not claimed implemented by this saved-demo packaging.

**Scope and sequencing:** Depends only on approved Stories 1.1–1.5. Package the existing code/approved assets, portable commands and verification evidence as the already-adopted optional delivery path; it is not a separate deployment product, technical epic or redesign. Native macOS/Windows remains available without Docker. Camilla must first select/approve the final demo PDF before Story 1.2 implementation; neither story approval nor synthetic content fulfils that prerequisite. Runtime PDF processing/AI generation and their process/cost safeguards remain Epic 4. This planning task chooses no actual image/runtime versions and performs no dependency downloads, Dockerfile/Compose edits, builds, containers, remote transfers or publication.

**Planning approval:** Camilla approved Story 1.6 with all six acceptance criteria and the proposed scope on 28 November 2026, explicitly confirming Docker is optional and normal local startup must continue to work. This is planning approval, not a completed build, platform proof or final demo-PDF approval.

### Epic 1 planning review and authorised continuation

**Six approved stories:** 1.1 local native startup; 1.2 permitted, reviewed saved Summary assets; 1.3 isolated temporary session service; 1.4 Home/settings/Summary/browser lifecycle; 1.5 original-source sidepanel; 1.6 optional Docker delivery of the same app. Every story has only earlier prerequisites, with 6/6/6/7/6/6 approved Given/When/Then blocks. Docker remains optional and native macOS/Windows startup remains required.

| Primary requirement | Approved stories providing its Epic 1 scope |
| --- | --- |
| FR-4 — Fixed study language | 1.2, 1.3, 1.4; 1.6 preserves native/container parity |
| FR-5 — Fixed Summary detail | 1.2, 1.3, 1.4; level does not define future Quiz/card variants |
| FR-6 — Structured selected-level Summary | 1.2, 1.4; complete strict acceptance precedes rendering |
| FR-11 — Original references | 1.2, 1.5; original-language text and physical-page identity |
| FR-12 — Source sidepanel/preserved place | 1.5; later practice-specific answer/progress extensions remain Epics 2–3 |
| FR-14 — One document/fixed session | 1.3, 1.4 |
| FR-15 — Cancel/confirm New session | 1.3, 1.4; synchronous browser clear and backend invalidation |
| FR-17 — Temporary session/no reload recovery | 1.3, 1.4, 1.6 |
| FR-18 — Ended-session results cannot revive | 1.3, 1.4, 1.5 |
| FR-21 — New session for changed choices | 1.3, 1.4 |
| FR-34 — Location differs from semantic support | 1.2, 1.5; 1.6 preserves this boundary |
| FR-35 — Separate supporting passages | 1.2, 1.5 |
| FR-36 — Any bad Summary source withholds the whole candidate | 1.2, 1.3, 1.4, 1.5 |
| FR-44 — Visible external-processing/material explanation | 1.4, preserving honest saved-demo versus future live scope |

**Cross-cutting review:** NFR-1–NFR-5 are addressed by the typed/untrusted-data boundaries, inert rendering, strict whole-response/source gates, credential-free operation, temporary session/copy rules and permitted-evidence ownership in these stories. The applicable UX-DR1–UX-DR8, UX-DR12–UX-DR14 and UX-DR16–UX-DR24 scopes are assigned across 1.1–1.6; the Summary/Home/source/session portion of UX-DR25 is exercised. Quiz/card-specific presentation/state requirements (UX-DR9–UX-DR11), document-error/extraction behaviour (UX-DR15), full-practice UJ-1 and real-PDF/live obligations remain explicitly assigned to later epics. Security, sources and UX are extended in those epics rather than treated as permanently completed by this first increment.

**Handoff retained:** No final demo PDF is chosen by story approval; Camilla's selection/approval precedes 1.2 implementation. Runtime/dependency/image pins and canonical schemas are implementation-owner prerequisites before consumers. Test/quality/platform evidence described above is still to be produced. Complete saved Quiz/Flashcards demo remains Epic 3; actual PDF/AI/provider/US$5-budget/process verification remains Epic 4. All 42 active FRs retain their approved epic assignment; story-level coverage for later epics remains in progress.

**Continuation authority:** After approving all six stories, Camilla explicitly instructed “Fortsett til neste brukerhistorie.” That instruction authorises the next story in the approved Epic 1 → Epic 2 → Epic 3 → Epic 4 order once this coverage check passes; no redundant transition permission is required. Epic 2 story review now starts at 2.1. No implementation, builds, live calls or final workflow validation are authorised or claimed by this planning transition.

## Epic 2: Check understanding with Quiz and source-backed feedback

A student requests the matching saved Quiz in the existing temporary session, selects and explicitly confirms answers, inspects wrong-answer support and resumes the same attempt. The epic also delivers actual results/review and same-set restart without new generation.

**Primary FRs:** FR-8, FR-9, FR-10, FR-13, FR-19, FR-24, FR-25, FR-26, FR-27, FR-28, FR-29, FR-37.

**Story progress:** All three Epic 2 stories are approved below, including result/review/same-set restart. The coverage review at this epic’s end records its 12 primary FRs and inherited security/source/UX duties. Camilla approved 2.3 and instructed the next story on 1 December 2026, authorising continuation to Epic 3 after the review. This is story-planning completion only. Only Camilla's later selected/approved final demo PDF is allowed; synthetic data remains clearly labelled tests.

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

**Planning approval:** Camilla approved Story 2.1 with all six criteria and the proposed scope on 28 November 2026, explicitly retaining structure/correctness/source-reference rules and requiring use of only the final demo PDF she later approves. No final document, saved set, implementation or test evidence is approved or produced by this planning decision.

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

**Planning approval:** Camilla approved Story 2.2 with all seven criteria and the proposed scope on 28 November 2026, explicitly retaining the approved Quiz UX, confirmation, locked answers, source references and preserved progress. This is planning approval only, not implemented/tested Quiz behaviour or final demo-PDF approval.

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

**Planning approval:** Camilla approved Story 2.3 with all six criteria and the proposed scope on 1 December 2026, explicitly retaining result/review/same-Quiz restart under the approved UX and PRD. This is planning approval, not implemented/tested Quiz behaviour or final demo-PDF approval.

### Epic 2 planning review and authorised continuation

**Three approved stories:** 2.1 reviewed bilingual saved Quiz sets with strict structure/source acceptance; 2.2 explicit request, selection/confirmation/feedback/source/navigation/resumption; 2.3 actual results, locked review and restart of the same set. The approved criteria counts are 6/7/6 and dependencies point only to earlier approved work.

| Primary requirement | Approved stories providing its Epic 2 scope |
| --- | --- |
| FR-8 — Normally ten questions/four alternatives/one correct answer | 2.1, 2.2; quality may justify a smaller accepted set |
| FR-9 — Immediate wrong-answer explanation/source access | 2.1, 2.2; 2.3 preserves feedback before results and during review |
| FR-10 — Actual correct count/percentage/wrong-question list | 2.3; only confirmed answers and actual accepted N contribute |
| FR-13 — Resume the same attempt/position | 2.2, 2.3; drafts, locked answers, review state and source-close are preserved |
| FR-19 — Summary route to existing Quiz | 2.2; no separate post-Summary set or automatic request |
| FR-24 — Explicit confirmation/locked answer | 2.2; 2.3 cannot edit it in review |
| FR-25 — Next/progress/locked earlier questions | 2.2; 2.3 extends actual-count/result/review handling |
| FR-26 — Completed-question/answer/explanation/source review | 2.3 |
| FR-27 — Explicit restart of same questions | 2.3; fresh practice state without new content or PDF session |
| FR-28 — Smaller set rather than padding | 2.1, 2.2; 2.3 scores its actual denominator |
| FR-29 — Source-appropriate factual/understanding/application mix | 2.1; 2.2 displays those reviewed questions without new modes |
| FR-37 — Whole bad-reference item omitted/nonempty subset or failure | 2.1, 2.2; malformed structures reject the whole reply first |

**Cross-cutting review:** NFR-1–NFR-5 extend to inert Quiz content, whole-shape-before-source acceptance, app-owned counts/identity/actions, private-key/log/data boundaries and current session/attempt checks. Existing original-source matching and sidepanel semantics are reused, with human original-PDF correctness/support review and the unchanged per-case/same-item thresholds. UX-DR10–UX-DR12 are represented in the question/confirmation/result/review/source stories, together with inherited navigation, session, error, focus, responsive and accessible interaction requirements; the Quiz portion of UX-DR25 is exercised. Source-location acceptance and numerical practice score prove neither factual correctness nor learning gain.

**Retained boundary:** Full saved Summary/Quiz/Flashcards demo acceptance and both practice orders remain Epic 3. Real PDF/AI/provider/cost/process verification remains Epic 4. Story acceptance creates no final demo PDF or material permissions; Camilla's personal selection/approval before 1.2 implementation still applies. Native startup remains usable without Docker and the optional container runs the same selected UX/content/validation rules. None of the planned native/container/quality/accessibility tests has been executed by this decomposition.

**Continuation authority:** After approving Story 2.3 and its scope/criteria, Camilla explicitly said “Fortsett til neste brukerhistorie.” All three Epic 2 stories and coverage are now reviewed, so that instruction authorises continuation to Story 3.1 in the approved sequence. Epic 2 planning is complete; Epic 3 story review begins. No later story, implementation, live use or final workflow validation is assumed.

## Epic 3: Practise recall with Flashcards and complete the key-free study journey

A student recalls before revealing an accepted card answer, inspects answer-side original sources, navigates/resumes at the correct front/back state and restarts the same set. The complete labelled saved Summary/Quiz/Flashcards/source/Home/New session demo is verified under this epic without keys or paid AI accounts; real PDF processing/AI generation remains Epic 4.

**Primary FRs:** FR-3, FR-7, FR-30, FR-31, FR-32, FR-33, FR-42.

**Story progress:** All three Epic 3 stories are approved below. The coverage review at this epic’s end records its seven primary FRs, full saved-demo acceptance plan and retained live boundary. Camilla approved 3.3 and instructed the next story, authorising Epic 4 story planning after that review. This is planning completion, not a verified/delivered demo or live readiness. Selected UX/PRD/source rules, personal final-PDF prerequisite and optional Docker alongside native startup remain binding.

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

**Planning approval:** Camilla approved Story 3.1 on 1 December 2026 and instructed continuation to the next story. The six acceptance criteria and scope are retained unchanged. This is planning approval, not final demo-PDF selection, card production, implementation or test evidence.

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

**Planning approval:** Camilla approved Story 3.2 on 1 December 2026 and instructed the next story. The seven criteria and proposed scope are retained unchanged, including front/back/source-close versus function-return semantics and preserved Quiz progress. No final demo PDF/assets, implementation or app tests are approved/produced by this planning decision.

### Story 3.3: Run the complete key-free study demo from README with verified evidence

As a student or examiner,
I want documented local startup and a verified saved Summary/Quiz/Flashcards/source journey in both study languages and Summary levels,
So that I can demonstrate the complete learning flow without private AI credentials, paid AI access or confusion between saved playback and live PDF/AI processing.

**Acceptance Criteria:**

**Given** the approved saved-content implementations from Epics 1–2 and Stories 3.1–3.2,
**When** the demo owner assembles the final saved-demo catalogue,
**Then** it contains exactly one final shareable PDF personally selected/explicitly approved by Camilla before Story 1.2 implementation, its permitted original-page snapshot, four reviewed Summary variants (nb|en × brief|detailed), two reviewed Quiz sets (nb|en) and two reviewed Flashcards sets (nb|en),
**And** the catalogue identifies the exact approved versions/associations and permitted local/demo/repository/packaging/evidence uses; no prototype, random file, private T1–T3 material or synthetic fixture is silently promoted into final demo assets,
**And** startup fixes one document/language/Summary level per session, every function selects only matching assets and Quiz/cards remain independent of Summary detail,
**And** the same canonical contracts, whole-shape-before-source validation and original-source rules apply on native and optional-Docker paths, with no saved-data trust bypass,
**And** missing permissions, absent final PDF or missing/invalid variants block readiness for the affected required scope; story approval itself selects no document or clears that prerequisite.

**Given** a clean checkout and the documented prerequisites,
**When** an examiner follows README's native macOS/Windows instructions or the optional Docker instructions,
**Then** the documented build/start/local URL/stop flow opens the same English UI and clearly labelled saved-content demo without an AI key, paid AI account, provider/token/budget call, cost file or live-cost mount, even when a host dummy key exists,
**And** normal native startup works without Docker, while the optional image/service uses the same versioned code/contracts/approved assets and the existing non-root/loopback/safe-context/ephemeral-state rules,
**And** README explains how to choose the predefined PDF/language/detail, load Summary, request Quiz/cards, inspect sources, resume/restart and end the session in concise student/examiner-facing language,
**And** own PDFs/fresh generation are explained as requiring separately configured live operation; no mode selector/key form, silently enabled live call, wrong variant or fallback success is added,
**And** first setup may download public dependencies/base images; the documented package does not assume ignored dist files exist in the clone or promise internet-free first installation,
**And** the actual tested OS/runtime/browser and Docker host/CPU/image combinations are recorded without using container success as evidence of native Windows support or claiming unsupported combinations.

**Given** each fixed language/detail choice and valid accepted assets,
**When** the combined saved journey is exercised,
**Then** integration coverage includes all four choice combinations and both Summary → Quiz → Flashcards and Summary → Flashcards → Quiz orders, with fresh sessions for changed choices,
**And** Summary uses its chosen level and original sources; Quiz requires explicit request/selection/Confirm, locks answers, explains wrong answers with sources and reports actual results/review/same-set restart,
**And** Flashcards show front before recall/reveal, sources only on the back, actual current/total counts and same-set restart; source-close preserves a revealed back while function return keeps position and shows front,
**And** all function switches and Home Continue preserve accepted content and their defined draft/locked/review/card state without generation/source-content fetching, while pending valid function results do not force navigation,
**And** Cancel New session preserves the entire session; confirmation synchronously clears it and returns ordinary empty Home without another upload being required, with fresh document/settings/acknowledgement for a later start,
**And** full native/Docker entry-path evidence records which combinations actually ran; incomplete or blocked required checks are reported rather than implied to pass.

**Given** the combined app and clearly labelled owned failure/boundary fixtures,
**When** integration checks exercise failure, concurrency and safety boundaries across functions,
**Then** malformed structures reject as whole replies, any invalid Summary source withholds the whole candidate, any invalid card/Quiz reference removes its whole item from an otherwise valid structure, nonempty subsets show actual counts/notices and zero-usable sets fail without empty practice/scoring,
**And** manual Try again preserves valid Summary/Quiz/card progress and is the only way to repeat an appropriate failed request; there is no automatic repair/refill, navigation-triggered generation, wrong-language/level substitution or synthetic success,
**And** current session/function/attempt/set/round checks reject duplicate/stale/cross-session callbacks; heartbeat/quiet reading/wake/expiry/reload/stop/restart obey the existing lease/cleanup/no-recovery rules,
**And** confirmed ending during a pending saved load cannot revive old content, accepted practice remains intact on unrelated failures, and original files/shared approved assets remain unchanged,
**And** hostile literal text, filenames and excerpts cannot execute markup/scripts, fetch remote content or change rules/settings/actions; ordinary app/SDK/error logs, browser artifacts and package contexts/images expose no credentials, private study material or cost sidecars,
**And** network/adapter evidence distinguishes permitted local app/control traffic from absent external provider/model/token/billing traffic; no real PDF parser, runtime extraction or paid generation is invoked to pass the saved demo.

**Given** the exact final saved assets/artifact and the existing per-story review evidence,
**When** source-quality, accessibility and actual-use acceptance is consolidated,
**Then** existing Summary/card/Quiz reviews are checked against the delivered versions, and changed/failed cases are corrected and retested with affected source/contract/behaviour checks rather than replacing human review with successful rendering,
**And** Summary factual claims/coverage use the frozen original-PDF readable-text protocol; card/Quiz answer correctness, reference support and same-item joint thresholds remain at least 9/10 or all for smaller sets, every displayed source location verifies and known defects do not pass merely because a numeric threshold is met,
**And** separate original passages/combined support and evidence-based omissions are reviewed without deriving expected coverage solely from extracted snapshots, dropping missing expected points, claiming whole-PDF coverage or treating location matching as factual verification,
**And** real device/zoom/long text/full keyboard/screen-reader checks cover the integrated journey, original-language source reading, contained/restored dialog focus, 3px focus, 44×44px targets, 4.5:1 normal-text and 3:1 large-text/control/focus contrast, 320px reflow and the selected ≤540px alignment/reduced-motion rules,
**And** an actual permitted observed UJ-1 walkthrough records how a student uses the implemented flow, source-checking difficulties and corrections; synthetic automation/prototype acceptance is not described as observed usability or full accessibility evidence,
**And** observed-use material/screenshots/notes have permission, owner/access/review-deletion conditions and remain outside ordinary logs; saved playback alone is not evidence of live-model quality, preparation-time savings, mastery or learning gains.

**Given** completed or explicitly blocked acceptance work,
**When** the demo owner prepares the examiner handoff,
**Then** README and one traceable acceptance record link exact asset/code/schema/configuration revisions, native/Docker instructions, executed cases, original-source/content reviews, observed-use/accessibility findings, defects/fixes/retests and remaining blocked items,
**And** the evidence maps full saved-demo FR-42 and cross-function FR-3 plus the inherited learning/source/session requirements to the implemented flows, separating planning status from executed automated/manual/observed evidence,
**And** private files/credentials/working copies remain excluded before packaging/context transfer; only Camilla-approved permitted final assets are handed off, with no remote build/image publication or public launch implied,
**And** all required in-scope defects/check gaps are resolved or honestly blocked before claiming the complete key-free demo ready; unavailable platform/manual-observation evidence is not converted into a pass,
**And** the handoff explicitly states that real upload/extraction/model/provider/context/cost/process/platform verification and the full live T1–T3 evaluation matrix remain Epic 4, requiring the relevant separate material/live-use authorisation before calls,
**And** setup/test/reflection evidence and stack/delivery rationale remain consistent with the original assignment/rubric/deadline once verified; no deadline, support guarantee, model adoption or overall v1 completion is invented by the saved-demo handoff.

**Traceability:** Completes the integrated saved-demo scope of FR-42 and full saved-flow cross-function FR-3, consolidating FR-4–FR-15 (excluding retired IDs), FR-17–FR-19, FR-21, FR-24–FR-37 and applicable fixed-session information/acknowledgement under FR-44–FR-46 without claiming actual upload/live-transfer verification. Saved omissions/status follow the current text-scope policy rather than obsolete prototype error classifications; actual FR-1/FR-2/FR-38–FR-41/FR-43/FR-45/FR-46 runtime PDF/live obligations remain Epic 4. Applies NFR-1–NFR-5; AR-1–AR-4, AR-7, AR-13–AR-14, AR-19–AR-21, AR-24–AR-28, AR-31 in the delivered saved scope; SR-1–SR-4; EV-3–EV-4, EV-6–EV-9; UX-DR1–UX-DR14 and UX-DR16–UX-DR25 for the integrated existing saved surfaces. UX-DR15 and real-PDF/live proofs remain Epic 4. Original SM-6 time/usefulness protocol and full live evaluation are not passed by prewritten playback.

**Scope and sequencing:** Depends only on approved 1.6/2.3/3.2 and their earlier prerequisites. Assemble/version the complete approved asset catalogue, extend existing packaging inclusion and README as needed for all three functions, reuse per-story validators/checks/evidence and add missing integration/observed-use handoff proof. This is the examiner's complete saved-demo capability, not a new QA framework, UX redesign, extra infrastructure or backend/provider product. Changes/rechecks target newly integrated or failed/affected behaviour. All saved flows run independently of future Epic 4. Native startup remains usable without Docker. Camilla's personal final-PDF selection/approval before 1.2 implementation remains binding; no fixture or story approval fulfils it.

**Planning approval:** Camilla approved Story 3.3 on 1 December 2026 and instructed the next story. Its six acceptance criteria and scope remain unchanged. This approves the saved-demo acceptance plan, not a selected final PDF, executed observed use, tests, delivered assets or implemented app.

### Epic 3 planning review and authorised continuation

**Three approved stories:** 3.1 reviewed bilingual saved cards and strict source/structure acceptance; 3.2 recall/reveal/source/navigation/resumption/end/restart with preserved Quiz state; 3.3 complete saved-demo catalogue/README/native-optional-Docker/journey/quality/accessibility/observed-use/handoff acceptance. Approved criteria counts are 6/7/6 and prerequisites point only to earlier approved work.

| Primary requirement | Approved stories providing its Epic 3 scope |
| --- | --- |
| FR-3 — Preserve content/progress across functions | 3.2, 3.3; preserve Quiz drafts/locks/results and card position with specified reveal rules |
| FR-7 — Recall before revealing | 3.1, 3.2; one front/back card, newly displayed front |
| FR-30 — Source-grounded quality before count | 3.1, 3.2; normally ten, smaller valid set with notice |
| FR-31 — Actual count/navigation/resume at front | 3.2; source-close and function-return have distinct reveal semantics |
| FR-32 — Sources only on answer side | 3.1, 3.2; source-close keeps the revealed answer |
| FR-33 — Restart the same cards | 3.2; no generation/new PDF session and no mastery/history features |
| FR-42 — Complete labelled key-free saved demo | 3.3 integrates 1.2/2.1/3.1 assets and the full approved flows; 1.6/3.3 retain native plus optional Docker delivery |

**Cross-cutting review:** NFR-1–NFR-5, canonical candidate/accepted schemas, source-eligible original excerpts, whole-shape-before-item-source checks, actual counts, active session/attempt/round guards and credential/log/cleanup boundaries are carried into cards and the combined saved demo. UX-DR9 and the complete saved UJ-1/UX-DR25 are assigned alongside inherited selected layout/components/focus/accessibility. The final four Summary + two Quiz + two card variants use the same permissions/source/quality rubric. Both practice orders, original-language source inspection, 9/10/all-smaller-set and same-item joint rules, actual observed use and honest platform/acceptance reporting are included in the approved plan, not claimed executed.

**Retained boundary:** Camilla must still personally select/approve the final demo PDF before 1.2 implementation. Synthetic/prototype/private T1–T3 material is not a selected final asset. Native startup remains available without Docker. Full saved playback is independent of actual upload/extraction/provider calls; it proves no live model quality, hard child-RSS limit, preparation-time savings or actual platform/cleanup evidence by itself. Epic 4 must cover its nine primary FRs plus every applicable adopted architecture/evaluation obligation before final v1 acceptance.

**Continuation authority:** Camilla approved 3.3 and instructed “Fortsett til neste.” After all three Epic 3 stories and this coverage review, that instruction authorises the next story, 4.1, in the approved sequence. Epics 1–3 now have complete story-planning coverage; the nine remaining primary FRs and live-specific technical/evidence work are still to be decomposed. No implementation, installation, build, content transfer, paid call or final validation is implied.

## Epic 4: Create reliable study material from an own PDF within verified limits

A student can use a permitted own PDF through the same fixed-language/detail temporary learning/source/session flow, with bounded cancellable preparation, reliable retained-text/source acceptance, explicit one-request generation, verified provider/context/cost gates and the unchanged full evaluation rubric. Default key-free saved playback remains independent. Story planning grants no processing/transfer/spending authority.

**Primary FRs:** FR-1, FR-2, FR-38, FR-39, FR-40, FR-41, FR-43, FR-45, FR-46.

**Story progress:** All ten Epic 4 stories are approved below. Its planning review and the complete requirement-to-story mapping follow the final story. This completes story decomposition; Camilla subsequently selected C to enter Step 4 final validation. Camilla must approve test API calls/costs before testing and select/approve the final demo PDF before 1.2 implementation. No story approval grants either authority or proves implementation/evaluation/platform readiness. Native startup, optional Docker, approved UX/PRD/source quality and unchanged numeric limits remain binding.

### Story 4.1: Extract PDF text in a supervised, bounded and cancellable child process

As a student,
I want local PDF extraction to run in a registered isolated process that can be stopped and cleaned up,
So that a damaged, slow or oversized document cannot block session controls, retain abandoned copies or trigger an AI call.

**Acceptance Criteria:**

**Given** the existing single-process session/control service, an app-owned local PDF copy with permitted test use and a current registered preparation attempt,
**When** the bootstrap/backend owners prepare the extraction service contracts and dependencies,
**Then** compatible runtime/parser/monitoring pins are verified before consumers and pure versioned request/result/error/physical-page-map IPC schemas define required types, fields, lengths and units without importing services/bootstrap/secrets,
**And** pypdf plain remains the provisional candidate from the architecture; old probe versions are evidence rather than application pins, with no OCR, repair, automatic parser/layout switching, blending or silent alternative library adoption,
**And** the service requires an app-owned copy, verifies its complete size against the inclusive 10 MiB bound, and rejects unsupported/protected/password-required/damaged/fatal-decode input using safe typed failures without password entry/unlocking or partial acceptance,
**And** the original device file is never modified, client-controlled filenames/paths cannot become worker commands/ownership, and no private file, final demo PDF or external material-use permission is selected by implementing this contract,
**And** the internal harness can register the required workspace/preparation attempt through the same authority, with fixed settings and app-owned input identity, without depending on a future HTTP uploader or exposing new student actions,
**And** the worker is testable directly through this internal service/harness without a future browser operation or model integration.

**Given** an admitted current extraction attempt,
**When** the supervisor starts parsing,
**Then** exactly one fresh Python child is launched asynchronously with a fixed application interpreter/worker and app-owned arguments, without shell, pickle/shared session state, process pool, extra API owner or external queue,
**And** the child can import only extraction/pure IPC code and receives no credentials, provider adapter, app/session/cost state or URL-fetch/model tools,
**And** an explicit minimal child environment/import configuration prevents parent provider keys/settings from being inherited; the child does not import application assembly or credential-loading configuration,
**And** the attempt uses the one shared upload/PDF-or-generation admission slot and the existing maximum two reserved/active/awaiting-cleanup workspaces, rejecting busy/full without eviction or hidden queue; reservations persist until owned resources are actually released,
**And** supervisor/caller handoff retains one owned admission reservation rather than acquiring a second slot or releasing the caller’s reservation while a child/copy is still alive,
**And** heartbeat, invalidation/ending and cleanup remain responsive outside the heavy slot and long-held session locks; the existing API owner remains authoritative,
**And** the effective chosen event-loop/subprocess setup is verified on macOS/Windows, following the architecture's Windows single-process/Proactor/no-autoreload baseline rather than substituting thread parsing or assuming Unix process/signal semantics.

**Given** the child extracts a document within its bounds,
**When** it returns data to the supervisor,
**Then** only a complete data-only UTF-8 JSON result with a validated 1-based physical-page map is accepted internally, preserving every physical slot including empty/textless pages and enforcing the inclusive 50-page limit without first-pages truncation,
**And** all original text, including whitespace and content a later policy may exclude, is capped at 1,000,000 Unicode code points; this is distinct from the later 100,000-code-point retained generation scope,
**And** received result bytes are capped at 2 MiB before full buffering/decoding, independently of StreamReader.limit; partial/malformed/failed/oversized/incomplete maps and unexpected schema versions are discarded rather than clipped or repaired,
**And** stdout is only the bounded private IPC channel, never general app logging; diagnostic drains have independent bounds and do not retain raw stderr/PDF/source content or expose parser payloads as UI errors,
**And** parent/task-held raw/data copies and pipe buffers have explicit ownership/release paths; a clean child exit alone does not prove a valid map, usable text or safe cleanup.

**Given** an actively supervised registered child,
**When** time or memory limits are checked,
**Then** one total 30-second child deadline covers launch through complete bounded result receipt, including transfer, and progress never resets it; the future upload admission/body clock is a separate 30 seconds and generation retains its separate 120-second bound,
**And** live RSS is sampled for that child's identity every 250 ms and the attempt stops at observed 256 MiB; this is a soft watchdog that can overshoot, not a hard memory ceiling,
**And** unreadable monitoring of a still-running child fails/stops the attempt rather than silently disabling protection, with child-exit/identity races handled,
**And** monitoring tooling is verified/pinned before use; peak ru_maxrss, address-space RLIMIT_AS and container/VM limits do not substitute for live child RSS or prove native parity,
**And** each byte/page/text/IPC/time/RSS bound applies independently without source cutting, automatic budget/limit increase or hidden retry, and unrelated accepted session content is preserved on failure.

**Given** timeout/RSS/IPC/parser failure, confirmed ending, expiry, explicit cancellation or parent loss,
**When** the extraction attempt is invalidated/stopped,
**Then** the failed/superseded preparation attempt is invalidated before output acceptance; confirmed ending/expiry also invalidates its workspace, while other valid accepted state remains intact,
**And** the child is terminated, waited for within the existing five-second release target, asynchronously reaped, and all pipes/handles/raw/task-held copies are released before capacity is freed,
**And** POSIX terminate-to-kill escalation and Windows TerminateProcess semantics are handled under the chosen pins, without assuming Windows terminate/kill provide two different graceful/forceful stages,
**And** cleanup does not depend on killed-child finally blocks; owned tests verify parent-loss detection, bounded child lifetime and startup leftover cleanup rather than assuming parent death stops the child,
**And** only app-owned resources are deleted; original device files, approved shared demo assets and any project cost directory/sidecars remain unchanged,
**And** existing immediate New session invalidation and 30-second sweep/five-second release/31-minute orphan deletion contract while the service operates include these real parser/raw/task copies, with actual deadline/crash scheduling evidence required before acceptance.

**Given** an internally valid extraction result or a delayed/duplicate/wrong-session output,
**When** the current supervisor/service considers the result,
**Then** it accepts internal original-page data only for the registered current session/attempt and discards stale/ended/expired/cross-session output without restoring a workspace or forcing navigation,
**And** parsed text remains untrusted source data, never an app instruction, executable UI, setting change or authority to fetch URLs/call models,
**And** neither child completion nor an internal valid page map marks SourceReady or starts Summary/AI generation; later retained-text/source-scope validation and complete child/raw cleanup must precede that startup continuation,
**And** empty page text does not prove a blank page/scan, parser diagnostics/plain-layout differences do not by themselves establish unusable retained text, and this mechanical extraction story promises no universal semantic omission/table/graphic detector,
**And** the future upload/one-Generate-Summary integration consumes this existing service without adding student steps; the current saved demo remains provider-free and does not silently invoke the new parser because a key or document happens to exist.

**Given** owned positive/negative fixtures and separately permitted local representative PDFs where applicable,
**When** native supervised-extraction tests and the relevant optional-container checks run,
**Then** evidence covers input/page/original-text/IPC boundaries, malformed/partial/oversized output, protected/damaged/fatal inputs, empty physical slots, hanging/noisy/crashing children, timeout/RSS/monitoring failure, duplicate/stale attempts and responsive control access,
**And** cancellation/ending/expiry/forced stop/parent loss prove child termination/reaping, copy/scratch cleanup and capacity held until actual release, including one failing session alongside another valid one,
**And** macOS and Windows evidence verifies actual chosen loop/process/pipe/filesystem/RSS behaviour independently; relevant container non-root/signal/ephemeral-scratch behaviour is checked without claiming container memory limits prove a hard child cap or native compatibility,
**And** unavailable platform/parent-loss/cleanup evidence is recorded as blocked/unverified instead of accepting implementation on unsupported assumptions, and permitted fixture/evidence ownership/access/review-deletion conditions are recorded separately from ordinary logs,
**And** no raw source content, credentials or private paths leak in logs/exposed failures, no extraction result is misrepresented as source-quality/model evidence, and no provider/model/token/billing request or paid account is used to pass these local mechanical checks.

**Traceability:** Establishes the supervised local extraction foundation for FR-1/FR-43 and source/page/working-copy boundaries relevant to FR-2/FR-38–FR-41; user-facing upload/status, retained-text policy and valid source publication remain subsequent Epic 4 work. Preserves FR-17/FR-18 session cleanup/relevance and NFR-1/NFR-3–NFR-5, with untrusted-data boundaries retained for later NFR-2 rendering. Applies AR-1–AR-6, AR-11, AR-13–AR-18, AR-24–AR-26, AR-28–AR-31 within this mechanical service/contract scope; SR-1–SR-4; EV-4, EV-6–EV-7 and technical preparation for UX-DR14–UX-DR16. AR-29–AR-30 upload/SourceReady/browser continuation, actual text-eligibility/notice policy, 100,000 retained generation-text gate and real provider/acknowledgement/context/cost/quality evaluation are retained later obligations, not completed here.

**Scope and sequencing:** First story of the approved own-PDF/live epic, depending only on approved 1.1/1.3/1.6 and their earlier prerequisites. Implement one independently verifiable supervisor/worker/IPC/cleanup foundation before the HTTP uploader can launch it immediately as AD-17 requires; no future uploader, source-policy UI or live adapter is needed to run it. Exact compatible application pins/contracts remain implementation-owner work before consumers. The service's raw original-page result is internal and not accepted study material. No extra student action, app mode selector, provider credentials/accounts/calls or hidden saved fallback is introduced. Material permissions remain use-specific; Camilla's personal final-demo-PDF prerequisite is unchanged and synthetic local fixtures remain tests only. Planning this story performs no real PDF processing, installations, subprocess launch, source reading, builds or network calls.

**Planning approval:** Camilla approved Story 4.1 on 1 December 2026 and instructed the next story. The seven acceptance criteria/scope remain unchanged. This approves planning only, not actual PDF processing, worker implementation, runtime pins, process/platform tests or live-use authority.

### Story 4.2: Register and receive a bounded PDF upload with cancellable preparation

As a student,
I want my PDF preparation to have a registered identity before upload and remain cancellable while the app checks and extracts it,
So that interrupted, slow or oversized uploads cannot leave uncontrolled copies or silently start paid generation.

**Acceptance Criteria:**

**Given** the existing session authority, fixed language/detail/current-document acknowledgement and the Story 4.1 supervisor,
**When** the internal client/harness registers one explicit own-PDF preparation intent before sending document bytes,
**Then** pure backend-owned API/control/phase/error contracts and derived frontend types define the registration, body ownership and read-only status outcomes before consumers, using canonical app-owned opaque session/attempt identifiers and documented clock/byte units,
**And** admission atomically reserves an existing-valid/new permitted workspace and the one shared heavy slot before unbounded body spooling, respecting the two-total reserved/active/awaiting-cleanup workspace cap without eviction or hidden queue,
**And** the registered source identity, fixed choices and acknowledgement belong to this document instance; client filenames/IDs or another session cannot supply ownership or change active settings,
**And** an existing workspace can be reused only for its registered preparation/manual retry with the same fixed source/choices; an accepted document snapshot cannot receive a replacement body, and another PDF or choices requires confirmed New session,
**And** the total 30-second upload clock starts at admission, including the pre-body gap; abandoned registrations expire/release within that bound rather than occupying capacity until the 30-minute session lease,
**And** duplicate/superseded/unknown/expired registrations or full capacity fail safely without accepting another untracked body, replacing an active PDF in place or mutating unrelated accepted work.

**Given** a valid current registration and its running upload deadline,
**When** the upload body arrives through the local API,
**Then** actual PDF bytes are bounded server-side to the inclusive 10 MiB limit throughout receipt, including missing/false Content-Length or streamed/chunked requests, without trusting extension/MIME/filename or a frontend check as proof,
**And** input is bounded before framework multipart/body spooling; checking size only after a framework has already materialised an unbounded UploadFile is insufficient, and any chosen request metadata/envelope/part lengths are explicitly bounded while preserving the 10 MiB file allowance,
**And** only the registered single PDF is accepted, with safe handling of incomplete/extra input, unsupported data, size excess, timeout or disconnect and no first-bytes/partial acceptance,
**And** app-owned raw/scratch copies use controlled paths/handles rather than client-supplied filesystem destinations, with no body/PDF text/credentials/private paths written to ordinary app/SDK/error logs,
**And** the original device file is unaffected, and confirmed replacement or changed choices still uses New session rather than overwriting the existing accepted document.

**Given** the complete current size-checked upload,
**When** the request hands the document to preparation,
**Then** one tracked parent-owned preparation task takes ownership of the app raw copy before request/file/UploadFile handles are torn down and immediately launches the existing supervised child rather than waiting for another student action, a separate extraction command or an external queue,
**And** the same owned reservation passes from upload to supervisor without a client gap, second heavy-slot acquisition, premature release or two simultaneous heavy jobs,
**And** the child has its own total 30-second clock from its start attempt through complete result receipt; upload and child clocks are distinct and neither is reset by progress, polling or network reads,
**And** current session/attempt is checked before task registration/result handoff, and all raw/IPC/text/RSS/page bounds, restricted child environment and stop/reap/cleanup rules from 4.1 remain mandatory,
**And** local heartbeat/status/invalidation/ending/cleanup remain responsive outside the heavy slot and long-held session locks, without an additional API/session-state owner.

**Given** registered preparation and read-only local status requests,
**When** a caller polls or inspects upload/extraction progress,
**Then** status describes the actual checking/extracting operation or its truthful terminal failure/completion metadata, without invented percentages, indefinite fake processing or raw document/parser payloads,
**And** status polling never starts/repeats extraction, changes fixed choices, consumes a generation continuation or makes provider/model/token/billing/budget requests; access/renewal first checks server-owned expiry under the existing contact rules,
**And** raw extraction outcome is private internal data, not a browser source-content endpoint, accepted study material or SourceReady permission; no original full-page content is exposed through status,
**And** this story's extraction-only path can finish independently for the internal harness without a future source-policy component; transient worker/raw/request copies are released before capacity is freed, and any bounded candidate map retained by the current workspace remains under its existing temporary lifecycle,
**And** only later complete retained-text/source/resource acceptance plus child/raw cleanup may establish SourceReady; neither worker completion nor polling launches Summary/AI, and no continuation is granted by raw text alone.

**Given** body receipt, an active child, a completed internal candidate or a missing/failed attempt,
**When** cancellation, confirmed New session, expiry, disconnect, timeout, malformed input, stale results or backend restart occurs,
**Then** failed/superseded attempts are invalidated before further data acceptance, with confirmed ending/expiry invalidating the workspace as already specified; other accepted Summary/Quiz/card state is preserved unless that session is explicitly ended,
**And** incomplete uploads/request copies, parent-held raw files, running children/tasks, pipes and temporary candidates follow their owned release/cancellation paths, with the 4.1 stop/reap and existing five-second release/31-minute orphan cleanup contract enforced for the applicable resources,
**And** normal completion/teardown of a fully accepted upload request does not itself cancel the registered parent task: incomplete/disconnected bodies fail their upload, while current session/attempt invalidation and deadlines govern an already-owned child result,
**And** reservations/workspace cleanup capacity remain held until resources are actually released; a disconnected body or abandoned pre-body registration cannot create a hidden queue, orphaned child or untracked spool,
**And** unknown/ended/expired identities and late callbacks cannot reconstruct working state or re-admit an old body; restart restores no ordinary PDF/text/practice history,
**And** only app-owned copies are removed, preserving original device files, approved shared demo assets and existing project cost state; another attempt requires explicit manual recovery rather than an automatic replay of upload/extraction.

**Given** owned transport/worker fixtures and permitted local test material,
**When** integration tests exercise registration → streamed upload → immediate child handoff → read-only status/cancellation,
**Then** coverage includes exact/over-limit and missing/misreported/chunked sizes, incomplete/slow bodies, the pre-body admission timeout, duplicate/stale/unknown IDs, fixed-choice/acknowledgement mismatches and two-workspace/shared-slot contention,
**And** request-handle teardown before/during handoff cannot close/delete the parent's active input or retain an untracked duplicate; tests verify one child/task/reservation, distinct upload/child deadlines and responsive control calls during receipt/parsing,
**And** cancellation/ending/expiry/disconnect/child failure/parent loss/restart prove raw/scratch/task/IPC cleanup and no early reservation release, cross-session mutation or old-result revival,
**And** native macOS/Windows file/process/handle behaviour and relevant optional-container ephemeral-scratch behaviour are measured with actual chosen pins; unverified platform/deadline evidence is recorded rather than treated as passing,
**And** fixtures remain labelled tests, allowed local uses/evidence owners/access/deletion conditions are recorded, and the personal final-demo-PDF prerequisite is neither satisfied nor overridden by these own-PDF transport checks.

**Given** the current default saved demo and this internal own-PDF protocol,
**When** its scope and evidence are reviewed,
**Then** the API/harness can exercise registration/upload/extraction/status/end without a future browser or source-policy/live service, while the default saved demo stays unchanged and key-free,
**And** the protocol exposes no extra student steps: later integration remains behind one Generate Summary action and the existing cancellation/New session flow, not a product mode selector, separate extraction button or credential form,
**And** safe phase/errors are designed for the existing Checking PDF/Extracting text/status/recovery surfaces and future manual retry; no new technical workflow or parser diagnostics are shown to students,
**And** usable-text insufficiency/unreliability/omission decisions, retained-source eligibility/100,000-code-point scope, SourceReady/browser one-shot continuation and actual provider/acknowledgement/context/cost/evaluation gates remain explicit later requirements,
**And** no raw candidate can be silently substituted with demo content, treated as validated learning output or sent externally, and a host key cannot enable a paid path; this story creates no cost file, account, live API call or transfer permission.

**Traceability:** Establishes the registration/upload/transport portions of FR-1, FR-2 and FR-39, with control/relevance/temporary-copy boundaries under FR-14/FR-15/FR-17/FR-18 and fixed choices/acknowledgement under FR-4/FR-5/FR-21/FR-44/FR-45. Password/invalid-file mechanics reuse 4.1 under FR-43; semantic retained-text/omission and actual external transfer/provider claims (FR-38–FR-41/FR-45/FR-46) remain subsequent work. Applies NFR-1/NFR-3–NFR-5 and inherited inert-data NFR-2 boundaries; AR-1–AR-4, AR-11, AR-13–AR-18, AR-24–AR-26, AR-28–AR-31 within this protocol/ownership scope; SR-1–SR-4; EV-4, EV-6–EV-7 and preparation/status foundations of UX-DR6/UX-DR13–UX-DR16/UX-DR19. AR-29–AR-30 complete SourceReady and browser generation continuation remain later; no live-source/quality/context/cost gate is claimed completed here.

**Scope and sequencing:** Depends only on approved 1.3/1.4/4.1 and earlier prerequisites. Add bounded local registration/upload/status endpoints and parent task/copy ownership over the already-verifiable extraction service. It is independently testable using owned API/harness inputs and produces only a bounded private extraction-stage outcome. No future source policy, model adapter or browser operation is required for these transport mechanics to work, and no unbounded waiting state is introduced for unimplemented stages. The adopted one-intent startup, exact file/page/text/time/resource limits and selected UI remain binding; user-facing full own-PDF start/SourceReady/generation follows after its remaining gates are implemented. Native startup remains supported with Docker optional; Camilla's final demo-PDF choice and use-specific material permissions remain unchanged.

**Planning approval:** Camilla approved Story 4.2 on 1 December 2026 and instructed continuation. Its seven criteria/scope remain unchanged. This is planning approval only, not an implemented uploader/status protocol, actual PDF processing/test evidence or permission to transfer content or spend on AI.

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

**Planning approval:** Camilla approved Story 4.3 on 1 December 2026 and instructed the next story. Its seven criteria/scope remain unchanged. This approves the retained-text/source-policy plan only, not a processed PDF, implemented policy, runtime SourceReady, final material or permission for transfer/spending.

### Story 4.4: Preserve project spending and pending reservations across restarts

As the project owner,
I want known AI charges and conservative pending reservations to survive session changes and backend restarts without retaining study content,
So that later authorised calls can use the existing project budget without silently forgetting spending or treating unknown charges as free.

**Acceptance Criteria:**

**Given** the adopted architecture and a local accounting module being implemented/tested,
**When** the owner defines the canonical ledger and numeric service contract,
**Then** the parent alone owns `.local/ai-study-buddy-costs/budget.json`, containing only known project cost amounts and pending reservation amounts plus necessary schema/version metadata,
**And** amounts use documented exact units/precision or conservative upward rounding, with strict schema/version/finite-value validation before a caller depends on them,
**And** no PDF/text/excerpts/prompts/generated content/progress, filenames, study/session/user/provider identifiers, IP/timestamps, key fingerprints or credentials enter the file, numeric module inputs or persisted sidecars,
**And** the contract accepts numeric accounting data only from the owning backend operation, never authority supplied by PDF/model text, a browser or worker; it imports no session/content/provider service to derive amounts,
**And** explicit setup accepts only verified initial monetary state outside learning UI; missing expected state is not evidence of zero previous spend, and this story neither verifies real account balances nor creates a live ledger/key/account.

**Given** verified existing ledger state and one live API owner,
**When** a reservation, settlement or permitted reconciliation update is committed,
**Then** the parent serialises admission/update operations and uses tested atomic write/replace/flush/error handling so interruption leaves either the previous valid state or the complete next valid state, never a partly written accepted ledger,
**And** concurrent arrivals cannot both spend the same remaining allowance; only one live API instance may own the project, native or container, with conflicts/lost ownership blocked rather than silently merged,
**And** the whole ledger directory, including locks/temp/atomic sidecars, remains Git-ignored and excluded from Docker context/cache/image inputs before transfer; numeric updates introduce no content-bearing temporary/log files,
**And** missing/corrupt/unreadable/unknown-version/unwritable state or failed durable reservation prevents a live transfer instead of reinitialising zero, resetting a limit or proceeding with only an in-memory counter,
**And** native macOS/Windows filesystem/lock/replace/restart behaviour is verified under chosen pins; atomicity on one platform/container is not assumed to prove another.

**Given** a future authorised backend attempt has a separately verified conservative full monetary upper bound,
**When** it requests budget admission before any model-content transfer,
**Then** known charges plus every held pending reservation plus the new reservation must fit the adopted US$5 project-wide model/API usage total, across all functions, sessions, retries and native/container runs,
**And** the reservation is durably recorded before transfer is permitted; no session/reload/restart/schedule, key replacement, new file or failed answer can automatically reset or enlarge that allowance,
**And** the caller's adopted output ceiling remains max_tokens=8192 per attempt with reasoning/visible-output billing semantics verified later; the local ledger does not itself establish prompt/schema/page-marker/output context fit or exact token counts,
**And** the adopted maximum rate bounds (US$0.30 input/US$2.50 output per million tokens) and every other billed dimension must be independently verified before future live admission; they are not claims of current endpoint availability/pricing made by this local story,
**And** US$0.35 is only the conditional reservation seed if the verified complete conservative upper bound fits within it; unsupported or higher bounds stop for review rather than silently increasing the seed/budget, omitting billed dimensions or adding external checks,
**And** local reservation capacity does not replace the separately required provider-side US$5 lifetime/no-reset usage limit or explicit spending/material authority, and does not promise an all-in cap on purchase fees/taxes.

**Given** a durably reserved authorised attempt and a trustworthy report of actual account charge,
**When** its owning backend operation settles numeric accounting,
**Then** actual account charges are recorded even when generation fails/times out, output structure/sources are invalid, the study response is stale or the session has ended; study relevance cannot discard incurred costs,
**And** documented account charge metadata such as usage.cost must be verified by the later integration owner and distinguished from model text/upstream estimates; this numeric module makes no account/provider request to obtain it,
**And** only reconciled unused reservation amounts are released, with exact/conservative arithmetic and parent-owned ordering/idempotence preventing duplicated charges, mismatched releases or old callbacks settling a newer reservation,
**And** the ledger remains amounts-only: any transient delivery/ordering mechanism cannot persist study/provider identities or keep study tasks/objects/content alive for later settlement; loss of correlation after restart leaves the relevant amounts held,
**And** actual charge above its reserve or the adopted allowance is recorded truthfully and blocks further live admission for reconciliation rather than clipping the charge, inventing credit or silently raising the budget.

**Given** unknown/delayed/missing usage, an interrupted call, stale settlement, process crash or unreadable ledger,
**When** further live use or recovery is considered,
**Then** unresolved reservations survive as held amounts and new calls require conservative remaining capacity or remain paused; no missing response, cancellation or lost process proves the attempt was free,
**And** crash before/after reservation or settlement cannot silently erase known charges/held amounts, and confirmed New session/lease cleanup/reload/backend restart never deletes or resets monetary state,
**And** reconciliation outside learning UI accepts only verified numeric evidence of actual project charges/unused holds, without reducing known spending or releasing uncertain amounts on an unsupported assumption, equal-amount guess or reset account counter,
**And** absent/corrupt/unknown-version state produces safe setup/reconciliation outcomes without exposing raw files/private paths/keys or creating a blank replacement automatically,
**And** existing accepted study material and the key-free demo remain usable through their normal lifecycle even while live accounting is unavailable; a budget/setup problem cannot trigger demo substitution for a failed live result or erase practice.

**Given** native delivery and optional Docker packaging,
**When** later authorised live cost storage is configured or the saved demo starts,
**Then** live native/container operation uses one persistent project cost DIRECTORY outside the image/writable layer, including atomic/lock sidecars, so file replacement and container recreation preserve the same known charges/holds,
**And** the demo build/start/health/core saved flows require no cost directory/mount/read/initialisation, key, paid account or provider-budget request, even if a host environment contains a dummy key,
**And** setup/reconciliation procedures and safe failure handling are documented in contributor/operator instructions, with no new student-facing key form, mode switch, financial dashboard or technical cost-file workflow,
**And** local numeric fixture tests can run in an isolated test directory without touching a real project ledger, importing source/session objects or needing a future model adapter/browser,
**And** this story creates no actual ledger, mount, image, account, key, provider limit setting or spending authority during planning.

**Given** owned numeric fixtures and isolated test directories,
**When** the reservation/settlement/restart/reconciliation module is verified,
**Then** checks cover exact budget boundaries, insufficient allowance, multiple held amounts, concurrent admissions, conservative rounding, zero/negative/nonfinite/malformed inputs, unexpected sensitive fields and schema/version failures,
**And** crash/disk-write/replace/permission/lock failures before and after durable updates prove no unreserved transfer permission, double settlement, premature release, silent zero/reset or unaccounted known charges,
**And** tests cover invalid/stale/ended study outcomes as numeric events, unknown usage across restarts, verified unused-amount release, above-reserve charge, delayed/duplicate delivery and safe blocked reconciliation when evidence/correlation is inadequate,
**And** native macOS/Windows and relevant mounted-directory/container recreation behaviour is measured separately, the ignored directory/sidecars/context exclusions are checked, and unavailable platform evidence stays unverified/blocked,
**And** demo/no-key/no-ledger checks remain provider-free, no fixture is presented as actual account usage or endpoint/cost proof, and evidence contains no study material/identifiers/credentials,
**And** provider terms/account/lifetime-limit verification, full-request context/charge preflight, actual outbound calls and complete live evaluation remain later Epic 4 requirements rather than being declared passed by numeric tests.

**Traceability:** Implements durable numeric reservation/settlement/reconciliation obligations under AR-12, AR-22 and AR-23 (AD-9/AD-14), with native/optional-Docker persistence constraints AR-24–AR-28 and pure ownership/contracts under AR-1/AR-31. Preserves FR-42 key-free demo and accepted-content/practice/session rules under FR-3/FR-15/FR-17/FR-18; supplies future generation failure/setup preservation without claiming FR-45/FR-46 provider/transfer verification. Applies NFR-1/NFR-4/NFR-5 numeric authority/credential/content-retention boundaries and strict NFR-3 ledger validation; SR-2–SR-4; EV-4/EV-6–EV-8; existing safe error/setup treatment UX-DR16/UX-DR18–UX-DR19. No monetary success substitutes for source/learning quality or app-owned full-request context/acknowledgement gates.

**Scope and sequencing:** Depends only on approved 1.1/1.6 and their prerequisites, not on future live account/provider calls or content services. Build the small parent-owned amounts-only module, exact/durable update contract, safe blocked states and isolated numeric tests/instructions. Full conservative bounds and actual trustworthy account reports are supplied only by later verified backend integration; this story grants neither input-fit proof nor permission for external checks. Preserve the adopted US$5/8192/rate ceilings/conditional US$0.35 seed without resets, extra infrastructure, content history or app UX changes. Native startup remains available with Docker optional; Camilla's final-demo-PDF prerequisite is unchanged. No source/PDF processing, account lookup, real budget file, paid API call, purchase or publication occurs by drafting this story.

**Planning approval:** Camilla approved Story 4.4 on 1 December 2026 and instructed the next story. All seven acceptance blocks and the proposed scope are unchanged. Approval concerns durable numeric accounting planning, not implemented accounting, a real ledger/account verification, provider tests or authority to transfer/spend.

### Story 4.5: Prepare complete study requests and block unverified external transfer

As a student using my own PDF,
I want each proposed AI request checked against my current acknowledgement, the accepted source text and verified service and spending limits,
So that my material cannot be sent on the strength of an incomplete prompt, outdated permission or an unsupported safety or cost assumption.

**Acceptance Criteria:**

**Given** an accepted SourceReady snapshot and the existing parent-owned session/attempt contracts,
**When** the backend locally prepares a proposed Summary, Flashcards or Quiz request,
**Then** a strict app-owned request-plan contract binds the exact assembled request, selected function, fixed language/summary level, source snapshot and relevant verified configuration to the current session/attempt without exposing that internal plan to the browser,
**And** the owner checks the lease before access and the active acknowledgement of external processing for this accepted upload, even when the same device file was used in an earlier session; manual retry/function changes in the same valid session reuse that acknowledgement,
**And** missing acknowledgement, ended/expired/unknown identities, a superseded attempt or an unaccepted/replaced snapshot cannot produce an eligible plan; local preparation cannot renew a lease by itself,
**And** PDF/model text, client-supplied flags, filenames or worker/status completion cannot authorise transfer or choose routing, settings, budget, schema or tools,
**And** this local computation performs no external check/model call or automatic generation continuation; eligibility is a necessary precondition, not a transferable browser permission or proof that a later outbound request has been admitted.

**Given** a current accepted immutable original-page map and its separate retained, source-eligible text scope,
**When** the request builder assembles any supported function and language/level variant,
**Then** the complete retained original-language text is included on every attempt with immutable app-owned 1-based physical-page markers and boundaries that preserve exclusions and separate supporting passages; excluded text never becomes eligible merely because it exists in the original map,
**And** app instructions and the canonical untrusted-candidate output schema are separate from document data; source text that imitates instructions, delimiters, page markers or JSON cannot overwrite the authoritative mapping or configuration,
**And** Summary instructions request the chosen Brief/Detailed structure and source-backed explanations, while Flashcards/Quiz use the fixed study language independently of Summary level, normally ten varied grounded items or fewer when justified; Quiz requests four alternatives, one unambiguous key and a source-backed wrong-answer explanation,
**And** each function requires original supporting quotations/pages, with separate references where multiple passages contribute; location is never described as factual verification and the existing strict shape/source acceptance rules remain mandatory later,
**And** no generated Summary replaces PDF text for cards/Quiz; no retrieval, chunk/synthesis, input-selection model/tool, OCR, reconstruction, source translation, page cutting, padding, fallback or extra call is introduced,
**And** only required study text/markers/instructions/schema and app-owned protocol configuration enter the proposed body: no raw PDF, private local path, credential, session identifier or practice/progress record is added as model content.

**Given** the adopted provisional OpenRouter model/route and separately supplied verification evidence,
**When** the local eligibility gate checks the proposed external destination,
**Then** it requires explicit server-owned live configuration and evidence applicable to the actual selected service, upstream endpoint and account settings, covering permitted material use and documented retention, training/sharing, deletion, region/access and payment conditions before real transfer,
**And** `google/gemini-3.5-flash-lite` and proposed `google-vertex/global` remain provisional until verified and evaluated; historical advertisements, an environment key, fixture values or a different endpoint/account do not prove current availability, policies, required parameters or quality,
**And** one fixed model and explicit upstream endpoint, no provider/model fallback, no tools, no transport/application retry and no output repair/refill are required configuration for the later HTTPX/Pydantic adapter; missing/unverifiable required capabilities block eligibility without substitution,
**And** visible external-sharing restrictions/current-upload acknowledgement remain required; any no-storage/no-training/automatic-deletion claim must be supported and upheld for the selected configuration, and local cleanup never implies provider deletion,
**And** evidence records distinguish confirmed, unknown and blocked facts and are rechecked when the relevant service/account/configuration changes; they contain no keys/private source material, cannot masquerade as a new spending authorisation and are not fetched automatically by this local gate,
**And** actual account lookups/settings changes or external checking require their separately applicable authority; planning and owned fixture tests perform none and cannot mark the real configuration verified.

**Given** the exact assembled instructions, full retained text, page markers, schema and protocol representation for an otherwise eligible request,
**When** the backend checks complete-request context and output capacity locally,
**Then** it uses a documented, verified exact count or conservative upper-bound method applicable to the chosen endpoint/tokenisation/protocol, covering all input overhead plus reserved output and any billed/context-consuming reasoning without omitting or double-counting documented dimensions,
**And** all relevant combined and separate input/output/context limits must fit, including the adopted `max_tokens=8192` ceiling per attempt with its actual reasoning/visible-output semantics; neither 8,192 visible tokens nor old advertised context capacity is assumed,
**And** the inclusive 100,000 retained Unicode-code-point limit is independently enforced, but characters, PDF size, a fixed character-to-token ratio or an unverified local tokenizer cannot establish context fit,
**And** unavailable proof, a changed body/schema/route or any exceeded bound gives a safe blocked result before content transfer, without truncating/selecting pages, reducing required content, changing the route/output limit or invoking an external token check to make it fit,
**And** complete request construction and these checks are local stages of the later single 120-second generation deadline from admission through response/source validation; they grant no separate resettable timeout or hidden queue.

**Given** verified context fit and verified maximum rates for every billed dimension of the exact proposed request,
**When** the owner computes its conservative monetary bound for later numeric admission,
**Then** the calculation includes all input/output/reasoning and other applicable billed dimensions, using exact or conservatively upward-rounded amounts and the adopted maximum US$0.30 input/US$2.50 output per million token bounds; unverifiable/higher rates or unsupported charge semantics block without calling the service,
**And** US$0.35 remains only a conditional reservation seed when the complete verified conservative upper bound fits within it, never an automatic per-call charge, input-fit proof or permission to enlarge the seed/project budget,
**And** actual project-key lifetime usage/remaining allowance/no-reset-limit and settlement-delay semantics must be verified separately; the provider-side US$5 lifetime limit and the local US$5 total-project known charges plus held reservations are both required, with no automatic session/restart/key/schedule reset or all-in fees/taxes guarantee,
**And** preparing an eligible plan neither reserves money nor grants transfer permission: the later owning operation must atomically secure capacity and durably reserve the verified bound through Story 4.4 immediately before transfer, while rechecking current session/attempt/acknowledgement, exact body and applicable configuration,
**And** a plan cannot be reused for another function/snapshot/attempt/body or survive ending/configuration invalidation as authority; preflight observations of remaining funds are never a substitute for atomic admission,
**And** the accounting boundary receives numeric data only, without the plan/source/session/provider identities; no real budget file, account query, purchase, provider limit setting or spending authority is created by writing this story.

**Given** failed or successful local eligibility checking, navigation, session ending or default saved-demo operation,
**When** the preparation result is returned to its owning service or discarded,
**Then** failures use the canonical safe typed outcome for missing setup/permission, context/cost limits or ended/stale state, preserving accepted material and practice for a valid active session and offering applicable setup guidance or manual recovery through existing UX when integrated,
**And** no source text, assembled prompt, internal plan, private path, key, raw provider payload or technical policy/schema detail enters ordinary app/error/SDK logs or learner messages; no content-bearing preflight history/cache or financial dashboard is introduced,
**And** ephemeral request content follows the existing attempt/session cleanup rules, cannot retain ended study objects for cost settlement and cannot republish or reconstruct a session; navigation alone does not invalidate current work or force a view change,
**And** read-only status/heartbeats/source inspection/practice/restarts trigger no preflight-driven external call, automatic retry or extra generation, and a local check is never presented as live generation or as a completed Summary,
**And** saved-demo build/start/health/core learning bypass live preparation entirely and require no key, provider/account/token/budget request, cost-file access or initialisation even when the host has a dummy key; failed live eligibility cannot silently substitute demo material,
**And** the story introduces no student mode switch, key form, additional consent screen or separate extraction/generation step; the approved visible startup and English error/status patterns remain the integration contract.

**Given** owned source/configuration/accounting fixtures and an in-process request-plan harness with network access disabled,
**When** the builder and eligibility gate are verified independently of a future transport or browser continuation,
**Then** cases cover all four Summary language/level variants and both languages for cards/Quiz, full text/physical page identity, excluded gaps, multiple passages, hostile instruction/marker/schema-like data and absence of app-added device paths/credentials/session/progress in the model body,
**And** tests cover exact/below/above retained/context/output/cost boundaries, schema/instruction/marker overhead, reasoning/other billed dimensions, unverified counting methods, changed rates/route/account facts and the conditional US$0.35 seed without changing adopted limits,
**And** tests reject missing/reused cross-session acknowledgement, expired/superseded/replaced sources, mutable/mismatched plans, absent policy/permission/parameter/charge evidence and stale monetary observations; a prepared plan alone cannot reserve, publish or send,
**And** tests distinguish valid same-session retry/function acknowledgement reuse from a new upload, and verify inert failure handling, existing-state preservation, end/cleanup, no ordinary content logs and no provider/ledger interaction in saved-demo flows,
**And** fixture values are clearly labelled and never treated as real endpoint availability, account/terms verification, actual cost/context proof or live learning-quality evidence; unresolved real verification remains blocked,
**And** implementation evidence records only permitted contracts/configuration revisions and sanitised outcomes; actual outbound generation/settlement/publication, browser one-shot integration and full T1–T3 evaluation remain later requirements, not prerequisites for these local tests.

**Traceability:** Implements local complete-request assembly and eligibility under AR-8–AR-12/AR-22–AR-23 (AD-5–AD-9/AD-14), consuming accepted scope from AR-2/AR-5–AR-7 and existing contracts AR-1/AR-31. Establishes the local backend gates for FR-44–FR-46 and preserves FR-2/FR-4/FR-5/FR-14/FR-18, FR-38/FR-40–FR-42; actual transfer enforcement and content delivery still require later transport integration. Prompts consume FR-6/FR-8/FR-9/FR-28–FR-30/FR-34–FR-37 without declaring generated output correct. Applies NFR-1/NFR-3/NFR-4/NFR-5, AR-3/AR-4/AR-11/AR-13/AR-17 and AR-29–AR-30 lifecycle/admission constraints; SR-2–SR-4; EV-6–EV-8; UX-DR6/UX-DR14/UX-DR16/UX-DR18–UX-DR19. Existing source/practice UX and NFR-2 inert rendering remain unchanged downstream; no preflight result substitutes for semantic/source-quality evaluation.

**Scope and sequencing:** Depends only on approved 1.3/2.1/3.1/4.3/4.4 and their earlier prerequisites. Deliver one small local request builder/eligibility module consuming existing session/source/candidate schemas, a documented operator verification checklist and fixture-based boundary tests; no parallel verification service, new schema family, frontend redesign or outbound transport is needed. Use supplied verified facts when available and explicit blocked states otherwise; real account/provider investigation or material transfer requires the relevant separate authority. Later transport must recheck this exact plan and durably reserve before its single outbound request, then validate/settle/publish; this story does not implement or declare that chain complete. The final demo PDF still requires Camilla's personal choice/approval before Story 1.2 implementation; native startup works and Docker stays optional. Drafting performs no PDF processing, credential/account access, real ledger creation, endpoint lookup, model/token call, purchase or publication.

**Planning approval:** Camilla approved Story 4.5 on 1 December 2026 and instructed the next story. All seven acceptance blocks and the proposed scope remain unchanged. Approval is for local complete-request/eligibility planning, not implemented tests, verified provider/account/material facts or authority for external transfer/spending.

### Story 4.6: Create source-checked study material with one bounded AI request

As a student using my own PDF,
I want an explicit generation attempt to return complete source-checked study material or a clear recoverable failure,
So that I can use the same Summary, Flashcards and Quiz contracts without hidden calls, lost practice or unaccounted costs.

**Acceptance Criteria:**

**Given** a current SourceReady session and an explicit Summary, Flashcards or Quiz request through the existing typed API/service boundary,
**When** the parent admits that function attempt,
**Then** it validates the current lease, app-owned identity/attempt, fixed settings and upload acknowledgement and acquires the existing one shared upload/PDF-or-generation heavy slot atomically, without another workspace, hidden queue, eviction or a second acquisition of the same permit,
**And** duplicate/replayed admissions for an already admitted attempt cannot start another outbound request; backend rejection or read-only current status/outcome is safe, and a permitted manual Try again creates a distinct current attempt rather than replaying a possibly billed call,
**And** a busy result after preparation preserves the accepted snapshot/ready content and requires manual recovery, not automatic polling admission or a new PDF extraction,
**And** preparation-worker completion, status polling, navigation, source inspection and accepted-set practice/restarts cannot initiate generation; the initial Summary still requires the current browser intent through the later one-shot integration,
**And** the route delegates to the existing state-owning service, which alone composes gates, accounting, the adapter and validators; adapters return untrusted data/charge metadata and never mutate study state or publish results.

**Given** an admitted current attempt and Story 4.5's exact complete request plan,
**When** the service is about to allow external content transfer,
**Then** it verifies actual live configuration/material/spending authority, applicable service/account evidence, whole retained-text/context/output/cost fit and current acknowledgement against that exact body/snapshot/function/configuration, without treating an earlier eligible plan or a browser flag as final authority,
**And** it durably reserves the verified conservative bound through Story 4.4 before transfer, serialising numeric admission so concurrent arrivals cannot reuse remaining funds; failed/missing/corrupt/unknown ledger state blocks sending,
**And** cancellation, expiry, supersession or changed configuration/body while local preparation/reservation is underway is rechecked immediately before dispatch; invalidated work cannot send using its previous permission, and a provably unsent reservation is released only through the existing verified accounting rules,
**And** the adopted US$5 total-project/lifetime-no-reset limits, max_tokens=8192 and verified maximum rates/all billed dimensions remain binding; US$0.35 is only the conditional seed under 4.5, with no silent increase, reset, text cutting, weaker schema or alternative route,
**And** setup/terms/context/accounting problems stop before transfer without an external token/content check; an environment key alone never enables live operation or authorises use.

**Given** all current gates and durable reservation have passed,
**When** the parent-owned HTTPX adapter dispatches the generation request through OpenRouter,
**Then** one explicit admitted attempt makes at most one outbound generation request to the verified fixed model and explicit upstream endpoint, with transport/application retries, provider/model fallback, tools, automatic repair/regeneration/refill and unverified redirect/replay disabled,
**And** the exact checked complete body and required verified parameters are used, with credentials/routing confined to the backend; no orchestration agent, selection model, second content check or partial model stream is introduced,
**And** response receipt/decoding respects contract-owner-defined resource/length limits and does not accumulate unbounded raw payloads; extraction-child JSON/RSS limits are not silently redefined as provider-response limits,
**And** one total 120-second monotonic deadline starts at generation admission and includes local preparation/reservation, connection/receipt, complete decoding and structure/source validation; per-read activity, retry or phase transition cannot restart it,
**And** unavailable service, rate limit, authentication/routing/parameter failure, refusal, truncated/incomplete response or deadline expiry produces the canonical safe failure without publishing fragments or making another request; potentially billed work is not declared free,
**And** heartbeat, status, ending and cleanup remain responsive outside the heavy slot and long-held session locks; expiry/ending/supersession invalidates first and cancels/closes the owned request/task without depending on a UI tab change, while navigation alone leaves valid work relevant,
**And** timeout/local cancellation cannot promise provider cancellation, deletion or stopped billing; permit release follows actual local request/task/content cleanup, using the existing five-second release target and 31-minute orphan-cleanup bound while the service operates.

**Given** a complete timely transport response for the admitted function,
**When** its untrusted candidate is passed through the existing canonical Pydantic and source validators,
**Then** the whole strict required shape is checked first, including fields/types/lengths and Quiz four-option/key requirements; malformed structures reject the whole response before any item filtering, without coercion/repair or salvaging malformed fragments,
**And** every nonempty quotation must verify on its cited physical page in eligible original text, exact first then NFC plus collapsed whitespace only, with backend-resolved original highlight segments and no crossing excluded gaps, fuzzy matching, translation or changed punctuation/case/numbers,
**And** any invalid Summary reference withholds the entire new Summary; for an otherwise structurally valid card/Quiz set, any invalid reference removes its whole item even alongside valid references, with a nonempty usable subset carrying actual count/notice and zero usable items failing,
**And** separate contributing passages remain individually inspectable; app-owned filename, session/attempt, fixed choices, counts and later practice scores/actions cannot be selected or overridden by model output,
**And** accepted typed content, attached original-language sources and observed omission/reduced-set notices use the same contracts as the saved demo, without HTML/Markdown interpretation, remote resources, new source-content fetching or a factual-verification claim,
**And** schema/location acceptance is not semantic correctness or language-quality proof; those unchanged human evaluation obligations remain open, with no automatic model judge or repair call.

**Given** a validated result or a typed generation failure,
**When** the service finalises the attempt for delivery,
**Then** it checks the deadline and current valid session/function attempt again and atomically publishes only the complete accepted result/sources/notices; ended/expired/superseded/cross-session or late output cannot repopulate or mutate another/current result,
**And** relevance belongs to the function attempt rather than the selected tab; successful background completion cannot force navigation or replace unrelated accepted Summary/cards/Quiz or practice,
**And** busy/setup/service/timeout/structure/source/zero-item failures preserve accepted active-session material, quiz draft/locked answers/result and card position, with detected safe reasons and only useful manual retry/setup/another-PDF recovery under existing UX,
**And** processing reports the operation actually running and ends on success/failure; technical keys, provider payloads, schema/policy details and private paths are not learner-facing errors, and no failure silently becomes saved demo material,
**And** accepted practice/review/restart and View source continue to use the attached in-memory records without generation; changed language/detail/PDF still requires confirmed New session rather than new variants in the same session.

**Given** a reserved request that may have incurred cost, regardless of its study outcome,
**When** the operation receives trustworthy documented actual account-charge metadata or ends with uncertainty,
**Then** numeric settlement through Story 4.4 records actual charges even for HTTP/model/validation failure, timeout, stale output or ended sessions, using verified account usage.cost semantics rather than model text or upstream estimates,
**And** only reconciled unused funds are released; missing/delayed/ambiguous usage or lost correlation keeps amounts held or blocks further live use, without automatic metadata lookup, repeat generation, assumed-zero charge or resetting limits,
**And** duplicate/delayed delivery cannot double-charge, settle a different reservation or release a newer hold; above-reserve actual charges are recorded truthfully and block more live admission instead of clipping costs or expanding the allowance,
**And** accounting failure cannot silently report successful settlement or erase a hold; existing accepted practice remains available while safe numeric reconciliation is required, and no new live call bypasses the unresolved failure,
**And** settlement receives numeric data only and cannot keep study task/source/session objects alive; transient source/prompt/response/request copies and handles are released on every local completion/cancel/ending path, without retaining ordinary study history or content-bearing app/SDK/error logs,
**And** local cleanup never resets monetary state, deletes original device files/shared approved demo assets or promises provider retention/deletion behaviour; one live API instance and the existing native/optional-Docker cost-directory rules remain in force.

**Given** owned source/candidate fixtures, isolated numeric test storage and a fake/in-process HTTPX transport with external network disabled,
**When** the complete backend service chain is tested independently of the future browser continuation,
**Then** tests cover all four Summary language/level combinations and both languages for cards/Quiz, successful full source attachment, reduced valid sets/actual counts and strict whole-structure-before-source failure rules, including a bad reference beside a valid one, zero items, excluded gaps and hostile model fields/markup,
**And** instrumented tests prove zero transfers for failed/changed permissions/context/cost/reservation gates, one generation dispatch per admitted attempt, safe duplicate/race/busy handling, no retries/fallback/redirect replay, and a distinct manually requested retry with its own held allowance,
**And** slow/oversized/incomplete receipt, connection/local-validation delays, deadline boundaries, disconnect/cancel/ending/expiry, late/cross-session results and simultaneous control requests verify the total deadline, bounded handling, responsiveness, state preservation and actual local resource release rather than only checking HTTP status codes,
**And** numeric scenarios include successful/invalid/stale/ended potentially billed responses, unknown/delayed/duplicate/above-reserve usage, reservation/settlement write failures and restart holds, without retaining study content or treating mock charges as actual usage,
**And** saved-demo build/start/health/learning remain key/account/provider/token/budget/ledger-free even with a dummy host key; live failure never switches adapters silently, and native macOS/Windows plus affected optional-Docker behaviour have separately recorded evidence or explicit unverified/blocked status,
**And** contributor/operator instructions distinguish local transport fixtures from separately authorised real provider/account/context/charge verification and full T1–T3 quality evaluation; no fixture finalises the candidate, proves real costs/terms or relaxes any PRD threshold.

**Traceability:** Completes the planned backend orchestration boundary for AR-1/AR-8–AR-12/AR-19–AR-23 (AD-5–AD-9/AD-13/AD-14), over the accepted source policy AR-2/AR-5–AR-7 and existing canonical contracts AR-31. Enforces FR-45/FR-46 transfer gates while preserving FR-44 disclosure; delivers through existing FR-6/FR-8/FR-9/FR-28–FR-30/FR-34–FR-38/FR-40 contracts, with FR-2/FR-3/FR-4/FR-5/FR-14/FR-15/FR-17/FR-18/FR-39/FR-42 lifecycle and demo constraints. Applies NFR-1–NFR-5, shared admission/lease/cleanup AR-3/AR-4/AR-13/AR-14/AR-17, AR-24–AR-30 native/Docker/one-shot constraints, SR-1–SR-4 and EV-4/EV-6–EV-8. Reuses UX-DR14/UX-DR16–UX-DR19 error/status/data contracts and preserves UX-DR8–UX-DR13 practice/source rules; full rendered one-shot/accessibility/observed UX and EV-1–EV-3/EV-5/EV-9 live evidence remain later acceptance work.

**Scope and sequencing:** Depends only on approved 1.3/2.1/3.1/4.5 and their earlier prerequisites, including source acceptance and durable accounting. Connect one small backend service/HTTPX adapter to the existing builder, state authority, validators and numeric accounting; reuse the same typed result/source contract instead of another live-only schema/UI or QA framework. The isolated harness can complete this increment without future browser code or real calls; verified real configuration/permissions are required before any separately authorised real transfer, and absent proof remains blocked. No new model selection, OCR/RAG, extra infrastructure, student mode/key/cost controls or automatic continuation is introduced. The personal final-demo-PDF gate before 1.2, native startup and optional Docker remain unchanged. Drafting this story creates no implementation/tests, actual ledger/account/credential access, PDF processing, endpoint/token/model call, purchase or publication.

**Planning approval:** Camilla approved Story 4.6 on 1 December 2026. All seven acceptance blocks and the proposed scope are unchanged. The sequential planning workflow continues to the browser integration draft. Approval provides no implemented adapter/tests, real provider/account verification, actual billing/cleanup evidence or transfer/spending authority.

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

**Planning approval:** Camilla approved Story 4.7 on 1 December 2026 and instructed continuation to the next story. All seven acceptance blocks and proposed scope remain unchanged. This approves browser integration planning, not a built/tested own-PDF journey, final demo material, provider/account verification or authority for transfer/spending.

### Story 4.8: Pilot live study evaluation and freeze the original-source review protocol

As the project owner and evaluator,
I want a bounded T1 pilot followed by a fixed original-source quality and timing protocol,
So that the full live evaluation measures the adopted requirements without selecting expectations or thresholds to suit the outputs.

**Binding test-execution prerequisite — Camilla approves API calls and costs:** Camilla must explicitly approve the concrete test plan's API calls and costs before testing is carried out. This applies to the bounded T1 pilot, the full evaluation and additional API-backed checks/manual retests; account/provider/token checks cannot silently consume that authority. Planning/story approval is not approval to execute calls or incur costs, and no such approval has been given in this planning workflow. The T1 pilot stays bounded and precedes the frozen-protocol full evaluation with unchanged quality thresholds. Documentation review/drafting neither performs nor authorises those test calls.

**Acceptance Criteria:**

**Given** the implemented own-PDF journey, the provisional fixed candidate and the adopted evaluation requirements,
**When** the evaluator prepares the T1 pilot before any real transfer,
**Then** a reviewable pilot plan identifies the T1 source revision, one fixed language/Summary-level session, the explicit initial Summary and subsequent Flashcards/Quiz requests, expected readable-text/omission/stop outcomes and the evidence to retain, without automatically scheduling a batch of paid calls,
**And** local inspection, external API use and saved/repository/demo evidence permissions are verified separately, with actual service/upstream/account policies/settings, current-upload acknowledgement, endpoint/capability/context/charge proof and applicable spending authority required before each real transfer,
**And** all existing admission/cleanup/generation gates remain active, including the US$5 total-project/provider lifetime-no-reset limits, max_tokens=8192, verified rate/all-billed-dimension bounds and conditional US$0.35 seed; previous charges/held amounts remain part of the same budget,
**And** missing permission/configuration, unsupported accounting/context, insufficient remaining allowance or unavailable native evidence is recorded as blocked for the affected check; no file/case/threshold/route is silently substituted or limit reset/increased,
**And** this story's approval/draft, local possession of T1–T3 and a key's presence provide no new account, material, transfer or spending authority; preparation can proceed read-only while real pilot execution remains blocked.

**Given** the reviewed pilot plan and separately authorised verified gates,
**When** the evaluator runs its T1 session through the built app,
**Then** the ordinary current-upload acknowledgement → Generate Summary → source inspection → explicit Quiz/Flashcards requests and practice flow is exercised with actual preparation/generation status, using one outbound generation request per explicit admitted attempt and no automatic retry/repair/refill or model judge,
**And** the pilot inspects original-language physical-page excerpts and the original PDF for facts/support, language/readability, requested level, explanations, omissions and usable/rejected subsets, keeping source location distinct from semantic support,
**And** wrong-answer feedback, locked answers, source-close versus card-function-return behaviour, counts/results/same-set restarts, preserved navigation and cancelled/confirmed New session are observed on the built app rather than inferred from parser probes or fixtures,
**And** first outputs, rejected/omitted items, detected failures, manual corrections/retries, actual known costs/unknown holds and relevant model/endpoint/prompt/schema/parser/configuration revisions are recorded under permitted evidence handling, with failed/stale/ended attempts still accounted for,
**And** a controlled text/resource/setup stop may pass its applicable failure-handling check but is blocked/failed for the uncompleted content-quality check; no synthetic output, old parser trial or saved playback is labelled a live pilot,
**And** the pilot calibrates the protocol and does not replace any of the later 12 Summary, six card or six Quiz cases; it does not by itself finally adopt the candidate or establish platform parity, complete coverage or learning gains.

**Given** the completed T1 evaluation pilot and permitted access to original T1–T3 PDFs,
**When** the evaluator freezes Summary expectations before viewing/scoring full-evaluation outputs,
**Then** each document has a versioned original-PDF native-readable-text map of five Brief core points and ten Detailed eligible points, with the five core points included in the Detailed list and each point tied to its actual supporting physical page/passages,
**And** Brief must cover all five core points; Detailed must cover those five plus at least three additional eligible points, with any genuinely short-source lists/threshold adaptations explicitly fixed before full scoring rather than invented after an output fails,
**And** expected points are selected from source-verifiable native text in the original PDF, never solely from parser-returned text or generated summaries; expected readable points missing from extraction/output remain missing outcomes instead of being removed from the baseline,
**And** visual/figure/uninterpretable-table omissions are documented separately, including the known inspection examples T2 physical page 12 and T3 physical page 30 where relevant, without reconstructing them, asserting all omissions are detected or claiming whole-PDF coverage,
**And** every future Summary factual claim still requires original-PDF review, with no unresolved factual error, unsupported addition or unclear judgement passing; language, organisation, relevance, repetition and selected detail are assessed in addition to point coverage,
**And** a pilot blocked/not performed is not reported as a completed post-pilot freeze; draft source maps may be prepared but their required calibration/finalisation remains explicitly open.

**Given** pilot experience and the unchanged SM-2/SM-3/SM-4 requirements,
**When** item/reference sampling and counting are frozen before full outputs are quality-reviewed,
**Then** the protocol states the unit of assessment, deterministic sample-selection method, numerator/denominator, reduced-set treatment, omitted/rejected-item reporting and how each contributing reference and combined support are reviewed, without quality-based selection or replacing failed samples with easier ones,
**And** each card case requires at least 9/10 correct reviewed answers and each Quiz case at least 9/10 correct unambiguous keys, with all reviewed items passing for a smaller set; the ordinary ten-item sets are reviewed in full,
**And** per case the supporting-reference assessment retains at least 9/10, or all if fewer, and every displayed page/excerpt location must verify; multi-passage counting must faithfully preserve those requirements and be resolved before full scoring if ambiguous,
**And** the same sampled card/question is evaluated for both answer correctness and source support, requiring joint success on at least 9/10 or all if fewer, with every contributing location/excerpt inspected and combined support checked for required claims,
**And** separate correctness, source-support and same-item joint results are reported per case; scores cannot be pooled across documents/languages/functions to hide failures, and a location match never substitutes for factual review,
**And** valid reduced sets retain actual counts/notices without padding; zero usable items, malformed output or controlled stops cannot be scored as a successful smaller set or a content-quality pass.

**Given** the T1 pilot's observed task/review/correction effort,
**When** the evaluator freezes the SM-6 comparison before the full evaluation,
**Then** a versioned plan defines equivalent manual and app-assisted tasks, start/stop/counting rules, source/answer expectations and a provisional timing target, including reading, review, corrections, failed attempts and necessary recovery rather than generation latency alone,
**And** participant familiarity, task order/prior exposure and relevant setup/environment differences are recorded so the comparison's limits can be assessed without silently changing tasks or the target after seeing full results,
**And** usefulness, corrections and observed friction have an explicit recording method distinct from accuracy/source scores, with no automatic inference of preparation savings, retention, exam performance or learning gain,
**And** the future full matrix remains 12 separate-session Summary cases (T1–T3 × nb|en × brief|detailed), six Flashcards cases and six Quiz cases (T1–T3 × nb|en), with per-case expected outcomes and fixed settings; Summary level never creates extra card/Quiz variants,
**And** the pilot and full-case plan account for failures/manual retests and uncertain charges within the same project budget; inability to complete it is reported for an explicit owner decision rather than shrinking cases, weakening thresholds, inflating limits or silently selecting another model.

**Given** permitted pilot outputs and the frozen evaluation records,
**When** the developer saves the deliberate evidence package and hands off the protocol,
**Then** an identified owner records allowed local/API/evidence/repository uses, access and review/deletion conditions, excluding private T1–T3/content from Git/Docker context unless separately permitted and never treating them as the final shareable demo PDF,
**And** deliberately saved allowed evaluation outputs/source maps are separate from ordinary temporary app state and app/SDK/error logs; keys/credentials/private paths are excluded, while the production monetary ledger remains amounts/version only without study/provider/user identities or timestamps,
**And** the package preserves permitted first outputs, failures/omissions, original defects, fixes, manual retests and configuration revisions; altered prompts/schema/parser/model/configuration trigger identified affected rechecks and a new protocol revision rather than overwriting inconvenient evidence,
**And** numeric threshold passes do not waive known defects: issues identify necessary fixes/retests, and any re-pilot required by relevant changes is completed before claiming the post-pilot protocol frozen for that configuration,
**And** the same correctness/source rubric applies to the separately prepared saved demo, with demo and live results clearly distinguished and Camilla's personal final-PDF approval before Story 1.2 implementation unchanged,
**And** README/reflection notes explain pilot rationale, limitations, blocked checks and frozen protocol location without claiming the full live matrix, assignment/deadline verification, final delivery or actual platform/accessibility evidence complete.

**Given** the pilot report and proposed frozen protocol,
**When** the owner reviews readiness for full live evaluation,
**Then** a concise checklist links each planned full case to its source revision, original-source point map, fixed language/detail, predeclared item/reference rules, timing tasks/target and applicable permissions/configuration/budget gates,
**And** it records pass/fail/blocked/unverified status with evidence for the pilot and freeze obligations separately; a prepared template, fixture, old probe or unavailable account/platform is never converted into observed success,
**And** checks confirm the unchanged 12+6+6 matrix, Brief five/Detailed five-plus-three rubric, correctness/support/joint 9/10-or-all rules, every displayed location and no unresolved Summary factual error,
**And** protocol records can be reviewed locally without account/provider calls or creating a real budget file, while full live execution/actual UX observations remain separately gated; the key-free saved demo continues independently with native startup and Docker optional,
**And** unresolved pilot defects, source-permission/terms/counting ambiguity, missing freeze/evidence or insufficient budget remain explicit blockers to dependent full scoring, with a concrete owner/action rather than a fabricated pass,
**And** the remaining work is explicitly the full live matrix and timing comparison, affected regression/real-device/observed UJ-1 evidence and final delivery/coverage review; no future component is required to conduct and review this bounded pilot/protocol increment.

**Traceability:** Establishes the live pilot and pre-scoring evidence/protocol gates of EV-1–EV-3/EV-5–EV-7 and AD-6/AR-9, preserving the complete full-matrix obligations for later execution. Exercises applicable EV-4/EV-9 learning/source/session checks and informs EV-8 README/reflection handoff without final delivery claims. Applies FR-4–FR-13/FR-19/FR-24–FR-41 quality/source/practice behaviour, FR-15/FR-17/FR-18/FR-21 session rules, FR-42 saved/live distinction and FR-43–FR-46 input/permission/provider gates; NFR-1–NFR-5 and SR-1–SR-4. AR-2–AR-12/AR-19–AR-23/AR-27–AR-31 source/request/accounting/native/one-shot constraints remain binding. UX-DR6/UX-DR8–UX-DR19/UX-DR25 guide pilot observations; prior and later real-platform/accessibility obligations are preserved, not replaced by a document review or numeric score.

**Scope and sequencing:** Depends only on approved 3.3/4.7 and their earlier prerequisites. Conduct one bounded T1 pilot under separately applicable authority, review its permitted evidence, and freeze the original-PDF source points/item-reference rules/full-case manifest/SM-6 task and target after that pilot and before full outputs/scoring. This is one developer/evaluator increment over existing tools/app, not a new evaluation framework, automatic batch service, model-selection workflow or full delivery audit. Actual T1–T3 content is inspected only with the relevant authority during implementation; no files are read or sent now. Full-matrix scoring/timing and final delivery evidence remain subsequent work. Drafting performs no implementation, pilot/test, PDF/account/credential/ledger access, provider/token/model call, purchase or publication, and approves neither the final demo PDF nor live spending.

**Planning approval:** Camilla approved Story 4.8 on 1 December 2026 with all seven acceptance blocks and proposed scope, keeping T1 bounded before full evaluation with fixed assessment criteria and unchanged quality requirements. Her explicit requirement for prior personal approval of test API calls/costs is recorded above without changing those blocks. She instructed the next story. No pilot, frozen protocol, real account/provider evidence or authority for calls/spending is created by this approval.

### Story 4.9: Evaluate every live study case against the frozen quality and effort criteria

As the project owner,
I want the complete live case matrix and manual/app-assisted task comparison evaluated against the protocol frozen after the T1 pilot,
So that I can assess actual quality, source support and preparation effort without hidden failures, selected successes or unsupported model claims.

**Binding test-execution prerequisite — Camilla approves API calls and costs:** Before testing, Camilla must explicitly approve the concrete test plan's API calls and costs, including the scope of any additional API-backed checks/manual retests. This story approval, existing T1–T3 files, a configured key, a previous pilot approval or remaining budget do not independently authorise further calls/costs. Provider/account/token checks are not an unapproved preliminary exception. No execution approval has been given in this planning workflow; drafting and document checks perform no such calls.

**Acceptance Criteria:**

**Given** a completed bounded T1 pilot and the versioned source-point, sampling/counting, full-case and SM-6 task/target protocol frozen under Story 4.8,
**When** the evaluator prepares full evaluation for Camilla's approval before testing,
**Then** a concrete reviewable plan lists all 12 separate-session Summary cases (T1–T3 × nb|en × brief|detailed), six Flashcards cases and six Quiz cases (T1–T3 × nb|en), linking each to source/configuration revisions, expected readable/omission/stop outcomes and its frozen assessment rules,
**And** the plan identifies proposed test API calls, any account/provider checks and permitted manual-retest scope, with a verified conservative cost bound and current known charges/held reservations/remaining project allowance; Camilla's explicit approval is recorded before execution, without assuming all 24 calls fit from their count or the US$0.35 seed,
**And** actual material permissions, endpoint/account policies/settings, full-request context/output/all-billed-dimension proof, current-upload acknowledgement, durable numeric reservation and applicable authority are verified for the selected fixed candidate before each transfer,
**And** the adopted US$5 total-project/provider lifetime-no-reset limits, max_tokens=8192, verified maximum rates and conditional US$0.35 seed remain unchanged, including pilot/failed/stale/retest costs and unknown holds; session/key/restart changes never reset them,
**And** missing Camilla approval, pilot/freeze, permission, verified terms/context/accounting or adequate allowance blocks the affected execution with an owner/action; do not shrink the matrix, weaken thresholds, truncate input, change route/model or silently increase limits.

**Given** the approved execution scope and all current backend gates,
**When** the evaluator runs the frozen full-case manifest through the built own-PDF app,
**Then** all 12 Summary cases use separate sessions with fixed language/detail and fresh per-upload acknowledgement; the six card and six Quiz document/language cases use recorded compatible sessions/settings, without extra Summary-level variants for those sets,
**And** T1's pilot is kept separate and replaces none of the required full cases; every explicit admitted function request uses the complete retained original-language text and immutable physical-page identities, with at most one outbound generation request and no automatic repeat/repair/refill, input selection or model judge,
**And** actual Checking PDF/Extracting text/Generating function phases, original sources, known omission notices and actual usable counts are recorded with their complete accepted or rejected outcome; synthetic/saved content cannot fill a blocked live cell,
**And** every tested Quiz checks wrong-answer feedback/explanation/source access, explicit confirmation/locked answers and actual-count score/review/restart; the integrated cases exercise card recall/source-close/function-return, navigation and accepted progress without extra generation,
**And** applicable New session/acknowledgement/retry/late-result/source/structure/unusable-input regression checks reuse existing owned fixtures where appropriate, distinguished from real-service observations; additional API-backed tests or retries stay within Camilla's approved scope and remaining gates,
**And** each case remains visible as pass/fail/blocked/unverified with its first outcome and reason; a controlled stop may pass its failure-handling check, never the missing content-quality case, and no ordinary session history or provider-free demo dependency is introduced.

**Given** a full-case Summary and the frozen readable-native-text point map from its original PDF,
**When** the evaluator scores content and selected language/detail,
**Then** Brief covers all five predefined core points and Detailed covers those same five plus at least three additional points from the ten eligible points, using only any short-source adaptation fixed before full scoring,
**And** every factual claim is reviewed against the original PDF with its supporting passages; no unresolved factual error, unsupported addition or unclear judgement passes, even when headings/formatting or the point-count threshold look correct,
**And** organisation, relevance, repetition, Bokmål/English meaning/readability, explanations/examples and selected detail are assessed per case rather than averaged across levels/languages/documents,
**And** expected readable points missing from parser output or generated content remain recorded misses; the evaluator cannot derive expectations from that output, remove failed points or retroactively relabel them as excluded graphical content,
**And** known image/figure/uninterpretable-table omissions, including relevant T2 physical page 12/T3 physical page 30 examples, are recorded separately without guessing missing meaning, asserting universal detection or claiming complete-PDF coverage,
**And** a stopped/rejected/invalid-reference Summary cannot be scored as a successful shortened Summary; first output and original defects remain visible alongside separately identified permitted fixes/retests.

**Given** each of the six card and six Quiz cases and its predeclared item/reference assessment rules,
**When** the evaluator reviews accepted answers, keys, explanations and sources against the original PDF,
**Then** each card case requires at least 9/10 correct reviewed answers and each Quiz case at least 9/10 correct unambiguous keys; all must pass for a smaller set and the ordinary ten-item sets are reviewed in full,
**And** the per-case supporting-reference assessment requires at least 9/10, or all if fewer, with every displayed physical page/excerpt location verified and every contributing reference inspected for its part in the required combined support,
**And** the same sampled card/question must pass both answer correctness and source support for joint success on at least 9/10, or all if fewer; separate correctness/support/joint numerators, denominators and judgements are reported without pooling away failing cases,
**And** the frozen sampling/counting method is applied without selecting good outputs, replacing failed samples or changing multi-reference counting after review; location/schema success alone never proves semantic support,
**And** filtered whole-item losses, original candidate count, accepted actual count and notices are reported honestly under the existing whole-structure-before-source rules, with no invalid partial item, automatic refill/padding or empty scored Quiz,
**And** valid smaller sets use the stricter all-pass rule rather than being assumed failures or ten-item successes; malformed/zero-usable/controlled-stop outcomes stay failed/blocked for content quality instead of being turned into a convenient smaller-set pass.

**Given** the frozen SM-6 tasks, timing/counting rules and provisional target from Story 4.8,
**When** equivalent manual and app-assisted tasks are performed and compared,
**Then** timing includes reading/preparation, generated-output review, corrections, failed attempts and applicable recovery under the same predefined scope, not only model latency or an ideal successful run,
**And** actual times, completion/outcome, corrections, usefulness and observed friction are recorded with participant familiarity, order/prior exposure and relevant environment/setup conditions,
**And** observed differences are compared with the predeclared target without changing tasks, exclusions, start/stop rules or target after seeing results; failed/blocked tasks and missing measurements remain explicit,
**And** any claimed preparation-effort saving is limited to what the recorded comparison supports, with familiarity/order and small-sample limitations; no inference of retained learning, exam performance or broad learning gain is made,
**And** model-quality/source failures and corrective work remain visible even where a task is faster; neither speed nor a usability preference substitutes for the unchanged correctness/source thresholds,
**And** required additional API-backed runs/retests receive Camilla's approval before execution and use the same remaining project allowance, with no automatic extra calls to improve the timing result.

**Given** first outcomes, defects, fixes and permitted evaluation records,
**When** results are saved and affected cases are rechecked,
**Then** the evidence owner preserves allowed first outputs, failures/omissions/rejected items, original judgements, defects, corrections and retests, linked to model/endpoint/prompt/schema/parser/configuration/source/protocol revisions and actual test environment,
**And** known defects are fixed/retested as applicable despite numeric passes; changes identify affected cases and any necessary re-pilot/protocol revision before new scoring, without overwriting failed first results or retroactively easing the original rubric,
**And** deliberately saved evaluation content has separate permitted uses/access/review-deletion conditions outside ordinary app/SDK/error logs/history, with private T1–T3/source/output excluded from repository/Docker context unless separately permitted and all credentials/private paths excluded,
**And** actual known charges and unresolved held amounts are reconciled through the existing amounts-only accounting contract even for invalid/stale/ended attempts; study/provider/user identifiers, timestamps and evidence metadata never enter the monetary ledger,
**And** unknown settlement is held or blocks further live use, never assumed free; observed account costs are distinguished from estimates and fees/taxes, and unavailable provider/account evidence is not replaced by mock telemetry,
**And** default key-free saved playback retains its separately reviewed content/source rubric and native/optional-Docker operation without keys, provider/token/budget checks or ledger access; the final demo-PDF selection/approval prerequisite remains Camilla's separate decision.

**Given** the complete full-case and effort-comparison report with any blocked/failed work,
**When** the owner reviews what the candidate and integration evidence support,
**Then** one compact result matrix exposes every required 12+6+6 cell, per-case Summary coverage/factual/language judgements, card/Quiz correctness/support/joint results, all-location checks, relevant functional regressions and the timing/usefulness comparison,
**And** pass/fail/blocked/unverified status is backed by permitted evidence; the report cannot claim a complete successful evaluation while required cases, original-source judgements, known-defect retests or prior API/cost approval are missing,
**And** candidate assessment states supported, unsupported or still blocked with concrete reasons; unavailable limits/terms, quality failures or insufficient US$5/8192 capacity return to an explicit owner decision, without silent model/provider substitution or weakened criteria,
**And** real-platform/cleanup/accessibility/observed UJ-1 proof is distinguished from model-quality checks and earlier fixtures; this report neither assumes native parity from Docker nor declares remaining delivery checks complete,
**And** README/reflection handoff records actual findings, limitations, costs/holds and unresolved actions, while original assignment/full-rubric/exact-deadline verification and final delivery/coverage review remain subsequent work,
**And** no future delivery component is required to execute and review this frozen-protocol evaluation increment; when execution authority/evidence is unavailable, local planning/report preparation can proceed but missing real tests remain blocked rather than fabricated.

**Traceability:** Executes the planned full-matrix and effort obligations EV-1–EV-6 (PRD SM-1–SM-6, AD-6/AR-9) after Story 4.8's pilot/freeze, with EV-7 material/provider/evidence permissions and EV-8/EV-9 honest delivery/UX handoff. Covers evaluated FR-4–FR-13/FR-19/FR-24–FR-41 correctness/source/practice behaviour and FR-1/FR-2/FR-14/FR-15/FR-17/FR-18/FR-21/FR-42–FR-46 own-PDF/session/demo/ack/provider boundaries; NFR-1–NFR-5 and SR-1–SR-4 remain binding. AR-2–AR-12/AR-19–AR-23/AR-27–AR-31 preserve immutable sources, one-call gates, numeric costs and native/one-shot contracts. Applicable UX-DR6/UX-DR8–UX-DR19/UX-DR25 are checked through existing learning/failure flows without replacing full platform/accessibility evidence or adding product features. All execution is subject to Camilla's explicit prior API-call/cost approval.

**Scope and sequencing:** Depends only on approved 4.8 and its earlier prerequisites. Execute the fixed live matrix, original-PDF manual scoring and equivalent-task comparison over the implemented app and frozen records, using existing evidence/regression tooling. This is one evaluator work increment, not a new test platform, automatic batch/call launcher, UI redesign or broad delivery audit. Actual calls/fees/retests require Camilla's approval of their concrete plan before testing and all current gates; an approved story is not execution authority. Final native/optional-Docker delivery, assignment/deadline verification and overall coverage review remain later work. Camilla must still personally choose/approve the final demo PDF before Story 1.2 implementation. Drafting reads/processes no PDF, runs no pilot/full case/task timing/app test, accesses no account/credential/real ledger and performs no provider/token/model call, purchase or publication.

**Planning approval:** Camilla approved Story 4.9 on 1 December 2026. All seven acceptance blocks and proposed scope remain unchanged. The established sequential workflow continues with delivery/handoff planning. Her prior personal API-call/cost approval prerequisite remains required and ungranted; this approval supplies no full-evaluation/timing result, model adoption, actual test or authority to call/spend.

### Story 4.10: Prepare a traceable examiner handoff with verified delivery evidence

As the project owner,
I want a reproducible local handoff with clear instructions and traceable implementation, quality, platform and usability evidence,
So that an examiner can run the permitted demo and assess what the project actually delivers and what remains unverified.

**Binding test-execution prerequisite — Camilla approves API calls and costs:** Camilla must explicitly approve the concrete test plan's API calls and costs before testing, including any additional API-backed delivery checks or retests. Planning/story approval, earlier pilot/evaluation plans or an environment key do not grant that authority. No such execution approval has been given in this planning workflow. Reuse valid existing evidence; document review cannot silently initiate provider/account/token checks or paid calls.

**Acceptance Criteria:**

**Given** the implemented project, earlier story evidence and the intended educational handoff,
**When** the delivery owner establishes the reviewable handoff scope,
**Then** the original assignment, complete marking rubric and exact deadline are verified from the actual authoritative material, with a source/version and deliverable mapping; the supporting 70% functionality/30% reflection description is not treated as verified on its own,
**And** the package identifies the exact app/source/configuration revision, intended native OS/CPU/browser/runtime versions and optional container hosts/image scope, with support claims limited to recorded evidence rather than an invented minimum or a platform label,
**And** the permitted final demo PDF was personally selected and explicitly approved by Camilla before Story 1.2 implementation; story approval, T1–T3, prototype content or synthetic fixtures cannot satisfy that prerequisite,
**And** completed, failed, blocked and unverified implementation/evaluation checks are distinguished, including the bounded T1 pilot, frozen protocol and full 12+6+6 matrix; no missing live result or material permission is replaced by saved/mock output,
**And** missing assignment/deadline/material/platform facts are recorded with owner/action and block the associated delivery/support claim, without fabricating compliance or changing approved scope/quality thresholds.

**Given** the final native package and README at the recorded revision,
**When** the documented clean-checkout prerequisites/build/start path is verified on macOS and Windows,
**Then** equivalent portable instructions supply pinned dependencies and an actual frontend build rather than assuming ignored dist files are cloned, and run one FastAPI owner serving built UI/API on host loopback/same origin without a separate Node runtime after build,
**And** API precedence/client routing, startup/health and both languages/levels work with the reviewed saved catalogue: one permitted PDF/page snapshot, four Summary variants and two sets each for Flashcards and Quiz, using the same strict source/shape/UX contracts,
**And** build/start/health/core demo require no private key, paid account, provider/token/budget request or cost-file read/initialisation/mount, including with a dummy host key; missing variants/unsupported own-PDF requests use honest existing errors/information without wrong-variant or live fallback,
**And** native setup and affected integrated flows have actual per-platform evidence; Windows effective async subprocess support/one-process-no-autoreload baseline, file/process/lock/replace behaviour and documented development restart path are not assumed from macOS or Docker success,
**And** valid earlier checks for the same relevant revision/configuration are reused; final-assembly changes or missing evidence trigger only the necessary affected checks and remediation under their owning stories, rather than repeating all tests or postponing foundational validation to this handoff,
**And** unavailable platform evidence remains unverified/blocked for that claim, with native startup still an independent supported path rather than a requirement to install Docker.

**Given** the optional Docker package of the same app and approved demo assets,
**When** its final build/start/shutdown instructions and evidence are reviewed and affected checks are performed,
**Then** one multi-stage Node/Vite-to-Python image/service runs non-root with correct exec/signal/init behaviour, publishes only host loopback and needs no extra API workers, database/cache/proxy stack or Node service,
**And** .dockerignore plus narrow COPY allowlists exclude private PDFs/extractions, secrets/.env, the entire project cost directory/lock/atomic sidecars, .git, logs and unrelated plans/caches before context transfer/build caching; Git ignore or later-layer deletion is not accepted as proof,
**And** ordinary study scratch is ephemeral without persistent study volumes, with existing graceful stop/kill/restart/parent-loss/child-reap/temp-cleanup obligations evidenced for the package; stopping a container is not described as erasing its writable layer,
**And** saved-demo operation needs no cost mount/key/account check; any later authorised live instructions mount the persistent cost DIRECTORY outside the image/writable layer, preserve numeric amounts across replacement/recreation and prohibit simultaneous native/container live owners for this project,
**And** numeric persistence checks use isolated owned amounts-only fixtures under applicable test approval, not a reset/copy of real monetary history; container/VM memory and cleanup results do not prove native parity or a hard child-RSS cap,
**And** Docker remains optional, with its verified/unverified status reported separately; no remote build service, public hosting, image publication or submission is performed as part of preparing this local handoff.

**Given** the built final app and permitted material with the existing selected UX,
**When** real-device/zoom/long-text/full-keyboard/screen-reader checks and an actual observed UJ-1 walkthrough are reviewed or completed where evidence is missing/affected,
**Then** the preferred Summary → Quiz → Flashcards order and the alternative Summary → Flashcards → Quiz order include startup/current-upload acknowledgement, truthful processing, original sources, explicit requests, wrong-answer feedback/result/review/restart, recall/source/restart and active Home/Continue,
**And** source close preserves a revealed card answer while function return preserves its position and shows the front; cancelled New session preserves state/focus and confirmation clears to ordinary empty Home without requiring a new upload or reviving late output,
**And** actual normal-text contrast ≥4.5:1, large-text/control/focus contrast ≥3:1, ≥44×44px targets, 3px visible focus, labels/order/status announcements, dialog focus containment/Escape/actual-trigger return and reduced-motion behaviour are evidenced in the built app,
**And** 320px reflow, zoom and long filenames/text preserve essential controls without page-wide horizontal scrolling; at ≤540px Quiz/cards/status follow the selected centring while Summary prose/notices and source excerpts remain left aligned, with approved logo/tokens/typography/layout retained,
**And** observed participant use and device/assistive-technology/configuration facts are recorded under permitted evidence handling, distinguished from automated synthetic/prototype inspection; no invented observation or unsupported accessibility/usability pass fills a gap,
**And** these UX checks may use approved saved content or clearly labelled owned integration fixtures, with real live/provider observations identified separately; any API-backed testing or additional cost requires Camilla's prior approval and unchanged transfer/budget gates.

**Given** security, source, capacity, lifecycle and numeric accounting evidence required by the earlier stories,
**When** the delivery owner consolidates the final acceptance record,
**Then** it links the actual relevant revision/platform checks for strict whole-shape-before-source validation, exact/NFC-whitespace original eligible references, whole-Summary/whole-item failure rules, inert content, backend-only credentials/current acknowledgement and one-request/no-fallback behaviour,
**And** the recorded resource/control evidence preserves the adopted upload/page/original-text/retained-text/child-JSON bounds, separate upload/child clocks, total 120-second generation deadline, shared heavy slot/two workspaces and responsive ending/heartbeat/cleanup, without reinterpreting fixture success as semantic or real-provider quality,
**And** live-child RSS sampling every 250 ms stopping at observed 256 MiB remains a soft watchdog that may overshoot, with actual native monitoring/forced-stop/parent-loss evidence rather than peak-RSS, container or hard-memory claims,
**And** 30-minute server lease, 60-second local heartbeat, 30-second sweep/five-second release target and deletion margin within 31 minutes while the service operates include task/raw/parser/request copies; suspended browser erasure/provider deletion is never promised,
**And** durable amounts-only cost state/reservations/unknown holds survive session/restart/container recreation, all billed failed/stale/ended attempts remain accounted for, and no credentials, study identities/content or ordinary history enter the ledger/logs/build context,
**And** missing/failed evidence returns to the existing owning story/defect for correction and affected retest, keeping the associated readiness claim blocked; this consolidation neither defers earlier security/source/UX requirements nor waives them because a demo or numeric score passes.

**Given** the verified facts, permitted evidence and remaining limitations,
**When** the final README and educational reflection/evidence index are prepared,
**Then** README explains actual stack/parser/model rationale, pinned prerequisites and native/optional-Docker build/start/stop, key-free saved playback, expected limitations/errors/manual recovery, source-location-versus-support and temporary-session/cleanup behaviour in clear contributor/examiner language,
**And** separately gated live/cost setup and reconciliation remain operator instructions outside learning UI, with credential-free placeholders only in .env.example where applicable, no student key form/mode switch/financial dashboard and no unsupported retention/training/deletion/support claim,
**And** model/provider capability/terms/rates/context/output/account-charge statements are limited to verified selected configuration/evidence, preserving US$5 project usage, max_tokens=8192, conditional US$0.35 and unknown-hold/no-reset rules without claiming an all-in fee/tax cap or automatic model adoption,
**And** the reflection index retains permitted AI/prompt/decision/code-quality/test/UX evidence, challenges/solutions, first defects/corrections/retests and actual quality/time findings, separating plans, fixtures, observed use and real live results,
**And** private T1–T3, ordinary study content, credentials, numeric cost files and restricted evidence are excluded from the reviewable source/package except separately permitted deliberate demo/evaluation material with owner/allowed-use/access/review-deletion conditions,
**And** instructions are checked against the final package and evidence links resolve; unresolved assignment/deadline/platform/live/evidence facts are visible, not rewritten as completed work or a learning-benefit claim.

**Given** the final local handoff and its evidence index,
**When** the owner reviews implementation coverage and examiner readiness,
**Then** all 42 active FRs, five NFRs and applicable AR/SR/EV/UX obligations map to their owning implementation stories and concrete automated/manual/observed evidence or an explicit failed/blocked/unverified item, preserving source IDs/wording and retired-requirement exclusions,
**And** the review distinguishes a runnable approved key-free demo, optional packaging, actual native/accessibility/cleanup proof and the separately approved live evaluation, without a single broad pass hiding an unmet capability or quality case,
**And** readiness cannot be reported complete while mandatory implementation, material approval, native evidence, live rubric/known-defect retests or required API/cost permission remains missing; each unresolved item retains a concrete owner/action and truthful claim boundary,
**And** already valid checks are reused and affected fixes/retests are traceable; the handoff introduces no new product features, general hardening phase, test framework, infrastructure or relaxed quality rubric,
**And** the outcome is a concrete local reviewable package/status report, not automatic submission, push, publication, hosting or permission to incur costs; any such future action follows its applicable user authority,
**And** this implementation/evidence handoff is distinct from BMAD's later planning-document coverage/final-validation step, which is not marked complete merely by proposing or approving this story.

**Traceability:** Consolidates EV-8 educational delivery and EV-9 actual-device/accessibility/observed UJ-1 evidence with EV-1–EV-7 quality/permissions/first-output records, without replacing their earlier owners or execution. Directly verifies delivery AR-24–AR-28/AR-31 (AD-15/AD-16), preserves AR-1–AR-23/AR-29–AR-30 through existing evidence and applies NFR-1–NFR-5/SR-1–SR-4. FR-42 key-free examiner readiness, FR-44–FR-46 disclosure/ack/provider claims and FR-1–FR-41/FR-43 applicable source/session/practice/input behaviour remain traceable using only active inventory IDs. UX-DR1–UX-DR25 govern unchanged identity, responsive/focus/status/error/source/practice/observed-use acceptance. Full FR/NFR/AR/SR/EV/UX mapping here is an implementation evidence obligation, not a claim that planning or actual verification is already complete.

**Scope and sequencing:** Depends only on approved 3.3/4.9 and their earlier prerequisites. Reconcile existing evidence for the final revision, verify final README/package assembly and only affected/missing platform/UX/lifecycle checks, then prepare the local examiner/reflection handoff and truthful readiness report. Existing stories retain responsibility for their implementation/verification; defects are corrected there with affected rechecks rather than introducing a last-minute hardening epic or repeating the entire model matrix without cause. All API-backed testing/costs require Camilla's concrete prior approval; final-PDF selection before 1.2 and native startup with optional Docker stay binding. This increment needs no future delivery component. Drafting performs no assignment/deadline verification, code/build/start/platform/accessibility/observed-user test, PDF/account/credential/ledger access, model/provider/token call, purchase, publication or submission.

**Planning approval:** Camilla approved Story 4.10 on 1 December 2026 with all seven acceptance blocks and proposed scope unchanged. This completes approval of the ten Epic 4 story plans. It creates no ready package, implementation/test/evaluation/support evidence, selected final demo PDF, permission for test API calls/costs or submission authority.

### Epic 4 planning review and authorised final-menu handoff

**Ten approved stories:** 4.1 supervised extraction; 4.2 registered bounded upload/status; 4.3 reliable retained text/source eligibility/SourceReady; 4.4 durable numeric costs; 4.5 complete-request eligibility; 4.6 single bounded generation/validation/publication/settlement; 4.7 browser one-shot/full learning journey; 4.8 bounded T1 pilot and protocol freeze; 4.9 full live matrix/effort comparison; 4.10 traceable examiner delivery. Each has seven approved Given/When/Then blocks and only earlier declared prerequisites. Internal worker, transport, accounting and request-plan harnesses provide independently testable increments before browser composition; later components are not prerequisites for those harnesses.

**Primary FR review:** All nine Epic 4 primary requirements are assigned: FR-1/FR-43 to 4.1/4.2/4.7; FR-2 to 4.3/4.5–4.7; FR-38/FR-40/FR-41 to 4.3/4.5–4.7 with original-PDF evaluation in 4.8/4.9; FR-39 to 4.2/4.6/4.7; FR-45/FR-46 to 4.5/4.6/4.7, with verification/evidence gates in 4.8–4.10. The full tables below also map inherited learning/source/session requirements to their earlier owning stories and live extensions.

**Cross-cutting review:** Security, original-source reliability, temporary state, numeric capacity/cost controls and UX are required where introduced, with owned failure/boundary checks in 4.1–4.7. The full evaluation retains the separate bounded T1 pilot, post-pilot freeze, 12 Summary/six card/six Quiz cases, five-core/ten-eligible coverage rubric, per-case correctness/support/same-item joint 9/10-or-all thresholds and every-location checks. The same source/content rubric applies separately to saved playback. Final delivery reuses relevant evidence and verifies only missing/affected facts; it does not defer earlier implementation/validation or replace it with a final hardening phase.

**Approval and remaining gates:** Camilla's approval of all ten stories completes Epic 4 decomposition for planning. No next epic remains. The workflow presented its required A/P/C menu; Camilla selected C to enter Step 4 on 1 December 2026. The validation record below reports its passed checks and the separate terminal C completion menu. Personal final-demo-PDF selection before 1.2 and personal approval of concrete test API calls/costs before testing remain required and ungranted. Actual implementation, verified pins/contracts, permitted assets, provider/account/context/charge checks, pilot/protocol/full results and native/Docker/UX/delivery evidence remain execution work.

## Consolidated Step 3 coverage review

Reviewed on 1 December 2026 after approval of Story 4.10. This is **requirement-to-story planning coverage**, not passed software tests, factual/provider verification, implementation readiness or Step 4 final validation. The unchanged inventory above remains the wording/ID authority; the following summaries identify where its obligations are carried into acceptance criteria.

| Epic | Approved stories | Primary FRs | Planning outcome |
| --- | --- | --- | --- |
| 1 — Saved Summary/source/session | 1.1–1.6 (6) | 14 | Native key-free Summary increment; optional Docker; no live prerequisite. |
| 2 — Quiz | 2.1–2.3 (3) | 12 | Reviewed saved Quiz, explicit answers, result/review/same-set restart. |
| 3 — Cards/full saved demo | 3.1–3.3 (3) | 7 | Reviewed cards and complete key-free 4+2+2 saved journey. |
| 4 — Own PDF/live/evaluation/handoff | 4.1–4.10 (10) | 9 | Bounded preparation/generation, gated evaluation and traceable handoff. |
| Total | 22 | 42 | All active FRs have concrete story owners; implementation remains separate. |

### Active FR to approved story coverage

Saved-content reviews/integration in 1.2/2.1/3.1/3.3 and live evaluation in 4.8/4.9 apply to the corresponding behaviours below. Story 4.10 consolidates implementation evidence without taking ownership away from the introducing stories.

| Active FR | Approved implementation/integration owners | Planned acceptance obligation |
| --- | --- | --- |
| FR-1 | 4.1, 4.2, 4.3, 4.7 | Bounded PDF receipt, detected invalid/unusable input and applicable recovery. |
| FR-2 | 4.3, 4.5, 4.6, 4.7 | Reuse accepted immutable extraction for all functions without another upload. |
| FR-3 | 2.2, 2.3, 3.2, 3.3, 4.7 | Preserve accepted content, Quiz draft/locked answers and card position across views. |
| FR-4 | 1.2, 1.3, 1.4, 2.1, 3.1, 4.5, 4.7 | Fixed nb/en study language, independent of original excerpt language. |
| FR-5 | 1.2, 1.3, 1.4, 4.5, 4.7 | One selected Brief/Detailed Summary; no level variants for cards/Quiz. |
| FR-6 | 1.2, 1.4, 4.5, 4.6, 4.7 | Structured selected-level Summary, accepted wholly before inert rendering. |
| FR-7 | 3.1, 3.2, 4.7 | One front/back card; recall first and newly shown cards on front. |
| FR-8 | 2.1, 2.2, 4.5, 4.6, 4.7 | Normally ten questions, four options and one unambiguous correct key. |
| FR-9 | 2.1, 2.2, 4.5, 4.7 | Confirmed wrong answer reveals correct option, explanation and sources. |
| FR-10 | 2.3, 4.7 | Actual C/N, 100×C/N and wrong-question list; no empty scoring. |
| FR-11 | 1.2, 1.5, 2.2, 3.2, 4.6, 4.7 | App filename, 1-based physical page and original-language excerpt. |
| FR-12 | 1.5, 2.2, 3.2, 4.7 | Highlighted excerpt sidepanel preserving place/progress/revealed card back. |
| FR-13 | 2.2, 2.3, 4.7 | Same Quiz position, draft and prior locked answers on return/source close. |
| FR-14 | 1.3, 1.4, 4.2, 4.7 | One document and fixed language/detail per session. |
| FR-15 | 1.3, 1.4, 2.2, 3.2, 4.7 | Shared Cancel/confirm New session; synchronous clear; original file untouched. |
| FR-17 | 1.3, 1.4, 1.6, 4.7 | Visible temporary-session explanation and no reload/close recovery. |
| FR-18 | 1.3, 1.4, 2.2, 3.2, 4.2, 4.6, 4.7 | Current session/attempt checks reject stale, ended and cross-session results. |
| FR-19 | 2.2, 2.3, 4.7 | Summary navigation opens the existing Quiz, without a separate question mode. |
| FR-21 | 1.3, 1.4, 4.7 | Changed file/language/detail requires confirmed ending and fresh startup. |
| FR-24 | 2.2, 4.7 | Selection alone gives no feedback; explicit Confirm locks the answer. |
| FR-25 | 2.2, 4.7 | Next after feedback, actual progress and immutable earlier-answer review. |
| FR-26 | 2.3, 4.7 | Completed question/answer/explanation/source review without score mutation. |
| FR-27 | 2.3, 4.7 | Restart same Quiz, clear only practice state and make no generation call. |
| FR-28 | 2.1, 2.2, 4.5, 4.6 | Fewer supported questions with notice; no padding/repetition/refill. |
| FR-29 | 2.1, 4.5, 4.9 | Source-supported factual/understanding/application mix without fixed quotas. |
| FR-30 | 3.1, 3.2, 4.5, 4.6 | Normally ten central varied cards, fewer with notice and grounded cited answers. |
| FR-31 | 3.2, 4.7 | Forward/back/actual count; function return keeps position and shows front. |
| FR-32 | 3.2, 4.7 | Answer and source controls only on the revealed back. |
| FR-33 | 3.2, 4.7 | Same-set restart at first front, without generation/mastery/history. |
| FR-34 | 1.2, 1.5, 2.1, 3.1, 4.3, 4.6, 4.9 | Exact location is distinct from human factual/semantic support. |
| FR-35 | 1.2, 1.5, 2.1, 3.1, 4.5, 4.6 | Original supporting wording and separate inspectable contributing passages. |
| FR-36 | 1.2, 1.3, 1.4, 4.6, 4.7 | Any invalid Summary reference withholds the entire new result; manual retry only. |
| FR-37 | 2.1, 2.2, 3.1, 3.2, 4.6, 4.7 | Strict shape first; any bad item reference removes whole item; subset or zero failure. |
| FR-38 | 4.1, 4.3, 4.5, 4.6, 4.7 | Generate only from reliable eligible text/simple interpretable content, no reconstruction. |
| FR-39 | 4.2, 4.6, 4.7 | Actual checking/extracting/generating status, with indicator ending on outcome. |
| FR-40 | 4.3, 4.6, 4.7, 4.9 | Useful reliable text continues with evidence-based omission class/page notices. |
| FR-41 | 4.3, 4.7, 4.9 | Stop for insufficient/unisolatable unreliable retained text, not generic graphics/warnings. |
| FR-42 | 1.1, 1.2, 1.6, 2.1, 3.1, 3.3, 4.10 | Labelled one-PDF, four Summary/two card/two Quiz saved demo without keys/accounts. |
| FR-43 | 4.1, 4.2, 4.7 | Password-required PDF rejected before generation; no unlocking workflow. |
| FR-44 | 1.4, 4.5, 4.7 | Visible external-processing/material-restriction information before generation. |
| FR-45 | 1.3, 4.2, 4.5, 4.6, 4.7 | Active acknowledgement per accepted upload before any content transfer/check. |
| FR-46 | 4.5, 4.6, 4.8, 4.9, 4.10 | Verify selected provider/account claims and settings; local cleanup is not provider deletion. |

All 42 source FR IDs appear once in this coverage table. Retired FR-16/FR-20/FR-22/FR-23 remain excluded. The primary epic map remains exactly 14/12/7/9; additional owners show reuse/live extensions, not reassignment or scope expansion.

### Security and working-data coverage

| NFR | Approved owners | Required boundary throughout development |
| --- | --- | --- |
| NFR-1 | 1.1–1.3, 2.1, 3.1, 4.1, 4.5, 4.6 | App-owned contracts/configuration; PDF/model data never controls tools, identities or actions. |
| NFR-2 | 1.4, 1.5, 2.2, 2.3, 3.2, 4.7 | Inert typed display of filenames/content/excerpts, without remote loads or executable markup. |
| NFR-3 | 1.2, 2.1, 3.1, 4.1–4.6 | Strict complete shape before sources; canonical candidate/accepted/API/IPC/numeric contracts. |
| NFR-4 | 1.1, 1.6, 4.1, 4.4, 4.5, 4.6 | Keys stay backend-only; child/browser/content/errors/build context exclude credentials. |
| NFR-5 | 1.3, 1.4, 1.6, 3.3, 4.1–4.4, 4.6–4.10 | Temporary study state/copies, bounded cleanup, no content logs/history; permitted evidence separate. |

These requirements are built and checked in the owning increments, preserved through practice/live integration, and consolidated in 4.10. A passing quality score or final handoff cannot waive an earlier security/source/lifecycle failure.

### Architecture coverage

| AR | Approved owners | Planned obligation |
| --- | --- | --- |
| AR-1 | 1.1, 1.3, 1.4, 4.1, 4.4–4.7 | One state owner/controller, pure contracts, service composition and data-only adapters. |
| AR-2 | 1.2, 1.3, 4.1–4.3, 4.7 | Extract once, immutable original/retained scopes and temporary browser/backend copies. |
| AR-3 | 1.3, 1.4, 4.2, 4.6, 4.7 | Immediate invalidation/client clear, idempotent ending and no workspace revival. |
| AR-4 | 1.3, 2.2, 3.2, 4.6, 4.7 | Attempt relevance survives navigation; stale results cannot publish but incurred cost settles. |
| AR-5 | 4.1, 4.3, 4.8, 4.9 | Provisional parser and observable reliable/insufficient/unreliable text criteria. |
| AR-6 | 1.2, 4.3, 4.5, 4.7 | Preserve physical slots, exclude unsafe scope and disclose only known omissions. |
| AR-7 | 1.2, 1.5, 2.1, 3.1, 4.3, 4.6 | Exact then NFC/whitespace match, original highlight resolution and eligible spans. |
| AR-8 | 4.5, 4.6, 4.7 | Fixed HTTPX/OpenRouter route, one explicit request, no retries/fallback/tools/repair. |
| AR-9 | 4.5, 4.8, 4.9 | Provisional candidate verified and evaluated under unchanged full-case requirements. |
| AR-10 | 4.5, 4.6 | Whole retained original text/markers each attempt; complete context/cost proof, no truncation. |
| AR-11 | 4.1–4.3, 4.5–4.7 | Inclusive input bounds, busy/no queue and one total 120-second generation deadline. |
| AR-12 | 4.4–4.6, 4.8, 4.9 | US$5/8192/verified rates and lifetime/no-reset semantics, no automatic enlargement. |
| AR-13 | 1.3, 1.4, 4.2, 4.6, 4.7 | Server lease/contact authority, 60-second local heartbeat and wake/expiry checks. |
| AR-14 | 1.3, 1.6, 4.1–4.3, 4.6, 4.7 | Sweep/release/orphan-copy deadlines including task/raw/parser copies. |
| AR-15 | 4.1, 4.2 | Fresh async extraction-only child, minimal environment and bounded validated IPC. |
| AR-16 | 4.1, 4.2, 4.10 | Native terminate/reap/parent-loss/leftover cleanup, no killed-child-finally dependence. |
| AR-17 | 1.3, 4.1, 4.2, 4.6, 4.7 | Atomic one shared slot/two workspaces, separate clocks and responsive control paths. |
| AR-18 | 4.1, 4.2, 4.3, 4.10 | Original/IPC bounds and live sampled soft-RSS watchdog with honest platform evidence. |
| AR-19 | 1.2, 1.5, 2.1, 2.2, 3.1, 3.2, 4.6, 4.7 | Typed inert results with complete backend-verified attached original sources. |
| AR-20 | 1.2, 2.1, 3.1, 4.6, 4.7 | Whole shape first, Summary rejection/whole-item filtering, atomic current acceptance. |
| AR-21 | 1.5, 2.2, 2.3, 3.2, 4.7 | Practice/source/restart from memory, correct card visibility and actual score. |
| AR-22 | 1.6, 4.4, 4.6, 4.10 | Parent-only durable amounts/version ledger, excluded directory/sidecars, no study history. |
| AR-23 | 4.4, 4.5, 4.6, 4.9 | Durable bound before transfer, actual charges/unknown holds and verified numeric reconciliation. |
| AR-24 | 1.1, 1.6, 3.3, 4.10 | Native one-process loopback/same-origin build/start with portable instructions. |
| AR-25 | 1.6, 3.3, 4.10 | Optional non-root multi-stage image with pre-transfer context exclusions and bounded shutdown. |
| AR-26 | 1.6, 4.1, 4.2, 4.4, 4.10 | Ephemeral study scratch; authorised live persistent cost directory; one live owner. |
| AR-27 | 1.1–1.6, 2.1, 3.1, 3.3, 4.7, 4.10 | Default matching labelled key-free playback, no host-key activation or mode/key UI. |
| AR-28 | 1.1, 1.6, 3.3, 4.1, 4.2, 4.4, 4.10 | Actual native macOS/Windows and optional-container evidence under verified pins. |
| AR-29 | 4.2, 4.3, 4.6, 4.7 | Register before bytes, parent-owned preparation, guarded SourceReady and browser continuation. |
| AR-30 | 4.2, 4.3, 4.6, 4.7 | Pre-body timeout, retained capacity, once-only continuation and manual recovery after busy. |
| AR-31 | 1.1–1.3, 1.6, 2.1, 3.1, 4.1–4.7 | Owned compatible pins and canonical pure API/model/result/IPC/types before consumers. |

### Shared rules and evaluation coverage

| Rule | Approved owners | Planned obligation |
| --- | --- | --- |
| SR-1 | 1.3, 1.4, 2.2, 3.2, 4.7 | Cancel preserves; confirm clears; fresh startup/ack; original file untouched. |
| SR-2 | 1.4, 2.2, 3.2, 4.3, 4.5–4.7 | Safe detected failure/setup guidance preserving accepted work, no fabricated success. |
| SR-3 | 1.4, 2.2, 2.3, 3.2, 4.6, 4.7 | Manual retry only; no generation from practice/navigation; actual count and score. |
| SR-4 | 1.3, 1.4, 2.3, 3.2, 4.3, 4.5, 4.7 | Fixed temporary English-UI scope, without excluded features/history/OCR/gamification. |
| EV-1 | 4.8, 4.9 | Pilot separate from full 12+6+6 cases; expected outcomes fixed and stopped cases disclosed. |
| EV-2 | 1.2, 4.8, 4.9 | Original-native-text five/ten points, five-plus-three Detailed rule and pre-scoring freeze. |
| EV-3 | 1.2, 2.1, 3.1, 3.3, 4.8, 4.9 | All Summary facts, per-case correctness/support/joint 9/10-or-all and every location. |
| EV-4 | 2.2, 2.3, 3.2, 3.3, 4.1–4.3, 4.6–4.9 | Functional/failure regression; demo/live separate; fix known defects despite numeric passes. |
| EV-5 | 4.8, 4.9 | Freeze equivalent tasks/target then measure total effort, corrections and order/familiarity limits. |
| EV-6 | 1.2, 2.1, 3.1, 3.3, 4.8–4.10 | Permitted first outputs/defects/revisions/retests; same demo/live source rubric. |
| EV-7 | 1.2, 3.3, 4.5, 4.8–4.10 | Distinct material uses, actual provider/account facts and controlled evidence ownership. |
| EV-8 | 1.1, 1.6, 3.3, 4.8–4.10 | README/rationale/reflection/evidence, original assignment/rubric/exact deadline before claims. |
| EV-9 | 3.3, 4.7, 4.10 | Built-app devices/zoom/keyboard/screen reader and actual observed UJ-1, not prototype inference. |

### UX coverage

| UX requirement | Approved owners | Planned implementation/verification |
| --- | --- | --- |
| UX-DR1 | 1.1, 1.4, 2.2, 2.3, 3.2, 4.7 | Selected semantic colour/function/focus tokens, preserved across live integration. |
| UX-DR2 | 1.1, 1.4, 4.7 | Existing logo, PDF/cloud/arrow illustration and responsive Home composition. |
| UX-DR3 | 1.1, 1.4, 4.7 | Approved font fallback/headline/body and Summary 17px/1.8/68ch rhythm. |
| UX-DR4 | 1.4, 2.2, 2.3, 3.2, 4.7 | Selected spacing/radii/surfaces and unchanged active Home actions. |
| UX-DR5 | 1.1, 1.4, 2.2, 3.2, 4.7 | Wrapping navigation, session gating and no generation from navigation. |
| UX-DR6 | 1.4, 4.7 | Labelled empty Home choices, visible restrictions and unchecked current-upload acknowledgement. |
| UX-DR7 | 1.4, 2.3, 3.2, 4.7 | Locked active Home, selected buttons and Continue to last view with focus/progress. |
| UX-DR8 | 1.2, 1.4, 1.5, 2.2, 4.7 | Selected-level reading, original sources, preserved place and existing Quiz route. |
| UX-DR9 | 3.1, 3.2, 4.7 | Card recall/front/back/count/navigation/end/restart and source-close distinction. |
| UX-DR10 | 2.1, 2.2, 4.7 | Four options, selection/Confirm/locked feedback and source-backed wrong answers. |
| UX-DR11 | 2.3, 4.7 | Actual C/N/result/wrong-list/review and same-set restart with no empty score. |
| UX-DR12 | 1.5, 2.2, 3.2, 4.7 | Original excerpt sidepanel, separate passages, highlight and preserved state/focus. |
| UX-DR13 | 1.3, 1.4, 2.2, 3.2, 4.7 | Shared confirmation, Cancel preservation and immediate clear to optional stopping point. |
| UX-DR14 | 1.4, 2.2, 3.2, 4.2, 4.6, 4.7 | Honest saved versus actual processing, announced status and finite outcomes. |
| UX-DR15 | 4.1, 4.2, 4.3, 4.7 | Detected PDF/text errors with useful manual recovery, no guessed scan/OCR/unlocking. |
| UX-DR16 | 1.4, 2.2, 3.2, 4.5–4.7 | Existing generation/setup errors, ready-material access and no automatic retries. |
| UX-DR17 | 2.2, 3.2, 4.3, 4.6, 4.7 | Distinct nonblocking observed omissions/reduced counts versus invalid/zero failure. |
| UX-DR18 | 1.1, 1.4, 1.6, 3.3, 4.7, 4.10 | Labelled matching key-free demo without mode/key form or silent substitution. |
| UX-DR19 | 1.4, 1.5, 2.2, 2.3, 3.2, 4.7, 4.10 | Concise English UI, fixed study language, original excerpts and supported claims only. |
| UX-DR20 | 1.1, 1.4, 1.5, 2.2, 2.3, 3.2, 4.7, 4.10 | Native labels/order, keyboard, visible 3px focus and ≥44×44px targets. |
| UX-DR21 | 1.4, 1.5, 2.2, 3.2, 4.7, 4.10 | Source/session focus containment, Escape and actual-trigger/destination focus. |
| UX-DR22 | 1.4, 1.5, 2.2, 2.3, 3.2, 3.3, 4.7, 4.10 | Status/reading announcements, non-colour cues and actual rendered contrast. |
| UX-DR23 | 1.4, 1.5, 2.2, 2.3, 3.2, 4.7, 4.10 | 320px reflow/zoom/long text, ≤540px alignment and left-aligned sources/Summary. |
| UX-DR24 | 1.4, 1.5, 2.2, 2.3, 3.2, 4.7, 4.10 | Existing 200ms canvas transition/reduced motion, no new animation/visual direction. |
| UX-DR25 | 3.3, 4.7, 4.10 | Complete preferred/alternative UJ-1, observed use and actual accessibility/device evidence. |

### Dependency, scope and template review

- The declared graph contains 22 existing story nodes; every dependency is earlier in the approved order and no cycle/future dependency exists. Typed contracts and bootstrap pins precede their consumers. Internal harness scopes in Epic 4 explicitly do not require future browser/provider services to test their increment.
- Every story retains its approved user story, acceptance blocks, traceability and scope. There are 145 Given/When/Then blocks: 37 in Epic 1, 19 in Epic 2, 19 in Epic 3 and 70 in Epic 4. Stories reuse the existing state/contract/validator/view foundations rather than creating a broad parallel subsystem; final handoff consolidates earlier evidence.
- The template's Overview, Requirements Inventory (FR/NFR/additional/UX), FR Coverage Map, Epic List and ordered Epic/Story sections are present. Source IDs/full FR/NFR wording and approved epic goals remain unchanged; no placeholders or extra product epic were introduced. Review/coverage sections explain decisions without changing the approved acceptance criteria.
- Numeric limits, original-versus-retained text, soft RSS, no-reset numeric costs, selected model/parser provisional status, complete-request gates and unchanged full evaluation rubric remain binding. No current endpoint/pricing/account/platform success is inferred from this document check.

### Retained execution prerequisites

Camilla still must personally choose and explicitly approve the final shareable demo PDF before Story 1.2 implementation. No arbitrary document, T1–T3, prototype or synthetic fixture is approved final demo material. Camilla also must approve the concrete test plan's API calls and costs before testing; planning/story approval grants no such authority. No pilot/full evaluation, frozen protocol, real ledger or permitted account/charge/terms proof has been produced here.

Implementation owners must still verify compatible exact pins and canonical contracts before dependent code, build/review permitted saved assets, prove native macOS/Windows and optional-Docker behaviour, and produce actual lifecycle/security/source/accessibility/observed-use/evaluation/delivery evidence under the stated gates. Native startup remains available and Docker optional; Epic 3 remains entirely key-free saved playback and real PDF/AI starts in Epic 4.

## Step 3 review menu

All stories were approved and the Step 3 content/coverage review completed. Camilla selected C on 1 December 2026, authorising entry to Step 4. The previous menu is retained as a transition record, not a pending selection. This was not implementation or API/cost execution approval.

**Step 3 menu (consumed):** [A] Advanced Elicitation · [P] Party Mode · [C] Continue to final validation

## Step 4 final validation record

**Date and authority:** 1 December 2026. Camilla's C selection entered this step after all stories were approved. This review applies the six ordered checks in the local workflow to the complete existing plan; it creates no new story, acceptance requirement, runtime choice or execution permission.

| Validation area | Result | Evidence and disposition |
| --- | --- | --- |
| 1. FR coverage | Pass | Each of the 42 active PRD FRs has a concrete approved acceptance owner in the consolidated table and story traceability. Original FR/NFR wording and the 14/12/7/9 epic map are unchanged. The five NFRs, 31 ARs, four SRs, nine EVs and 25 UX-DRs also have explicit approved owners. |
| 2. Architecture implementation | Pass | Story 1.1 is the first required official Vite react-ts/FastAPI starter/setup increment: clean checkout, prerequisite/pin/lock verification, install/build/development/demo instructions, proxy/origin and native shell. Its already approved user-outcome title is retained; it carries the workflow's generic Set up initial project from starter template role. Pure schemas are introduced with consumers (Summary 1.2, session 1.3, Quiz 2.1, cards 3.1, worker IPC 4.1); numeric storage appears in 4.4. No upfront database/all-entity setup is introduced. |
| 3. Story quality | Pass | All 22 stories have a user outcome, explicit scope/traceability and 145 complete unchanged Given/When/Then blocks (37/19/19/70). Each increment uses prior foundations and has its own verification scope. Internal Epic 4 harnesses need no future browser/provider component; evaluation uses the existing app/protocol. |
| 4. Epic structure and shared-file churn | Pass | The four checkpoints deliver Summary/source/session, Quiz, cards/full saved demo and own-PDF/live outcomes. Shared contracts/controller/source validators are reused deliberately; learning feedback, bounded story context and the separate live-resource/cost risk justify the split. Packaging evolves with the same app. No separate technical-layer epic, redundant state owner or unmotivated consolidation is required. |
| 5. Dependencies and independence | Pass | Every declared dependency resolves to an earlier story in the 22-node graph, so there is no cycle or forward dependency. Epic 2 works without Epic 3; Epic 3 uses earlier outputs without any Epic 4 service. Epic 4 composes the completed learning flow; 4.1–4.6 can verify their stated internal increments before 4.7 browser integration. |
| 6. Document completion and save | Pass | Template sections, ordered epic/story numbers, source IDs, existing links, status, whitespace and absence of placeholders are verified. All 22 review snapshots match canonical acceptance blocks. The plan was saved with finalValidation passed pending the terminal menu; Camilla subsequently selected C and completion is recorded below. |

**Development-readiness boundary:** The specification is ready for ordered development planning under its existing explicit gates. Compatible supported pins/locks and canonical contract details must be verified by their owning bootstrap/feature story before consumers; they are not falsely supplied as completed runtime work. Camilla must personally choose/approve the final shareable demo PDF before 1.2 implementation and approve the concrete test plan's API calls/costs before testing. Neither the earlier story approvals nor either workflow C selection grants these permissions. Actual provider/account/context/charge proof, a bounded T1 pilot followed by frozen criteria and the full 12+6+6 evaluation, and native/Docker/security/source/UX evidence remain execution obligations.

**Preserved choices:** Epic 3 is a complete key-free pre-saved demonstration, with actual runtime PDF/AI in Epic 4. Native macOS/Windows startup remains independent of optional Docker. Original-versus-retained source eligibility, strict whole-shape-before-source acceptance, per-case correctness/support/joint thresholds, all-location checks, temporary session cleanup and no-reset content-free costs remain unchanged. This validation does not finalise the provisional parser/model, assert current prices/terms/availability or waive any security/source/UX check.

**Outcome:** No uncovered requirement, missing declared dependency, required story-scope change or acceptance-criteria amendment was found. No implementation, app/platform/model test, PDF processing, account/key/real-ledger access, provider/token call, purchase, publication or submission occurred. Validation passed; Camilla subsequently selected the separate terminal C to complete the workflow as recorded below.

## Final completion selection

**Consumed menu:** All validations complete! [C] Complete Workflow

Camilla selected C on 1 December 2026. All four workflow steps are now complete. The required bmad-help handoff follows; no further completion confirmation is needed, and this choice grants no implementation, API-call/cost, publication or submission authority.

## Post-completion help handoff

The required bmad-help handoff was performed on 1 December 2026 using the installed catalog, merged project configuration and explicit artifact completion markers. PRD, DESIGN, EXPERIENCE and Architecture are final; this epic/story plan is complete. The configured docs knowledge directory does not exist, and no sprint-status artifact or implementation-artifacts directory was found; no project knowledge or implementation completion is inferred from that absence.

**Next required catalog step:** [SP] **Sprint Planning** — `bmad-sprint-planning`. It checks whether planning is sufficiently complete for implementation (PASS/CONCERNS/FAIL), then creates the sprint status file followed by implementation agents. Recommend invoking it in a fresh context with this plan and its existing PRD/UX/Architecture inputs. This recommendation does not start that workflow, create sprint state or authorise implementation/testing.

The on-complete customization resolver returned an empty workflow.on_complete value; there is no additional completion instruction.

No further completion menu remains. Questions or clarifications about the approved epics/stories can be addressed before the next step. Personal final-PDF selection before 1.2 and prior test API-call/cost approval remain unchanged execution prerequisites.
