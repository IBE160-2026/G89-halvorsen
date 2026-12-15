---
title: 'Investigate the T3 browser generation rejection offline'
type: 'chore'
created: '2026-12-15'
status: 'done'
route: 'oneshot'
review_loop_iteration: 0
context: []
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The owner reports successful live Summary/Quiz/Flashcards for T1 files, but T3 English/Brief shows the generic own-PDF setup-or-limits message. The original browser attempt has no retained diagnostic code or source hash in the manual report, so its specific cause has not been established.

**Approach:** Trace the displayed message, use existing private PDFs and the actual local extraction/source/preflight pipeline to reproduce eligibility, compare numeric results with both working T1 cases, and document the strongest supported diagnosis and its limits. Exercise the T3 generation-owner path with a denied transport and no reservable budget, and run relevant existing offline tests. Keep extracted text and any full request private/in memory; publish content-free sizes and outcomes only. Never open .env/load a credential or make a provider request. Read existing private authority JSON and numeric accounting only; leave accounting, permissions and admission thresholds unchanged. No UI/API change or larger-document strategy is part of this investigation. Distinguish a reproducible rejection of the local T3 bytes from proof about the historical browser attempt; preserve incomplete quality and Story 4.8/4.9 status.

</frozen-after-approval>

## Implementation Notes

- Oneshot investigation: no intent gaps for diagnostic scope, irreversible operation or app API/code changes. Output is an investigation report, links/status annotations and private numeric evidence. Any request to raise admission caps, tokenize differently or split sources would require a separate scoped change.
- Loaded valid Epic 4 context and completed Story 4.7 continuity. Independent code trace confirms the frontend combines context-limit, cost-limit, setup-required and accounting into the reported sentence.
- Actual supervised source preparation reaches source-ready for project T1-live-pilot.pdf, T1.pdf and T3.pdf. T3 retains 74,990 code points across 40 pages, while its English/Brief Summary serializes to 88,590 UTF-8 bytes. The current estimate is 8 * body bytes + 65,536 = 774,256, above the fixed 250,000 input-estimate ceiling. Both T1 sources pass the same preflight. Current private authority metadata passes and numeric ledger has no unresolved holds; this is a present snapshot, not historical attribution.

- Kept original PDF/hash bindings and an offline-only reproducer in ignored private/live-browser/t3-offline-investigation-2026-12-15.{json,py}, mode0600. It blocks sockets, never invokes the credential loader/real dispatch, uses fresh owned scratch, and retains only numeric metadata/code identities. Baseline c71ff2bebc1bd2ee7314ef8d90f7a29a9fbf5c73.
- Repeated preparation with all three local PDFs and constructed all three function plans in memory. Local T3 Summary/Quiz/Flashcards estimate774256/761888/759464 and fail context-limit; both T1 cases pass their preflight. Normal generation-owner Summary path independently rejects T3/context-limit with zero reserve/dispatch attempts and preserved source-ready state. Real numeric ledger bytes match before/after.
- Added public numeric-only investigation report and a linked follow-up to the manual report; refreshed sprint commentary/date, retaining story4.8 review and parent epic4 in-progress. No README expansion, application change, threshold/authority/budget mutation, provider call or quality acceptance.
- Existing offline preflight, pilot-estimate, generation and live tests:378 passed (8.46s). These regression fixtures are not used as evidence of real model output quality.


## Review Triage Log

- medium / patch: public wording could imply there is no PDF page limit. Clarified that the serialized-byte estimate gate is independent of the enforced50-page PDF gate; T3's40 pages satisfy that separate gate.
- medium / patch: first diagnostic JSON was manually enriched and a rerun would lose provenance. Updated the retained private script to generate baseline revision, its own digest and implementation hashes each run; reran it successfully and verified digest equality.
- medium / patch: configuration identity was absent from saved numeric evidence. Script now records the configuration fingerprint and revision used for all constructed plans; verified nonempty identity fields after rerun without credential loading.
- medium / patch: extraction runtime was missing. Script now records actual Python3.14.7/pypdf7.3.1 versions, also stated in public report; rerun retained all measurements and zero-reservation/dispatch result.
- Context-free reviewer rechecked all four corrections and found no remaining issues within that scope. No new deferred findings. This oneshot used its prescribed blind review; no additional review layers were configured.

## Verification

- Public report/local link checks and git diff --check pass. Private numeric JSON/reproducer and original PDFs are Git-ignored. Saved implementation hashes match current source; no application file changed.
- Final repeated real local preparation and in-memory preflight preserved T3Summary body88590/estimate774256/context-limit; generation owner rejected without reserve/dispatch and retained source-ready. Ledger bytes unchanged. Both T1preflights pass; no model acceptance/quality claim.
- 378 existing targeted offline tests pass. No credential loader or paid/provider call used, no limit change, no push. Story4.8 remains review with incomplete evaluation; spec done means investigation delivered, not larger-PDF support implemented.
