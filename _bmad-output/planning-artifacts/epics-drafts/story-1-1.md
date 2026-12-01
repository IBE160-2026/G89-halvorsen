---
epic: 1
story: "1.1"
status: approved-for-planning
dependsOn: []
updated: 2026-11-28
---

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

**Review status:** Approved by Camilla on 28 November 2026. This file preserves the reviewed draft; the canonical approved story is now in [epics.md](../epics.md#story-11-run-the-local-app-without-private-credentials). No implementation, build or platform test is claimed.
