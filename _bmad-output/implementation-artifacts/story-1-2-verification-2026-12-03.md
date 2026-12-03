# Story 1.2 — local implementation and verification

Date: 2026-12-03. Implementation complete; sprint status **review**. The owner has closed the walkthrough using existing evidence. Automated checks are passed; full human factual review remains **unverified**, so overall story acceptance is not marked complete.
Baseline: `e7eb91651b82f775f64652f012d35f407c519033`.

## Source and content acceptance

The exact owner-approved PDF is saved at `demo/assets/source.pdf`: 104,514 bytes,
26 physical pages, SHA-256 `5022ba76174adabef1b7dfceaa796f27ff78179231db12ec0e2e29faa0171084`.
It is byte-identical to approved edition 2. T1/T2/T3 and both review editions remain
unchanged. Only the approved derivative has an exact Git-ignore exception.

The native snapshot preserves all 26 slots and original Norwegian text. Its SHA-256 is
`4183f358829cf667d9a3598cec01c96fcffac43409b5b4bdd1b320e90586f9aa`.
Study scope is physical pages 2–22 with predeclared fragment exclusions; the cover,
references/control appendices, running furniture and uncertain case fragments are
ineligible. The verifier independently pins both PDF and snapshot identities.

[Permissions](../../demo/review/permissions.md), [frozen coverage](../../demo/review/coverage.md)
and [complete claim-review record](../../demo/review/quality.md) document the six canonical
Story 1.2 acceptance blocks:

| Acceptance block | Result and evidence |
| --- | --- |
| Approved document and uses | PASS — Camilla's exact-edition decision and local/demo/repository/package/examiner conditions recorded; originals/private evidence excluded. |
| Physical-page preparation | PASS — fresh pypdf extraction equals 26/26 snapshot texts; independent pdfplumber extraction locates all 66 contributing references on their cited physical pages. |
| Four reviewed variants | AUTOMATED PASS / FULL HUMAN FACTUAL REVIEW UNVERIFIED — exactly nb/en × Brief/Detailed; Codex editorial review and coverage are recorded; human acceptance is not inferred. |
| Canonical contracts | PASS — bounded strict backend DTOs, camelCase JSON Schema and reproducible TypeScript generation; existing Health contract/serving preserved. |
| Reusable acceptance | PASS — whole shape before sources, atomic rejection, exact-first then NFC/whitespace-only matching, original context/highlights, inert literal content, no repair/fallback. |
| Independent verifier | PASS — four statuses and nonzero failure; no server/session/parser/key/provider/cost file required. |

After the implementation author's editorial review, the parent review separately read
every actual study-content unit in both languages and the relevant fresh original PDF
pages. The claim inventory's judgments were confirmed: axes/categories, VRIN versus VRIO,
value capture/profitability, novelty and causal qualifications are retained. No unresolved
actual saved claim was found. This is local Codex source/correctness/readability review,
not Camilla's personal review of the new summaries or external scholarly certification.
Bibliographic/historical uncertainties disclosed in the PDF remain uncertainties; the
saved claims do not rely on the excluded company/numeric cases. Location alone does not
prove factual correctness, as a deliberate negative fixture demonstrates.

## Executed checks

All commands ran locally on macOS. `uv` used the writable temporary cache
`/private/tmp/bmad-architecture-uv-cache` because the default cache is restricted.
The initial default-cache attempt failed before running tests; it was rerun with this
cache. No application lock or dependency was changed to work around the sandbox.

| Check | Final result |
| --- | --- |
| `uv run --locked --offline pytest backend/tests -q` | 130 passed; zero failures/errors/skips. Includes 34 existing bootstrap regressions. |
| `uv run --locked --offline python scripts/check_contracts.py` | Backend schema/generated TypeScript agree. |
| `npm --prefix frontend run lint` | PASS |
| `npm --prefix frontend run build` | PASS — TypeScript and production Vite build. |
| `uv run --locked --offline python scripts/verify_demo_data.py` | nb-brief, nb-detailed, en-brief, en-detailed: all valid. |
| Deterministic Unicode probe | 2,000 strings agree with standard-library NFC/whitespace normalization; provenance bounds valid. |
| `git diff --check HEAD` | PASS |

Network/key verification uses six fresh CLI interpreters: valid/missing/rejected dataset
states, each without a key and with an unrelated synthetic key. Networking is denied
before the verifier's first import. Paired stdout/exit statuses match, stderr is empty,
and asset/review/cost bytes remain unchanged. No cost directory is initialized. No
provider/model/token/billing/budget API, paid account or external generation was used.
Required public development-tool downloads were setup only; no study text was sent out.

## Matrix audit

The final JUnit run contains all covering tests below; none was skipped or filtered out.

| Frozen matrix row | Executed covering tests |
| --- | --- |
| Document gate | `test_coordinated_unapproved_pdf_and_matching_manifest_snapshot_digests_reject`; `test_valid_but_changed_snapshot_never_replaces_frozen_original` |
| Variant set | `test_missing_variant_is_reported_without_fallback`; `test_extra_variant_rejects_set`; `test_duplicate_extra_wrong_manifest_rejects` |
| Candidate | `test_whole_strict_shape_rejects`; `test_shape_precedes_source_resolution`; `test_aggregate_reference_bound_is_checked_before_source_work` |
| References | `test_one_bad_contributing_source_withholds_everything_without_mutation`; `test_no_case_punctuation_hyphen_number_fuzzy_or_translation`; exclusion tests |
| Original spans | `test_unicode_whitespace_original_boundaries`; canonical-ordering/interleaved-composition regressions; partial-composition rejection |
| Hostile text | `test_hostile_literals_are_inert_data_without_authority`; duplicate JSON-field rejection |
| Local verification | `test_key_free_and_synthetic_key_same_status_denied_network_no_cost_changes`; failure-output and stale-digest tests |

## Review and corrections

All three required review layers returned. All 16 findings have individual verdicts in
the specification's Review Triage Log. Verified defects/gaps were patched: serialization
warning privacy, immutable snapshot binding, candidate/output reference bounds, repeated
source/context amplification, single-buffer parse/hash identity, regular-file input,
fresh-process key/network proof, stale-digest coverage and a duplicate-key test previously
masked by a hash mismatch. The parent's earlier Unicode provenance defect was also fixed.
The final full suite and generation/lint/build checks above ran after these corrections.

Identical resolved passages share an app-owned source record; the original 66 contributing
references remain checked. Candidate shape is limited to 3,200 references; accepted
original context is capped at 240,000 characters before allocation. No public wire fields
or later-story features were introduced by review fixes. Four review proposals were
rejected with specific evidence; no work was deferred into `deferred-work.md`.

Story 1.1 remains **in-progress** for its existing manual/native Windows evidence.
Windows startup and manual accessibility are not newly claimed tested here. No Home/UI
code changed, so browser layout checks were not repeated for this data/contract slice.
Story 1.3 remains **backlog**; no session, reading/source UI, endpoint, runtime parser,
Quiz/Flashcards or Docker implementation was started. No push or public upload occurred.

## Walkthrough Testing — requested risk-focused rerun, 2026-12-03

The owner explicitly requested relevant tests for the five Detail Pass areas. This pass
therefore adds executed automation to the walkthrough's usual observation suggestions.
No approved requirement, source asset, application code, dependency or sprint status changed.

### Automated checks executed in this pass

`uv run --locked --offline pytest backend/tests/test_demo_data.py
backend/tests/test_summary_validation.py -q` completed with **96 passed, zero failures,
errors or skips**. This is a new targeted run, distinct from the earlier 130-test full
backend run recorded above. The same writable temporary uv cache was used. The generated
contract check and TypeScript/production frontend build also passed again.

| Identified risk area | New executed evidence and result |
| --- | --- |
| Approved document/page identity | Coordinated substitute-PDF and changed-snapshot rejection tests pass. Fresh reading of the approved original confirms exact copy identity and 26/26 page texts; all approved asset bytes still equal commit b22ff56. |
| Factual support and translation | All 66 references are located on their true physical pages by independent PDF extraction. An intentionally false VRIO statement in a disposable candidate, with its digest updated and references unchanged, still receives valid. This is the expected limit of structural/location verification, not semantic acceptance. |
| Whole-candidate acceptance and app ownership | Strict-shape, shape-before-source, invalid contributing source, hostile-literal, duplicate-field and warning-privacy tests pass. A separate disposable-copy CLI observation rejects all of nb-brief when one extra source is invalid, even with a matching candidate digest. |
| Original-text/Unicode boundaries | Six parameterized Unicode/whitespace cases, reordered/interleaved composition, partial-composition rejection and other span tests pass. All 66 actual contributing references also reconstruct their original full page and highlight the requested original-language text with correct page/filename/settings. |
| Backend/frontend contract agreement | Canonical schema/generated-type check and production TypeScript/Vite build pass. Two separate temporary-copy negative probes show schema drift and generated Status-type drift are rejected; the expected type text was captured from the actual pinned generator. |

The 96-test run includes three dataset states (valid/missing/rejected), each exercised
in fresh interpreters without a key and with an unrelated synthetic key. Network denial
is installed before target import. Outputs/exit statuses match; stderr is empty and
cost/assets/evidence remain unchanged. No cost directory is created. Only cached local
tools were used; no provider/model/token/billing API or paid service was called.

### Directly observed CLI outcomes

All altered files below were disposable copies, removed after the probe.

| Observation | Result |
| --- | --- |
| Unchanged approved dataset | Four valid statuses, exit 0. |
| Delete nb-brief from disposable copy | nb-brief missing, other three valid, exit 1. |
| Add one absent reference and update the disposable variant digest | nb-brief rejected, other three valid, exit 1. |
| Replace VRIO explanation with an intentionally false owned test sentence; keep located references and update disposable digest | Four structurally valid statuses, exit 0; false statement rejected by editorial reasoning, not by the location checker. No production summary was changed. |

An initial one-off type-drift probe stopped on a harness assertion: it assumed an inline
`status: 'ok'` declaration, while the generated contract uses `status: Status` and the
separate `Status = 'ok'` alias. The probe was corrected to mutate that actual alias and
then passed. This was a test-harness assumption, not an application failure. The completed
rerun includes both negative drift probes and all four CLI observations above.

### Editorial assessment and human manual review

Separately from these tests, Codex reread all 30 study-content units (5/10 in each language)
against the 23 distinct contributing original passages, including terminology, modal
strength, novelty, axes/categories and value capture. No new unsupported claim, meaning
change or coverage discrepancy was found. Both Brief variants retain five core points;
both Detailed variants retain those five plus five extras. The approved minimum remains
five core plus at least three extras; it was not changed to require all ten.

This is an editorial judgment by Codex. It is **not** recorded as independent human
subject-expert review or Camilla's manual acceptance. Automated excerpt matches, source
hashes, typed contracts and coverage counts cannot establish semantic truth or learning
quality. The deliberately false disposable example demonstrates that distinction.

Optional human observations:

1. Run `uv run --locked python scripts/verify_demo_data.py` after the documented local
   setup: expect exactly four valid lines and exit 0, without a running app or key.
2. Compare the resource explanations in all four saved variants against physical page 15:
   VRIN's N and VRIO's O should remain distinct in Bokmål and English.
3. Compare the business-model/innovation explanations against physical pages 19 and 21,
   and Detailed's service chain against page 20: value capture, novelty and conditional
   causal language should remain present. These are suggested observations, not claimed
   completed human actions or replacements for a full human review.

### Actual defects and remaining limits

No new application defect was found in these checks. No fix to production code or approved
content was required. The harness correction above is recorded separately from app results.
Human subject-matter acceptance remains unrecorded. Historical/bibliographic uncertainties
and excluded fragments in the approved PDF remain disclosed; no full-PDF/graphic coverage
or external scholarly validation is claimed. TypeScript types provide compile-time shape;
later consumers still must use backend acceptance for runtime checks. Visual source-panel
behavior is not implemented in this slice. Native Windows/manual accessibility evidence
for Story 1.1 remains pending. Story 1.2 stays review and Story 1.3 stays backlog.

## Walkthrough closure — owner direction, 2026-12-03

The owner requested closure on the existing results and sequential continuation of
Epic 1. This closes the walkthrough process; it is not evidence that a human has read
and accepted every summary claim. The 96-test targeted run, earlier 130-test full run,
contract/build checks, 26 page slots and 66 reference locations remain valid because
application/asset bytes have not changed. They were not repeated for this closure.

The human factual-support portion of acceptance remains explicitly unverified and
Story 1.2 stays **review**. The implementation specification's done state describes
completed implementation/review work, not full human factual acceptance. No requirement,
threshold, source permission or later-story prerequisite was waived. Windows evidence
for Story 1.1 remains unverified. Subsequent technical work must preserve these open
items and cannot claim final factual/demo acceptance from automated source matches.
