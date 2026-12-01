---
epic: 1
story: "1.3"
status: approved-for-planning
dependsOn: ["1.1", "1.2"]
updated: 2026-11-28
---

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

**Review status:** Approved by Camilla on 28 November 2026 with all six criteria and the proposed scope. This is the review snapshot; the canonical approved story is in [epics.md](../epics.md#story-13-keep-a-demo-study-session-isolated-temporary-and-safe-to-end). This does not implement the service, verify app behaviour or approve a final demo PDF.
