# Story 1.2 — local implementation and verification

Date: 2026-12-03. Implementation complete; sprint status **review**.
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
| Four reviewed variants | PASS — exactly nb/en × Brief/Detailed; both Brief variants cover C1–C5; both Detailed variants cover C1–C5 and D6–D10. |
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
