# Epic 1 Context: Read and verify a summary in a key-free temporary session

<!-- Compiled from planning artifacts. Edit freely. Regenerate with compile-epic-context if planning docs change. -->

## Goal

Enable key-free local AI Study Buddy startup, fixed demo settings, reviewed saved Summary reading, original-source inspection and safe temporary sessions. Runtime PDF extraction/AI and the complete Quiz/Flashcards demo remain later epics.

## Stories

- Story 1.1: Run the local app without private credentials
- Story 1.2: Prepare permitted, source-checked saved summaries for the demo
- Story 1.3: Keep a demo study session isolated, temporary and safe to end
- Story 1.4: Choose fixed demo settings and read the matching saved summary
- Story 1.5: Inspect original supporting passages without losing my reading place
- Story 1.6: Run the same key-free summary demonstration with optional Docker

## Requirements & Constraints

- Fix one PDF, output language (`nb|en`) and Summary level (`brief|detailed`) per session. Language is independent of source; level affects Summary only. Load only the matching saved variant.
- Camilla must personally select/approve the shareable demo PDF before saved-asset implementation. Story/prototype approval, private T1–T3 and synthetic fixtures do not qualify. Owned fixtures remain labelled tests. Saved evidence needs permission, ownership, access and review/deletion conditions.
- Apply the live factual/source rubric independently of location checks. Resolve every factual claim; Brief covers five predefined points, Detailed those plus three additional points. Fix short-source expectations beforehand.
- Validate whole structures before publication; any invalid Summary reference withholds it entirely. Match nonempty excerpts on their 1-based physical page exactly, then NFC/collapsed whitespace only. Location is not semantic support. Publish content/sources/notices atomically; failure preserves accepted work. Retry is manual.
- Render filenames/excerpts/content inertly: no HTML/CSS/Markdown interpretation, automatic links/images, external requests or content-directed actions. Exclude credentials/private study data from browser assets, exposed failures, ordinary logs and committed assets.
- Build/start/health/saved flows require no provider/model/token/billing/budget request, key, paid account or cost-file initialization, even with a host key. Explain unsupported own-PDF/fresh-generation actions; no mode selector, credential form or silent live fallback. API-backed tests/costs require separate Camilla approval.

## Technical Decisions

- Use official Vite `react-ts` and small Python/FastAPI modular monolith. Verify supported compatible runtime/dependency pins and canonical version/lock files before consumers; image pins precede packaging. Adapt the technology reference; omit unrelated services, databases, caches, extra API workers, runtime parser and model SDK.
- One FastAPI process owns sessions; one React controller manages each tab through a typed API client. Routes delegate to services; adapters return data without mutation/publication. Pure backend-owned contracts have no I/O or bootstrap/service imports; derive frontend types before consumers and update server/client/assets together. Introduce only currently needed contracts.
- React/process memory hold study state; reload/close/restart restores nothing. Fresh opaque identities, fixed choices and per-document acknowledgement cannot cross tabs. Admit at most two reserved/active/awaiting-cleanup workspaces; no eviction/queue.
- Confirmed New session synchronously clears browser state; backend invalidates before idempotent cancellation/release. Cancel preserves everything. Late/duplicate/ended results cannot publish/recreate state. Navigation/source inspection neither supersedes valid work nor forces navigation on completion. Preserve device files, shared assets and project costs.
- Server checks the 30-minute lease before access/renewal; text-free local heartbeat runs every 60 seconds. Server work never renews itself. Use a 30-second cleanup sweep plus five-second release target, deleting orphans within 31 minutes after last accepted contact while operating. Validate uncertain wake state before reuse; suspended JavaScript has no guaranteed erasure deadline.
- Attach backend-resolved original context/highlight segments to accepted responses; source opening uses these memory records, not another source fetch. UTF-8 JSON uses camelCase; highlight segments avoid unlabelled Python/JavaScript offsets.
- Development uses Vite, explicit proxy/origin rules and one FastAPI process. Native demo serves built UI/API on loopback/same origin with verified route precedence, no Node runtime. Windows uses manual backend restart plus Vite HMR. Record macOS/Windows evidence; unavailable targets stay unverified. Optional Docker reuses locks/assets: narrow safe context, multi-stage non-root runtime, loopback publication, ephemeral scratch and verified shutdown. Initial setup may download dependencies.

## UX & Interaction Patterns

- Preserve the selected English interface and single wrapping Home / Summary / Flashcards / Quiz navigation. Home is active and learning links unavailable without a session. Saved loading must not claim actual extraction or live generation; unfinished controls must not imply working features.
- Keep the grey Home canvas `#edeef2`, white rounded surfaces, dark brand ink `#343a40`, three-layer green/gold/blue logo (`#4f9f6f` / `#e0ae26` / `#4b9bc8`) and golden upload cloud. Use Avenir Next/Avenir/Segoe UI/system sans, 16px body at 1.6; Summary is 17px/1.8, at most 68ch on `#eef5ef`.
- Empty Home has labelled choices, honest sharing/temporary-session information and active acknowledgement. Active Home shows locked settings, Continue studying and New session. Continue opens the last learning view, initially Summary. Changes require confirmed New session; no Clear.
- Source inspection shows filename, physical page and highlighted original-language excerpts, with separate contributing passages. Use a desktop white sidepanel/full-width narrow reader; preserve reading position. Source and confirmation dialogs contain focus, support Escape and restore trigger focus, except ending moves to empty Home.
- Use concise English notices, native labels, natural keyboard order, 3px focus, 44×44px targets, reduced motion and 320px reflow. Contrast: 4.5:1 normal text, 3:1 large text/control/focus. Summary/source prose stays left aligned. Verify zoom/long text/keyboard/assistive technology; prototype checks are not implementation evidence.

## Cross-Story Dependencies

Bootstrap/pins → approved saved assets/contracts/validation → session service → settings/Summary → source reader → optional Docker. Each increment works without later features. Epic 2 adds Quiz through these foundations, Epic 3 adds Flashcards/completes saved-demo acceptance, and Epic 4 adds real upload/extraction/AI/cost safeguards.
