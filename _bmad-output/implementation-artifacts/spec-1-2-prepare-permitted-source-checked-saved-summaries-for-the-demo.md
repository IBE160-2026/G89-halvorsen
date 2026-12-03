---
title: '1.2 — Prepare permitted, source-checked saved summaries for the demo'
type: 'feature'
created: '2026-12-03'
status: 'done'
route: 'dispatch'
story_key: '1-2-prepare-permitted-source-checked-saved-summaries-for-the-dem'
review_loop_iteration: 0
baseline_commit: 'e7eb91651b82f775f64652f012d35f407c519033'
context:
  - '{project-root}/_bmad-output/implementation-artifacts/epic-1-context.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The runnable bootstrap has no permitted, reviewed Summary dataset.

**Approach:** Prepare one approved PDF/page snapshot and four reviewed Summary variants, canonical contracts, source resolution and an independent verifier.

**Decision (Camilla, 2026-12-03):** T2 is the selected foundation; Camilla wrote the notes, but figures/tables came from lecture slides. Original SHA-256: `c7f568a234b9adcb2241c1c13fbf92bc0c803311ba08635d192efecc546edd29`. Continue planning only; no public GitHub distribution before rights review. Plan an independent text-first demo edition from her formulations, omitting slide material/unnecessary quotations unless cleared; approve its exact identity/uses before final assets.

**Follow-up authorization (2026-12-03):** Camilla approved creation and local checking of a separate review PDF under that editorial plan. This supersedes planning-only scope for the review artifact; distribution, final demo acceptance and application implementation remain unapproved.

**Approval (2026-12-03):** Camilla approved edition 2 and continuation. Its SHA-256 is `5022ba76174adabef1b7dfceaa796f27ff78179231db12ec0e2e29faa0171084`; [approval/use/evidence conditions](demo-document-approval-2026-12-03.md) supersede earlier document-pending statements. Use these exact bytes; no repeated PDF approval, push or provider call. Source scope is native text on physical pages 2-22; preserve all 26 slots. Document approval does not replace summary claim review or this specification's Checkpoint 1.

## Boundaries & Constraints

**Always:** Record Camilla's personal PDF selection/explicit approval before any implementation or final preparation, plus permitted local/demo/repository/packaging uses, evidence owner/access/review/deletion conditions. Preserve physical page slots, original language and source eligibility. Before viewing/scoring outputs, freeze expectations from original readable native text: five Brief core points and ten Detailed eligible points; Brief covers all five, Detailed those plus at least three extra. Fix short-source adaptations beforehand. Review every claim against the original; unresolved correctness/support/readability blocks acceptance. Location is not factual verification.

**Never:** Substitute T1/T3/prototype/synthetic material or unapproved T2 derivatives for the final PDF. T1/T3 remain test documents. No provider/model/token/billing/budget calls, paid account, cost initialization, runtime parser, UI/session/endpoint, Quiz/cards or Docker. Host keys cannot change behaviour. Exclude private evidence from Git/browser/logs; retain broad PDF exclusions and outstanding 1.1 evidence.

## I/O & Edge-Case Matrix

| Scenario | Input/state | Required result |
|---|---|---|
| Document gate | Missing PDF approval or use permission | Implementation/preparation blocked; no substitute |
| Variant set | nb/en × brief/detailed | Exactly four identified variants; missing/duplicate/extra/wrong settings fail without fallback |
| Candidate | Strict heading/prose/list/emphasis blocks | Whole shape validated first; unknown fields, wrong types, exceeded bounds or malformed blocks reject all |
| References | Nonempty excerpts on cited physical pages | Exact first, then NFC/collapsed whitespace only; wrong/empty/excluded/nonmatching or one failed contributing source rejects all |
| Original spans | Combining marks, reordered marks, emoji, whitespace runs | Return original text/context/highlight segments, never unlabelled cross-language offsets |
| Hostile text | Literal markup/instructions | Inert data; no authority over app-owned IDs, filename, settings or actions |
| Local verification | No key, then synthetic unrelated key | Same four statuses and nonzero failure for missing/rejected data; no network/cost side effects or content dumps |

</frozen-after-approval>

## Code Map

- Preserve `HealthResponse`/bootstrap tests. Replace hardcoded `scripts/check_contracts.py`/`frontend/src/api/types.ts` projection. `../planning-artifacts/epics.md`: six canonical acceptance blocks.

## Tasks & Acceptance

- [x] `demo/review/permissions.md`, `.gitignore`, `demo/assets/source.pdf` — approved bytes/uses; exact-file exception, private evidence excluded.
- [x] `backend/app/contracts.py`, `pyproject.toml`, `uv.lock` — strict bounded camelCase candidate/snapshot/accepted/source/notice DTOs, discriminated blocks/emphasis; pin resolved Pydantic.
- [x] `scripts/{export_contracts,check_contracts}.py`, `frontend/scripts/generate-contracts.mjs`, `frontend/src/api/{schema.json,types.ts}`, frontend package/lock — schema→pinned generator→TS, local references; reproducibility/drift.
- [x] `backend/app/summary_validation.py`, `scripts/verify_demo_data.py` — pure reusable whole-candidate/original-span validator; thin CLI; atomic results, no repair/fallback.
- [x] `demo/review/{coverage,quality}.md`, `demo/assets/{manifest,pages}.json`, `demo/assets/summaries/{nb,en}-{brief,detailed}.json` — all page slots/exclusions; freeze coverage first, then author/review four variants/claims.
- [x] `backend/tests/test_{summary_validation,demo_data}.py`, `backend/tests/fixtures/summary/`, `README.md` — matrix/Unicode/multi-reference/hostile-data tests, labelled owned fixtures and verifier instructions; fixtures never certify final assets.

**Acceptance Criteria:**
- Given the approved PDF, when independently verified/reviewed, then all six canonical Story 1.2 blocks pass; unresolved claims block acceptance.

## Implementation Notes

- Native text only; fragment exclusions precede coverage.

## Spec Change Log

- 2026-12-03: Recorded Camilla's authorship, T2 selection and slide-derived figures/tables; planned a text-first edition and narrowed remaining question to edition/rights/uses. Added source-scope and revalidation rules. No implementation or distribution approval inferred.
- 2026-12-03: Camilla authorized a separate review PDF; created and checked edition 1, linked its identity/report. No application implementation or distribution approval inferred.
- 2026-12-03: Applied Camilla's seven correction groups in review edition 2, including independently written explanations and documented reference completion. Updated current review identity; application scope and distribution gate unchanged.
- 2026-12-03: Recorded exact-PDF approval/use conditions, resolved Open Questions and prepared Checkpoint 1. Kept all canonical requirements; no code approval inferred.

## Review Triage Log

| Finding | Verdict / route | Verified evidence and disposition |
| --- | --- | --- |
| Blind 1 | high / patch | A coordinated snapshot/manifest edit passed while PDF bytes stayed unchanged; pin the reviewed snapshot independently. |
| Blind 2 | high / patch | A malformed mutable model emitted an owned private marker in a serialization warning before rejection; suppress dump warnings and test candidate/snapshot boundaries. |
| Blind 3 | medium / patch | 3,360 input references pass candidate bounds but exceed the accepted 3,200 limit after resolution; enforce the aggregate bound during shape validation. |
| Blind 4 | medium / patch | Repeated full-page source records inflate accepted data up to 96M characters; reuse identical resolved passages and bound aggregate context before allocation. |
| Blind 5 | low / reject | Worst-case exclusion scans require a contrived owner-supplied snapshot. The CLI now independently pins the reviewed snapshot; candidates cannot edit exclusions, and there is no runtime snapshot-input caller. The proposed interval index/cache adds complexity for an unlikely current developer case. Later parser/resource controls remain prerequisite to their consumers. |
| Blind 6 | false / reject | The generic limited-scope notice is evidence-based and does not claim full coverage; exact pages/fragments are recorded in the snapshot/permissions ledger. No current source-reader caller requires an additional omission DTO; that proposed public surface is not a demonstrated defect. |
| Blind 7 | false / reject | Current accepted-result construction is exclusively accept_summary, which creates all source IDs/highlights together; there is no caller decoding untrusted AcceptedSummary as source acceptance. DTO shape validation is not the mandatory acceptance routine or factual review. |
| Blind 8 | false / reject | Immutable saved bytes are checked by identity. accept_summary defensively dumps/revalidates caller models, returns newly owned records, and no current consumer mutates accepted lists. frozen=True is shallow; it is not used as a deep-freeze guarantee for arbitrary Python callers. |
| Blind 9 | medium / patch | Existing key/network guards start after verifier import; move the parity cases to fresh processes with environment/denial established before target import and inspect unchanged costs/assets. |
| Blind 10 | medium / patch | A FIFO satisfies the old zero-size check and blocks the CLI; require regular files and test special-file rejection. |
| Edge 1 | high / patch | Same independently reproduced serialization-warning leak as Blind 2; share the warning-suppression fix. |
| Edge 2 | high / patch | Same coordinated snapshot alteration as Blind 1; share the immutable snapshot pin. |
| Edge 3 | medium / patch | Same input/output reference-bound mismatch as Blind 3; reject oversized candidates before source work instead of enlarging output bounds. |
| Edge 4 | medium / patch | Parsing and digesting opened candidate bytes separately, permitting a file replacement between reads; parse/hash one bounded byte buffer and add a replacement regression. |
| Verification 1 | medium / patch | Pre-verified mutation disabled both digest comparisons with 118 tests green; add stale-digest tests for otherwise valid candidate and snapshot JSON. |
| Verification 2 | medium / patch | Pre-verified removal of duplicate-key detection left 118 tests green because stale digest masked the test; bind the test's malformed bytes to the manifest before asserting rejection. |

## Verification

- `uv run --locked pytest backend/tests`; `uv run --locked python scripts/check_contracts.py`.
- `npm --prefix frontend run lint`; `npm --prefix frontend run build`.
- `uv run --locked python scripts/verify_demo_data.py` — four statuses/nonzero failures; no-key/synthetic-key, denied network, unchanged costs. Separately review original/coverage/every claim.

**Executed result (2026-12-03):** 130 backend tests pass; schema/type drift, frontend lint/build, four-variant CLI and all seven matrix rows pass. All 16 review findings were individually triaged; fixes verified, no deferred work. See [full acceptance/test evidence](story-1-2-verification-2026-12-03.md).

**Owner-directed walkthrough closure (2026-12-03):** Existing automated results remain valid; no rerun. Full human factual review is unverified and sprint Story 1.2 stays review. This specification's done state records implementation completion, not overall human/content acceptance. Approved criteria and frozen intent are unchanged.
