---
title: 'Clarify own-PDF generation limit guidance'
type: 'bugfix'
created: '2026-12-15'
status: 'done'
route: 'oneshot'
review_loop_iteration: 0
context: []
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** T3 investigation reproduced context-limit, but the browser currently combines this with setup, spending and accounting failures. Learners cannot tell whether to try a shorter PDF or inspect local service/cost settings.

**Approach:** Give the four existing backend failure categories distinct English guidance in the existing status region, with a practical New session/shorter-PDF suggestion for input/context rejection. A context rejection may mean unverified counts as well as excess input, so do not claim measured token usage, a damaged PDF, an exhausted provider context, or a provider HTTP failure. Preserve available material, per-function state and the existing no-automatic-retry behavior. Exercise immediate and admitted failures in local browser fixtures, including initial Summary, Quiz/Flashcards after Summary, navigation/source preservation and a manually confirmed new session.

The next implementation step is failure guidance; larger-document admission remains a separately scoped policy change. Document the bounded larger-PDF options without changing the approved estimate, admission caps, cost registry or provider authority. No .env/key reads, real provider calls, new API contracts, hidden source truncation, multi-call splitting or saved-demo substitution. Normal saved mode remains unchanged. Refresh current source/build identities and record honest local verification; Story 4.8/full quality acceptance stays open.

</frozen-after-approval>

## Implementation Notes

- Oneshot: reversible controller copy and owned browser-test fixture changes; no unresolved choice for failure guidance, no irreversible effect or public API change. Loaded valid Epic4 context and completed Story4.7 continuity; Story4.8 stays review.
- Controller ownFailure is shared by immediate SessionFailure and rejected attempt polling. Existing four nonrecoverable codes already suppress Try again. Test-only own_pdf_server can inject failures before transport through normal evidence/preflight and maintain per-function counters. No actual T3 read or live authority needed for UI tests.

- Four category-specific English messages added; setup guidance truthfully includes unverified cost tracking because the unchanged SessionFailure contract maps server-wide accounting_blocked to setup-required. Cost guidance includes both spending and provider price/configuration checks. No HTTP enum/schema or backend production code changed.
- Test-only fixture evidence injects context, pricing, accounting and admitted setup failures before reservation/transport. It resets only its synthetic injected flag between tests without held costs; no production recovery path is added. Two-card owned fixture establishes position/content preservation under approved front-on-return semantics.
- Final21 Chromium cases pass (19new+2existing,25.4s) on denied-outbound owned fixture server. Covers all legal immediate/admitted paths, time advance/no repeat in all functions, same-source Summary/source preservation, confirmed Quiz answer, second-card position/content and accounting guidance across functions/new session. Initial test-driver failures were corrected: absent Summary tab is deliberately disabled, navigation deliberately conceals revealed cards, and SessionFailure does not admit context/cost/accounting literals.
- Final308 backend checks+57subtests pass,1socket-requiring case deselected. Build/lint/source/build-hash checks pass. Updated delivery mutation fixture to select the actual approved JS asset instead of a stale hardcoded build filename; manifest membership64 unchanged. Existing HTML-anchor checker defect and current Docker image/platform acceptance remain outside scope.
- Report retains the original T3 diagnosis and adds actual command/results/source-build identities plus the separate larger-PDF option. That option preserves full source/one call and considers model-context-minus8192 input estimate capacity1040384; T3estimated total782448 and full-model costbound0.3350528 provide an offline rationale, not authorization/implementation/provider verification. The adopted250000input cap and all monetary limits stay unchanged.


## Review Triage Log

- medium / patch: cost-limit can mean excessive service pricing, not only spending headroom. Added service pricing configuration to guidance; fixture pricing-gate cases retain accurate explanation.
- medium / patch: an existing persistent accounting_blocked state returns setup-required under the current SessionFailure contract. Setup copy now includes unverified cost tracking and cost records. Cross-function test verifies setup-required response while original accounting guidance remains visible, then confirms truthful broader guidance after New session. Production enum/backend unchanged.
- low / patch: added admitted-setup cases to complement existing immediate setup and admitted context/cost/accounting coverage. Complementary immediate context/cost/accounting are not legal SessionFailure values, so no invented API cases were added. A temporary local probe confirmed contract rejection and was removed; final coverage exercises all legal paths.
- medium / patch: every category/function test now advances browser clock10seconds before checking counters; navigation/source checks then assert no additional function requests or dispatches.
- low / patch: added existing confirmed Quiz answer and second-card content/position preservation. Preserving revealed state after navigation would contradict approved Story3.2 front-on-return; tests correctly require the same second card on front, then reveal its existing answer without regeneration.
- medium / patch: public report now includes exact final browser/backend commands,21browser/308backend+57subtest results, one explicit socket-test exclusion, and current source/built hashes. Fixtures are labelled offline/synthetic, not real quality evidence.
- low / patch: replaced obsolete future-work wording: clearer guidance is complete; larger-PDF policy remains proposed/not implemented.
- Context-free reviewer rechecked all seven corrections and reported no remaining concrete issues. No new deferred findings. Only the configured blind review layer applied to this oneshot.

## Verification

- Final21Chromium cases pass25.4s;308backend+57subtests pass2.08s,1socket-dependent case deselected. Build/lint/hash/link/diff checks pass. The owned server was stopped; original user server/live config/ledger were not touched.
- No new provider/API call, actual credential access, cap/authority change or push. Backend production/contracts unchanged; saved demo startup unchanged. Story4.8/full quality work remains open; spec done covers guidance only.
