# Epic 3 Context: Practise recall with Flashcards and complete the key-free study journey

<!-- Compiled from planning artifacts. Edit freely. Regenerate with compile-epic-context if planning docs change. -->

## Goal

Complete the labelled saved-content study journey: students recall a card answer before revealing it, inspect its original supporting passages, navigate/resume correctly and restart the same accepted cards. Consolidate the Summary/Quiz/Flashcards/source/Home/New session demo and its README, delivery and acceptance evidence without private keys or paid AI access. Saved playback does not establish live PDF/model readiness, learning gains or preparation-time savings.

## Stories

- Story 3.1: Prepare reviewed saved flashcards with source-backed answers
- Story 3.2: Practise recall with front-back cards and resume the same set
- Story 3.3: Run the complete key-free study demo from README with verified evidence

## Requirements & Constraints

- One temporary session fixes one PDF, `nb|en` study language and `brief|detailed` Summary level. Detail affects Summary only. The final catalogue contains one personally selected and explicitly Camilla-approved shareable PDF, its original-page snapshot, four Summary variants, two Quiz sets and two card sets. Prior planning approval, prototypes, private T1–T3 files and synthetic fixtures confer no final-material permission.
- Normally provide ten cards covering central concepts, definitions and relationships without unnecessary repetition. Every answer must be document-grounded. A smaller nonempty set is valid with actual count and an honest limitation notice; unsupported filler and automatic refill are forbidden.
- Validate the complete strict candidate shape before checking sources. Malformed fields/types/lengths/illegal values reject the entire reply. In an otherwise valid card/Quiz set, any invalid reference removes its whole item, including when other references are valid. Accept only a nonempty subset atomically with complete original sources, actual total and evidence-based notices; zero usable items fails. No automatic repair, regeneration, retry, wrong-language/level substitution or synthetic/live fallback.
- Source matching is page-local: exact first, then only NFC plus collapsed whitespace. No translation, compatibility folding, fuzzy or punctuation/hyphen/case/number edits. Excluded fragments remain ineligible. Backend-resolved highlights refer to original text and 1-based physical pages. Separate contributing passages remain individually inspectable. Location matching is not factual support.
- Review all final cards for correctness, clarity, language, coverage/repetition, each reference and joint answer/source support against the original PDF. Freeze sampling/counting before scoring; report per-case separate and joint results, at least 9/10 or all for smaller sets, and verify every displayed location. Correct/retest known defects regardless of threshold passes. Preserve asset/schema/validator revisions and first defects/corrections/retests. Deliberately saved evidence needs owner, allowed uses/access and review/deletion conditions outside ordinary app logs.
- PDF/model text, excerpts and filenames remain inert data, never authority, executable HTML/Markdown or remote-fetch instructions. Ordinary logs/errors must exclude study content, credentials and private paths. No permanent study history, ratings, mastery, adaptive selection or extra tracking.

## Technical Decisions

- Use the adopted small React/TypeScript/Vite frontend and Python/FastAPI modular monolith. The technology reference informs the React/Python split and zero-secret local experience; unrelated Next.js, database, cache, storage, account and commerce infrastructure is outside this app's adopted scope.
- Extend pure canonical Pydantic contracts for separate untrusted candidates and accepted results. Derive frontend types through the established backend schema tooling, using UTF-8 JSON/camelCase and app-owned opaque identities. Reuse common source and accepted-set primitives; cards contain separate front/answer fields with answer-side sources, without Quiz alternatives/keys or model-owned settings/counts/actions. Update server/frontend/demo contracts together.
- One FastAPI owner holds the immutable page snapshot/settings; one React controller holds accepted content and practice state in tab memory. No competing validator, session store or persistent progress cache. Reveal/navigation/restart/source access reuse accepted records without generation or source-content fetching.
- Navigation does not initiate generation, cancel relevant pending work, erase accepted caches or force navigation on completion. Session/function-attempt/set/round relevance guards publication and callbacks. Failed/manual retried requests preserve valid content and progress. Duplicate activation admits no duplicate work.
- Confirmed New session synchronously clears browser identity/content/progress before idempotent backend ending; Cancel preserves everything. Reload/close restores nothing. Existing server-owned 30-minute renewable lease, 60-second heartbeat, wake validity checks and cleanup within 31 minutes apply; expired/unknown/ended identities cannot revive state. Original device files and shared approved assets remain untouched.
- Native macOS/Windows startup remains available without Docker. Optional Docker packages the same app/contracts/approved assets in one non-root loopback service with ephemeral scratch. Document actual tested OS/runtime/browser and Docker host/CPU combinations; container success cannot establish native Windows support. Saved operations make no provider/model/token/billing/budget request or cost-file initialization even when a host key exists. Runtime PDF parsing and live integration remain Epic 4.

## UX & Interaction Patterns

- Preserve the selected English interface and Home/Summary/Flashcards/Quiz navigation. Study answers use the fixed study language; filenames/excerpts retain original language. First card arrival offers an explicit saved-material request rather than loading on navigation.
- Show one white rounded front/back card on the soft Flashcards canvas `#fbf7e5`, actual current/total count, Previous/Next, and sources only on the revealed back. Unrevealed answers/sources are absent from visible, operable and assistive-technology targets. Reveal and source actions are independently keyboard operable. New card/navigation shows the front; function return keeps position but shows front. Closing sources preserves the back and restores trigger focus. End/restart returns to first front of the identical ordered set without affecting Quiz or session settings.
- Reuse existing source panel, status/error/notice and New session components. Name only actual saved loading work; no fictional extraction/generation, percentages or automatic retry. Use concise student-facing failures without schema/reason-code jargon.
- Preserve 3px visible focus, 44×44px targets, 4.5:1 normal-text and 3:1 large-text/control/focus contrast, status announcements and reduced motion. Reflow at 320px; at widths up to 540px centre card/Quiz content and short statuses while source excerpts and Summary stay left aligned. Verify long text, zoom, real devices and full keyboard/screen-reader behavior.

## Cross-Story Dependencies

- Story 3.1 extends the permitted saved-material/source foundations of 1.2/1.5 and reusable accepted-set pipeline of 2.1. Story 3.2 depends on 1.3–1.5, 2.3 and 3.1. Story 3.3 depends on 1.6, 2.3 and 3.2.
- Full saved-demo acceptance exercises both Summary → Quiz → Flashcards and Summary → Flashcards → Quiz across all four language/detail combinations, sources, resumption/restart and cancelled/confirmed ending. Consolidate exact delivered asset/code/schema/configuration versions, source reviews, native/Docker results and a permitted observed UJ-1 walkthrough. Report missing manual/platform evidence as blocked, not passed. Live T1–T3 evaluation and provider/process/cost proofs remain separate Epic 4 work.
