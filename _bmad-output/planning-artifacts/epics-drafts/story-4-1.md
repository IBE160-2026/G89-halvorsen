---
epic: 4
story: "4.1"
status: approved-for-planning
dependsOn: ["1.1", "1.3", "1.6"]
updated: 2026-12-01
---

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

**Review status:** Approved by Camilla on 1 December 2026 with the seven criteria/scope unchanged. This is the review snapshot; the canonical approved story is in [epics.md](../epics.md#story-41-extract-pdf-text-in-a-supervised-bounded-and-cancellable-child-process). No parsing, worker/code/runtime pin, platform proof or live-use permission is created by this planning approval.
