---
epic: 1
story: "1.6"
status: approved-for-planning
dependsOn: ["1.1", "1.2", "1.3", "1.4", "1.5"]
updated: 2026-11-28
---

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

**Review status:** Approved by Camilla on 28 November 2026 with all six criteria and scope; Docker explicitly remains optional and normal local startup must work. This is the review snapshot; the canonical approved story is in [epics.md](../epics.md#story-16-run-the-same-key-free-summary-demonstration-with-optional-docker). No actual build, platform evidence or final PDF is approved by this story decision.
