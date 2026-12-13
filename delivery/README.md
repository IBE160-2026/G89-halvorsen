# Local examiner handoff — incomplete readiness

Update 13 December 2026: manual PDF error corrections changed three application files. Portable current identity is the per-file SHA-256 map in identity.json, relative to reachable source base commit `fd7e33f10729e3ce580cc4bba31628181bc230cd`, plus today's rebuilt index/assets. `local_source_tree` is only a locally captured diagnostic Git tree; it may be absent from a clone and is not required to verify the recorded file hashes. The 12 December reuse statements below are historical and superseded for changed inputs. Current outcomes and remaining unknowns are in the [Epic 4 manual review](../.logs/camilla-halvorsen/952-2026-12-12-17-35-00-epic-4-manuell-gjennomgang.md). Current Docker image parity remains unverified.

Prepared 12 December 2026. Owner: Camilla Halvorsen. **Readiness: blocked-by-missing-evidence.** This independently reviewable local handoff does not close live Stories 4.8/4.9, collective manual Epic 4 review or the separate BMAD planning coverage/final-validation obligation.

Start from the repository [README](../README.md#locked-setup-and-native-demonstration). Install the exact Node 26.8.2, npm 11.19.1, CPython 3.14.7 and uv 0.12.15 pins; run `uv sync --locked`, `npm --prefix frontend ci`, `npm --prefix frontend run build`, then `uv run --locked python -m backend.app.main` from the repository root. Open `http://127.0.0.1:8000`. Ctrl+C stops it; repeat the final command for a fresh temporary session. Native startup is independent of Docker. One FastAPI owner serves built UI/API at the same loopback origin; Node is a build/development dependency. An ignored `frontend/dist` is not supplied by cloning. First setup may download public dependencies.

Choose the approved demo, language/level, acknowledge the selected document and load Summary; inspect sources, then explicitly load Quiz/Flashcards in either order. Confirm Quiz answers, inspect wrong-answer sources/results/review, restart the same set; reveal cards before source inspection and restart. Continue studying preserves progress; Cancel New session preserves state/focus and confirmation clears to empty Home. Settings changes need a fresh session. Default native/Docker playback needs no key, cost directory or account. Missing variants/configuration require installation repair; manual retry never authorizes live operation. Never substitute another language/content or reset accounting to repair setup.

Durable unchanged package-source and planning revision: `bb5098681fc5f4674db4c1f9f8c471b9d9690b3f`. `6e3310de23e5b01369554b56c4456698ccd38b4c` is a local workflow checkpoint retained as the frozen spec baseline, not a portable execution revision. The local Story commit adds documentation/checks; [identity.json](identity.json) binds all 64 unchanged package inputs and configuration by SHA-256, so the later commit identity need not be circularly embedded here. [Verification](verification.md) records changed-input selection and historical image limitations. This manifest is not a claim of a freshly built image or untouched historical evidence.

Only `demo/assets/source.pdf` (SHA-256 `5022ba76174adabef1b7dfceaa796f27ff78179231db12ec0e2e29faa0171084`) is the personally approved derivative. [Approval and conditions](../_bmad-output/implementation-artifacts/demo-document-approval-2026-12-03.md) permit associated repository/demo/examiner use, without authorizing publication or external transfer. Thirteen approved asset files include the page snapshot, three manifests and eight variants. Camilla owns review evidence; private extracts/manuscripts/correspondence, T1–T3, credentials and all real amounts/lock/atomic files remain outside the handoff. Review permissions/identity on changes and remove redundant disposable review copies after accepted evidence is verified; preserve originals and approval. This session has read no private evidence.

Optional Docker instructions and recovery remain in the README: verify-context → build → up, then down. Only the documented macOS Apple arm64 Desktop/linux-arm64 scope has recorded observations; native Windows is unverified. The local engine and cached pinned bases were inspected; the current 64-input image remains unverified because the existing build wrapper cannot enforce this session’s zero external metadata/dependency traffic constraint. See the concrete packaging blocker and owner/action in verification. No new Docker image, device or screen-reader observation follows from this handoff. The fixed-port owner service must be preserved. No simultaneous native/container live owner is permitted. Later live cost storage must preserve the existing directory outside replacement images/layers.

[Requirements](requirements.md) inventories every original obligation/owner. [Reflection](reflection.md) separates plans, synthetic checks, saved demonstrations, owner reports and actual live outcomes. [Verification](verification.md) supplies reproducible bounded checks and gaps.

The last reported pilot result is HTTP400 INVALID_ARGUMENT. Remote schema acceptance is unverified after offline repair; actual charge is unknown and the historical US$0.35 hold remains. Last report: 2/4 pilot calls used, two remaining; this is no new authority/current allowance. All 24 full cases/36 initial attempts and SM-6 remain blocked/null. Preserve US$5 lifetime/no-reset and 8192 output; US$0.35 is conditional on verified complete bounds, never a current rate/request-fit/all-charge guarantee. Camilla/operator must reconcile Activity charges and explicitly authorize any future concrete calls/costs before a retry. No account/provider/token call is needed to inspect this handoff.

## Seven canonical acceptance blocks

Verbatim canonical blocks follow. The status and owner/action preceding each block apply to every unresolved clause; no original wording is replaced.

### Block 1 — blocked

Owner/action: Camilla: obtain actual authoritative assignment/full rubric/exact deadline and map deliverables; developer: maintain exact identities and separate evidence status.

**Given** the implemented project, earlier story evidence and the intended educational handoff,
**When** the delivery owner establishes the reviewable handoff scope,
**Then** the original assignment, complete marking rubric and exact deadline are verified from the actual authoritative material, with a source/version and deliverable mapping; the supporting 70% functionality/30% reflection description is not treated as verified on its own,
**And** the package identifies the exact app/source/configuration revision, intended native OS/CPU/browser/runtime versions and optional container hosts/image scope, with support claims limited to recorded evidence rather than an invented minimum or a platform label,
**And** the permitted final demo PDF was personally selected and explicitly approved by Camilla before Story 1.2 implementation; story approval, T1–T3, prototype content or synthetic fixtures cannot satisfy that prerequisite,
**And** completed, failed, blocked and unverified implementation/evaluation checks are distinguished, including the bounded T1 pilot, frozen protocol and full 12+6+6 matrix; no missing live result or material permission is replaced by saved/mock output,
**And** missing assignment/deadline/material/platform facts are recorded with owner/action and block the associated delivery/support claim, without fabricating compliance or changing approved scope/quality thresholds.

### Block 2 — unverified

Owner/action: Platform verifier: execute native Windows pinned setup/subprocess/locks/replace/lifecycle and record OS/CPU/browser; developer: preserve independent native startup and reuse valid macOS evidence.

**Given** the final native package and README at the recorded revision,
**When** the documented clean-checkout prerequisites/build/start path is verified on macOS and Windows,
**Then** equivalent portable instructions supply pinned dependencies and an actual frontend build rather than assuming ignored dist files are cloned, and run one FastAPI owner serving built UI/API on host loopback/same origin without a separate Node runtime after build,
**And** API precedence/client routing, startup/health and both languages/levels work with the reviewed saved catalogue: one permitted PDF/page snapshot, four Summary variants and two sets each for Flashcards and Quiz, using the same strict source/shape/UX contracts,
**And** build/start/health/core demo require no private key, paid account, provider/token/budget request or cost-file read/initialisation/mount, including with a dummy host key; missing variants/unsupported own-PDF requests use honest existing errors/information without wrong-variant or live fallback,
**And** native setup and affected integrated flows have actual per-platform evidence; Windows effective async subprocess support/one-process-no-autoreload baseline, file/process/lock/replace behaviour and documented development restart path are not assumed from macOS or Docker success,
**And** valid earlier checks for the same relevant revision/configuration are reused; final-assembly changes or missing evidence trigger only the necessary affected checks and remediation under their owning stories, rather than repeating all tests or postponing foundational validation to this handoff,
**And** unavailable platform evidence remains unverified/blocked for that claim, with native startup still an independent supported path rather than a requirement to install Docker.

### Block 3 — unverified

Owner/action: Packaging owner: reuse exact input checks; verify changed image/lifecycle inputs only, retaining optional Docker scope and no publication.

**Given** the optional Docker package of the same app and approved demo assets,
**When** its final build/start/shutdown instructions and evidence are reviewed and affected checks are performed,
**Then** one multi-stage Node/Vite-to-Python image/service runs non-root with correct exec/signal/init behaviour, publishes only host loopback and needs no extra API workers, database/cache/proxy stack or Node service,
**And** .dockerignore plus narrow COPY allowlists exclude private PDFs/extractions, secrets/.env, the entire project cost directory/lock/atomic sidecars, .git, logs and unrelated plans/caches before context transfer/build caching; Git ignore or later-layer deletion is not accepted as proof,
**And** ordinary study scratch is ephemeral without persistent study volumes, with existing graceful stop/kill/restart/parent-loss/child-reap/temp-cleanup obligations evidenced for the package; stopping a container is not described as erasing its writable layer,
**And** saved-demo operation needs no cost mount/key/account check; any later authorised live instructions mount the persistent cost DIRECTORY outside the image/writable layer, preserve numeric amounts across replacement/recreation and prohibit simultaneous native/container live owners for this project,
**And** numeric persistence checks use isolated owned amounts-only fixtures under applicable test approval, not a reset/copy of real monetary history; container/VM memory and cleanup results do not prove native parity or a hard child-RSS cap,
**And** Docker remains optional, with its verified/unverified status reported separately; no remote build service, public hosting, image publication or submission is performed as part of preparing this local handoff.

### Block 4 — unverified

Owner/action: Camilla/UX reviewer: perform permitted observed UJ-1 and actual device/zoom/keyboard/screen-reader checks on the exact built revision.

**Given** the built final app and permitted material with the existing selected UX,
**When** real-device/zoom/long-text/full-keyboard/screen-reader checks and an actual observed UJ-1 walkthrough are reviewed or completed where evidence is missing/affected,
**Then** the preferred Summary → Quiz → Flashcards order and the alternative Summary → Flashcards → Quiz order include startup/current-upload acknowledgement, truthful processing, original sources, explicit requests, wrong-answer feedback/result/review/restart, recall/source/restart and active Home/Continue,
**And** source close preserves a revealed card answer while function return preserves its position and shows the front; cancelled New session preserves state/focus and confirmation clears to ordinary empty Home without requiring a new upload or reviving late output,
**And** actual normal-text contrast ≥4.5:1, large-text/control/focus contrast ≥3:1, ≥44×44px targets, 3px visible focus, labels/order/status announcements, dialog focus containment/Escape/actual-trigger return and reduced-motion behaviour are evidenced in the built app,
**And** 320px reflow, zoom and long filenames/text preserve essential controls without page-wide horizontal scrolling; at ≤540px Quiz/cards/status follow the selected centring while Summary prose/notices and source excerpts remain left aligned, with approved logo/tokens/typography/layout retained,
**And** observed participant use and device/assistive-technology/configuration facts are recorded under permitted evidence handling, distinguished from automated synthetic/prototype inspection; no invented observation or unsupported accessibility/usability pass fills a gap,
**And** these UX checks may use approved saved content or clearly labelled owned integration fixtures, with real live/provider observations identified separately; any API-backed testing or additional cost requires Camilla's prior approval and unchanged transfer/budget gates.

### Block 5 — unverified

Owner/action: Existing story owners: close security/source/resource/cleanup and Windows evidence gaps; operator: reconcile unknown real charges without resetting holds.

**Given** security, source, capacity, lifecycle and numeric accounting evidence required by the earlier stories,
**When** the delivery owner consolidates the final acceptance record,
**Then** it links the actual relevant revision/platform checks for strict whole-shape-before-source validation, exact/NFC-whitespace original eligible references, whole-Summary/whole-item failure rules, inert content, backend-only credentials/current acknowledgement and one-request/no-fallback behaviour,
**And** the recorded resource/control evidence preserves the adopted upload/page/original-text/retained-text/child-JSON bounds, separate upload/child clocks, total 120-second generation deadline, shared heavy slot/two workspaces and responsive ending/heartbeat/cleanup, without reinterpreting fixture success as semantic or real-provider quality,
**And** live-child RSS sampling every 250 ms stopping at observed 256 MiB remains a soft watchdog that may overshoot, with actual native monitoring/forced-stop/parent-loss evidence rather than peak-RSS, container or hard-memory claims,
**And** 30-minute server lease, 60-second local heartbeat, 30-second sweep/five-second release target and deletion margin within 31 minutes while the service operates include task/raw/parser/request copies; suspended browser erasure/provider deletion is never promised,
**And** durable amounts-only cost state/reservations/unknown holds survive session/restart/container recreation, all billed failed/stale/ended attempts remain accounted for, and no credentials, study identities/content or ordinary history enter the ledger/logs/build context,
**And** missing/failed evidence returns to the existing owning story/defect for correction and affected retest, keeping the associated readiness claim blocked; this consolidation neither defers earlier security/source/UX requirements nor waives them because a demo or numeric score passes.

### Block 6 — blocked

Owner/action: Camilla: supply authoritative assignment/rubric/deadline; evaluator: complete permitted live/timing/source review; developer: retain reflection evidence and honest README.

**Given** the verified facts, permitted evidence and remaining limitations,
**When** the final README and educational reflection/evidence index are prepared,
**Then** README explains actual stack/parser/model rationale, pinned prerequisites and native/optional-Docker build/start/stop, key-free saved playback, expected limitations/errors/manual recovery, source-location-versus-support and temporary-session/cleanup behaviour in clear contributor/examiner language,
**And** separately gated live/cost setup and reconciliation remain operator instructions outside learning UI, with credential-free placeholders only in .env.example where applicable, no student key form/mode switch/financial dashboard and no unsupported retention/training/deletion/support claim,
**And** model/provider capability/terms/rates/context/output/account-charge statements are limited to verified selected configuration/evidence, preserving US$5 project usage, max_tokens=8192, conditional US$0.35 and unknown-hold/no-reset rules without claiming an all-in fee/tax cap or automatic model adoption,
**And** the reflection index retains permitted AI/prompt/decision/code-quality/test/UX evidence, challenges/solutions, first defects/corrections/retests and actual quality/time findings, separating plans, fixtures, observed use and real live results,
**And** private T1–T3, ordinary study content, credentials, numeric cost files and restricted evidence are excluded from the reviewable source/package except separately permitted deliberate demo/evaluation material with owner/allowed-use/access/review-deletion conditions,
**And** instructions are checked against the final package and evidence links resolve; unresolved assignment/deadline/platform/live/evidence facts are visible, not rewritten as completed work or a learning-benefit claim.

### Block 7 — blocked

Owner/action: Camilla + BMAD reviewer: complete collective manual Epic 4 review and later separate final validation; existing owners resolve all mandatory missing evidence before readiness can be complete.

**Given** the final local handoff and its evidence index,
**When** the owner reviews implementation coverage and examiner readiness,
**Then** all 42 active FRs, five NFRs and applicable AR/SR/EV/UX obligations map to their owning implementation stories and concrete automated/manual/observed evidence or an explicit failed/blocked/unverified item, preserving source IDs/wording and retired-requirement exclusions,
**And** the review distinguishes a runnable approved key-free demo, optional packaging, actual native/accessibility/cleanup proof and the separately approved live evaluation, without a single broad pass hiding an unmet capability or quality case,
**And** readiness cannot be reported complete while mandatory implementation, material approval, native evidence, live rubric/known-defect retests or required API/cost permission remains missing; each unresolved item retains a concrete owner/action and truthful claim boundary,
**And** already valid checks are reused and affected fixes/retests are traceable; the handoff introduces no new product features, general hardening phase, test framework, infrastructure or relaxed quality rubric,
**And** the outcome is a concrete local reviewable package/status report, not automatic submission, push, publication, hosting or permission to incur costs; any such future action follows its applicable user authority,
**And** this implementation/evidence handoff is distinct from BMAD's later planning-document coverage/final-validation step, which is not marked complete merely by proposing or approving this story.
