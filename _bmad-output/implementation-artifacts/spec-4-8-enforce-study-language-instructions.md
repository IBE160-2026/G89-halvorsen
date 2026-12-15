---
title: 'Strengthen selected study language instructions while preserving original quotations'
type: 'bugfix'
created: '2026-12-15'
status: 'in-review'
route: 'oneshot'
review_loop_iteration: 0
context: []
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The owner reports mixed Norwegian/English authored material from English/Detailed live generation using a Norwegian PDF, especially Norwegian Quiz question/options. Current requests name the selected language only as en/nb and emphasize original-language passages. Acceptance checks language metadata, shape and source location, not natural-language compliance.

**Approach:** Make the existing system prompt explicitly separate the selected language for all authored fields from verbatim source quotations. Use full language names, require exact language metadata and unchanged JSON keys, enumerate Summary heading/prose/list text, Quiz questions/options/explanations, and Flashcards fronts/answers. Require ordinary terminology/prose to be translated into the chosen study language, with narrow proper-name/acronym/formula/code exceptions. Keep references[].excerpt verbatim in the source language and preserve physical-page identity; include a silent pre-return language-and-quotation check. Do not add a heuristic language detector, schema changes, translated/cut source payload, repair/refill/retry or new provider dependency.

Record all latest manual observations in the owner's explicitly requested new session log. Keep nine newly displayed Bokmål cards distinct from earlier eight-card outcomes and one checked card distinct from review of all nine. Verify instruction construction, unchanged source payload and acceptance of opposite-language verbatim quotes with owned local data, not live calls. Preserve no-key saved startup, source validation, admission/cost limits, private authority/ledger and .env isolation. Report code-confirmed gaps separately from unproven model-response causality. Prompt improvements are not a remotely verified language fix or quality acceptance. No paid/provider call, real credential read or push.

</frozen-after-approval>

## Implementation Notes

- Oneshot: no intent gap or irreversible action; bounded common preflight prompt, owned regression fixtures and documentation/identity changes, no new HTTP/schema contract. Valid cached Epic4 context/Story4.7 continuity loaded;4.8 remains review.
- Independent read-only trace confirms language selector -> registration -> workspace -> build/acceptance preserves en/nb. Provider schema allows both language enum values and acceptance compares selected metadata; prose language is unchecked. Actual latest model outputs were not inspected, so prompt ambiguity is a plausible contributor, not established sole cause.
- New949-session log created at user request, with all manual observations and new open language-compliance issue. Previous956 log and historic8-card reports are preserved.

- Implemented explicit human language names, per-field authored-language rules, narrow name/acronym/formula/code exceptions, unchanged metadata/keys and verbatim original-language reference exception in preflight.build. No schema/source/validator/authority/limit changes. README/manual report/sprint comments point to the new language follow-up.
- 14 new owned cases included in768passed regression tests (15.85s). Separate delivery/context checks:65passed+57subtests,1socket-dependent case deselected (1.27s). Full request snapshots intentionally changed for new instructions; schema hashes remain unchanged. Only system instructions differed in a one-off controlled builder comparison; its durable reproducer remains review follow-up.
- User explicitly requested stopping implementation, short documentation and a local commit. No further code edits, tests or paid calls are being performed. Status remains in-review, not done. The requested closing commit includes the new session log with the implementation, overriding separate-log-commit convention for this closing action.

## Review Triage Log

1. low / documentation updated: new949log now records implemented work, passing tests, follow-up link/status and remaining live/review work; initial observations remain historical.
2. low / documentation updated: implementation and verification notes now recorded here; no model-quality completion claimed.
3. low / deferred at user stop: one-off comparison ran, but its complete reproducible command/fixture is not saved in the report. Prior revision is recorded; capture a durable comparison before final review.
4. low / deferred at user stop: strengthen metadata assertion from quoted language-code presence to the exact top-level assignment. Current fixed body snapshots remain, but the dedicated English assertion is weaker than intended.
5. false as a claim of no detection: complete fixed request hashes cover the common prompt rules, so removing those rules changes the snapshots. More focused assertions may improve failure clarity, but are not new implemented coverage.
6. low / deferred at user stop: add a translated authored list item with opposite-language verbatim reference to the new acceptance fixture; current fixtures cover headings/prose and prompt mentions list text.
7. low / deferred at user stop: add a translated-excerpt mutation to the cross-language acceptance test. Existing source validators remain unchanged and source regressions pass; the dedicated new mutation was not implemented.
8. low / documentation updated: future live verification must record fresh session/attempt, active code/prompt and request identity privately where available, and mark missing bindings explicitly.

## Remaining verification

The selected-language improvement is locally tested only. Actual model language compliance, exact historical failure cause, complete quality/source review and the remaining test/reproducibility improvements are open. No .env/real credential access, provider calls or push. Backend restart is required to load the prompt; existing study results are unchanged.
