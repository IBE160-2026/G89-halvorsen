# Epic 2 Context: Check understanding with Quiz and source-backed feedback

<!-- Compiled from planning artifacts. Edit freely. Regenerate with compile-epic-context if planning docs change. -->

## Goal

Let a student request the matching saved Quiz within the existing temporary study session, explicitly confirm answers, inspect original support and resume the same attempt. Complete the journey with actual results, immutable answer review and restarting the same accepted questions. This is a labelled, key-free saved-content increment; real PDF processing and live AI evaluation belong to later work.

## Stories

- Story 2.1: Prepare reviewed saved quiz sets with strict structure and source acceptance
- Story 2.2: Answer saved quiz questions with explicit confirmation and source feedback
- Story 2.3: See my quiz result, review answers and restart the same questions

## Requirements & Constraints

- Use only Camilla's approved final demo PDF, immutable original-page snapshot and saved assets under recorded permissions. Private test PDFs, prototypes and synthetic fixtures remain tests. Retained review evidence needs owner, access and review/deletion conditions.
- Prepare one Quiz set in Norwegian Bokmål and one in English. The fixed session language chooses the set; Brief/Detailed affects Summary only. Normally provide ten varied, source-supported questions, each with four alternatives and exactly one unambiguous correct answer. Include factual, understanding and simple-application questions as the material supports, without quotas or unsupported fillers. A justified smaller nonempty set carries an honest limitation notice and actual count.
- Wrong-answer feedback provides the correct answer and a short selected-study-language explanation of the mistake and correct answer. Required claims have individually inspectable original references; multiple contributing passages remain separate.
- Validate the complete required structure before source filtering. Malformed fields, types, lengths, four-option shapes or answer keys reject the whole reply. Within otherwise valid structure, any invalid reference removes its entire question, even alongside valid references. Accept a nonempty valid subset with its real count and notice; zero usable questions is a failure. No repair, refill, wrong-language substitution or automatic retry.
- Location matching does not prove human correctness/support. Freeze sampling/counting before scoring. Per language/case, require at least 9/10 correct unambiguous answers, 9/10 supporting references and same-question joint correctness/support; all if fewer. Inspect every contributing reference and combined support. Correct/retest known defects despite numerical passes; preserve first defects, corrections, revisions and retests. Record human original-PDF review separately from automation.
- Saved preparation/loading and practice require no private key, paid account, provider/model/token/billing/budget request or live cost-file initialization. An environment key cannot enable live behaviour. External generation or API-backed testing requires Camilla's separate concrete approval of calls and costs. Do not expose raw study content, credentials or private paths in ordinary logs/errors.

## Technical Decisions

- Keep single ownership: pure backend candidate/accepted-result contracts derive frontend types before consumers, freezing fields, lengths, versions, indexing and failure semantics. Contracts perform no I/O or service/bootstrap imports. Views use one React controller; routes delegate to services; adapters return data without publishing or mutating state.
- Reuse immutable original physical-page text and existing source resolution: nonempty excerpt on the cited 1-based physical page, exact first then NFC plus collapsed whitespace. No translation, fuzzy matching or punctuation/hyphen/case/number changes. Excluded material is never eligible. Resolve highlights to original text segments on the backend rather than passing ambiguous offsets; empty surrounding context is allowed.
- App ownership determines opaque session/function/result identities, filename, choices, actual counts, scores and actions. Candidate text cannot supply authority. Publish complete accepted ordered questions, explanations, sources and evidence-based notices atomically for the current session/function attempt. Prior validation never bypasses runtime validation.
- Attach complete original-language source records in the accepted response. Practice, feedback, review and source inspection reuse accepted memory records without generation or separate source-content fetching. Render inert typed text, with no HTML/CSS/Markdown interpretation, remote images, automatic links or content-directed actions.
- Browser tabs keep accepted material/practice/view state in React memory; one backend owns workspaces/fixed choices. Navigation/source opening never cancels relevant work, resets caches or forces navigation on publication. Check current session/function/result/practice-attempt relevance before mutations; failures preserve valid material/progress.
- Confirmed New session clears browser content/identity/progress synchronously and invokes idempotent backend invalidation/cleanup. Cancel preserves everything. Reload/close/backend restart restore no workspace; existing heartbeat/wake/expiry rules apply and server work cannot renew itself. Restarting Quiz clears only its attempt and uses a fresh app-owned practice identity, retaining the same ordered accepted set and unrelated state without earlier-attempt history.
- Native macOS/Windows works without Docker; optional Docker uses identical assets/validation/UI. Missing/rejected assets give safe typed unavailable/invalid outcomes. No competing store, database, PDF worker, live adapter, mode selector or credential form.

## UX & Interaction Patterns

- Preserve the selected calm Quiz identity: pale blue canvas, four separate rounded answer boxes, soft selected tint and neutral disabled Confirm until selection. The interface and feedback labels stay English; study explanations follow the fixed language and excerpts retain original language.
- Quiz navigation, Summary-to-Quiz and Home Continue open the same existing attempt. First entry offers an explicit request; navigation alone does not load/generate a set. Selection reveals no correctness or answer-revealing sources. Confirm locks once and shows immediate labelled feedback. Next follows feedback; earlier confirmed answers stay reviewable and immutable. Draft selection, position and locked answers survive navigation.
- Final feedback precedes results. Derive C/N and percentage only from confirmed answers and actual N; review cannot change them. Show wrong questions, document percentage precision and never score empty/incomplete sets. Restart reuses questions with cleared answers/result and focus on the first question.
- Reuse the source sidepanel with filename, physical page and highlighted original excerpts. Close/Escape preserves position/locked answer/feedback and restores the actual trigger's focus. Use truthful saved-loading status, concise existing error/info surfaces and explicit manual retry where useful.
- At widths up to 540px centre Quiz prompts/options/help/progress/feedback/results/notices/actions; keep source excerpts left aligned. Preserve native labelled controls, natural reading/keyboard order, contained/restored dialog focus, status announcements, 3px focus and 44×44px minimum targets. Verify 320px reflow, long text, actual zoom, screen readers and device use; normal text needs 4.5:1 and large text/control/focus boundaries 3:1. Outcomes use text beyond colour and transitions respect reduced motion.

## Cross-Story Dependencies

- Story 2.1 relies on 1.2/1.3/1.5: approved material, contracts, temporary sessions and source resolution. Its six canonical acceptance blocks cover permissions, bilingual quality, contracts, source acceptance, local selection and verification/evidence. It introduces no runtime Quiz UI or live evaluation. Existing unverified human/platform obligations must remain unverified; automated evidence cannot supply a human pass.
- Story 2.2 extends Stories 1.3–1.6 plus 2.1 with request/confirmation/feedback/navigation/resumption using the existing session service/controller and source UI. It remains useful before a result page exists; its last-question feedback must not fabricate a score or expose a nonworking finish action.
- Story 2.3 extends 2.1–2.2 with actual result/review/restart while preserving confirmation, source and relevance rules. Full saved Summary/Quiz/Flashcards acceptance remains Epic 3; actual upload/extraction, provider/cost controls and the full live evaluation remain Epic 4.
