---
epic: 4
story: "4.2"
status: approved-for-planning
dependsOn: ["1.3", "1.4", "4.1"]
updated: 2026-12-01
---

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

**Review status:** Approved by Camilla on 1 December 2026 with the seven criteria/scope unchanged. This is the review snapshot; the canonical approved story is in [epics.md](../epics.md#story-42-register-and-receive-a-bounded-pdf-upload-with-cancellable-preparation). No upload/code, PDF processing, tests or live-use/spending permission is created by this planning approval.
