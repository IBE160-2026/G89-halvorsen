---
epic: 4
story: "4.10"
status: approved-for-planning
dependsOn: ["3.3", "4.9"]
testApiCostApproval: required-from-Camilla-before-testing
testApiCostApprovalGranted: false
updated: 2026-12-01
---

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

**Review status:** Approved by Camilla on 1 December 2026 with all seven acceptance blocks and proposed scope unchanged. The canonical approved story is in [epics.md](../epics.md#story-410-prepare-a-traceable-examiner-handoff-with-verified-delivery-evidence). This is planning approval only; no actual handoff/tests, final demo-PDF selection, API-call/cost execution approval or submission authority is created.
