# Story 2.1 verification — 2026-12-05

Implementation and mandatory parent Build review are complete, with human original-PDF acceptance
and aggregate manual Epic 2 review still pending. The six canonical acceptance
blocks in `epics.md` and the specification's frozen intent/boundaries/matrix remain
unchanged. This record reports saved-data preparation only, not practice UI, attempt
scoring/history, real PDF processing, provider evaluation or changed Epic 1 acceptance.
The parent completed review/log reconciliation; the implementation, evidence and logs
are recorded together in one local Story commit. No push is performed.

## Canonical six-block traceability

| Block | Evidence and result | Outstanding boundary |
| --- | --- | --- |
| 1 — permitted source and evidence | Existing exact edition 2 approval and Story authorization reused; `demo/review/permissions.md` extends the recorded derivative Quiz/evidence uses, owner/access/review/deletion conditions. Pinned PDF and snapshot unchanged; all 26 original physical slots reconfirmed independently. | No new publication/licence/provider/cost authority. Human acceptance is not inferred. |
| 2 — bilingual quality and size | `quiz-coverage.md` frozen before authoring/scoring; ten questions each in nb/en, four alternatives, unique keys, explanations, factual/understanding/application variety. `quiz-quality.md` inventories every actual item/alternative/key/explanation and individual/combined support; both cases 10/10 correctness, 10/10 support, 10/10 same-item joint; 11/11 locations each. Q9 uses two original passages. | Two Codex editorial passes are separate from pending human original-PDF acceptance. Both Summary detail choices reuse the identical language set. |
| 3 — canonical contracts | Sole `contracts.py` owner defines v1 candidate/accepted/catalogue/outcome schemas and bounded text/references/context. Generated frontend schema/types pass drift check; ordered options and strict zero-based keys are frozen. Whole-shape tests run before any source resolution; candidates cannot assign IDs, counts, filename, choices, actions or scores. | No frontend Quiz consumer or alternate schema/store. Text remains inert data. |
| 4 — transactional source acceptance | Shared `SourceResolver` reuses exact-first then NFC/whitespace matching and original segments. One invalid reference removes the whole question, leaving no orphan sources/normalization notice. Mixed subsets retain order/keys and report real count/reduced notice; zero valid fails. Summary still withholds the whole candidate on any invalid reference. | Location is not factual acceptance; no repair/refill/retry/fallback. |
| 5 — language-specific local loading | Catalogue-consistent selected-language reads reuse independently pinned PDF/snapshot `load_document`, duplicate-key-safe bounded same-buffer reads/digests and `accept_quiz` on every load. Typed accepted/unavailable/invalid outcomes and CLI nonzero failures. Missing/rejected data never chooses the other language. | Quiz-only runtime modules/assets are intentionally excluded from the current exact Docker context until their later consumer. |
| 6 — verification and review evidence | Final post-review verification passed all 344 backend cases, including 90 owned Quiz cases (58 validation + 32 data), with no skips/failures/errors. Malformed shape/key/options, empty/mismatched/excluded/page references, rollback, zero/reduced counts, Unicode, asset tampering/links/special files/privacy and fresh-process key/network/cost isolation pass. Original-PDF editorial and independent extraction records preserve first findings, correction, exact revisions and retests. | Aggregate manual Epic 2 review, earlier Epic 1 human/platform/accessibility gaps and live Epic 4 evaluation remain pending. |

An empty or whitespace-only excerpt string is structurally bounded but unusable as
a source for Quiz and drops its question. Missing/nonstring/oversized excerpt fields
are malformed and reject the whole candidate before any source checks. Summary's
existing nonempty-excerpt contract remains unchanged. Context-bound exhaustion is
also transactional per question; no rejected item's sources/notices survive.

## Actual automated checks

All project commands ran with `UV_CACHE_DIR=/private/tmp/bmad-architecture-uv-cache`
because this environment denies the default user cache path. No dependencies or
project locks changed. Native host: macOS arm64, Python 3.14.7, pytest 9.2.0; the
existing locked frontend toolchain produced the build.

| Command/check | Actual result |
| --- | --- |
| `uv run --locked pytest backend/tests --junitxml=/private/tmp/story-2-1-tests.xml` | **344 passed** (3.56s), final post-review run: 90 Quiz cases (58 validation + 32 data). Sanitized final per-case outcomes are retained in `story-2-1-test-results.json`; no skips, errors or failures. |
| `uv run --locked python scripts/check_contracts.py` | Backend schema and generated TypeScript agree. |
| `npm --prefix frontend run lint` | Passed. |
| `npm --prefix frontend run build` | Passed TypeScript and Vite build. |
| `uv run --locked python scripts/verify_demo_data.py` | Exactly `nb-brief`, `nb-detailed`, `en-brief`, `en-detailed`: valid. Existing four-status behavior retained. |
| `uv run --locked python scripts/verify_quiz_data.py` | Exactly `nb: valid`, `en: valid`; ten ordered questions, eleven source records each. |
| `npm --prefix frontend run test:e2e -- tests/source-panel.spec.ts` | **11 Chromium tests passed**, existing original text/highlight associations, close/focus/reading preservation, hostile inert text/reflow and relevance/lifecycle boundaries. |
| `npm --prefix frontend run test:e2e -- tests/study-session.spec.ts --grep 'real approved'` | **4 Chromium tests passed**, real approved nb/en × Brief/Detailed journeys, sources, focus, Cancel and synchronous end. |
| `uv run --locked python scripts/docker_demo.py verify-context` | Exact existing **42-file** context, hashes, private exclusions and symlink rejection pass. |
| Disposable exact staged-context import/location smoke | Summary runtime imports without Quiz modules and validates all four variants; no Docker build/daemon/registry or remote transfer performed. |
| Fresh pypdf 7.1.1 original comparison, parent | Approved PDF hash and **26/26** original physical slots equal pinned snapshot. |
| Fresh independent pdfplumber 0.11.11 locations, parent | **11/11 nb**, **11/11 en** contributing passages locate on their original physical pages. Location evidence only. |

Initial full-suite execution inside the restricted sandbox reported 332 passed,
five existing loopback bind PermissionErrors and one IPv6 skip. Authorized execution
with local loopback access passed all 338 without product/test changes. The first
plain `uv` command also encountered the sandbox's default-cache denial, resolved by
the writable temporary cache. These environmental failures are retained rather than
reported as product defects. No automatic content repair/retry occurred.

The initial Unicode negative fixture expectation was corrected to use genuinely
intervening combining marks; the production normalizer was unchanged. Parent's en
Q1 grammar suggestion was applied, reread against original p4 and revalidated before
final hashes. See `quiz-quality.md` for first wording, correction/retest and complete
per-language semantic results. No known Quiz correctness/support defect remains.

## Review corrections and durable per-case evidence — 2026-12-05

Option uniqueness now compares NFC/collapsed-whitespace keys while retaining exact
serialized option text, using the same validator for candidate and accepted questions.
The filtered ten-to-nine test now checks that the reduced-set notice says nine usable
questions. Catalogue consistency wording explicitly separates mutable adjacent Quiz
hashes from independently pinned PDF/snapshot identity and semantic/editorial review.
Q8's actual prompt is factual recall; the appended classification correction preserves
the frozen inventory and ten-item denominators without changing any asset/key/source.

The implementation follow-up ran only the two affected Quiz modules: **90 passed**.
The parent then ran the full approved verification list: **344 backend cases passed**,
contract drift/lint/build passed, four Summary and two Quiz variants valid. No code
changed after that final full verification; later edits are evidence/status/log only.

[Sanitized durable per-case outcomes](story-2-1-test-results.json) preserve the executed
final full-run JUnit: `runStage` is `final full run` and all 344 outcomes are passed.
The parent independently matched every exported identity/outcome to JUnit. It records each test class/base function,
ordinal, hashed exact case identity and status only. Raw parameter values, hostname,
private paths, timestamps, captured output, failure messages and study content are
excluded. The hashes permit private case-identity comparison with JUnit without
publishing parameter contents. This keeps durable per-case results with the Story
rather than depending on the disposable local JUnit file.

## Exact implementation revision identities

The approved PDF/snapshot hashes are independently pinned in `demo_assets.py` and
recorded in the quality review. The following SHA-256 values identify the code,
generated contracts, catalogue and actual candidate bytes reviewed in this handoff.
The single Story commit subsequently binds the complete evidence together.

| File | SHA-256 |
| --- | --- |
| `backend/app/contracts.py` | `a200e014a2993ce4dce32bc8b5c7f1abf1fd2545500f213a565db1217cac9af7` |
| `backend/app/summary_validation.py` | `ed91940713c93dfcad14514b492f7a850a319bceff9fd8e36abc631db05f80cb` |
| `backend/app/quiz_validation.py` | `5644a9379fff0f24b59fe36caaa831f488529e61decd90fad7bad0d7ed0b8d4f` |
| `backend/app/quiz_assets.py` | `6ab257d64d7cedacada10afbc5e5d2b0a6757405d52ec026318429a6be3f84b5` |
| `backend/app/demo_assets.py` | `17084e94d42cf19e7a987730aa1f26104f2cf2659901abfc4b9c3cfe89075c70` |
| `scripts/export_contracts.py` | `b0739b90f96f52e1f680054c3c3c568ee24865ceaf9df28c2ea5ded0b3dfad8c` |
| `scripts/verify_quiz_data.py` | `e15e23c480f2c0b5baacaf956063358c385c66abff06a56312f49a603a998f5a` |
| `frontend/src/api/schema.json` | `703564af3ab5ff6da62a87980e0fed4d5ce2eeb0459b5acd3a15a2d9559b0586` |
| `frontend/src/api/types.ts` | `f722aac4ff52182b38dc7495bf10909ceb1c391db705f3028f9d738807401d1f` |
| `demo/assets/quiz-manifest.json` | `2f720382a3416ecc49926d7d315c7a46f8427f77af463631929c4db1f195437b` |
| `demo/assets/quizzes/nb.json` | `7664c9fc0e8be13b87913447210471910f7b9c77f548092cc2b3e2068554defb` |
| `demo/assets/quizzes/en.json` | `98302f1ece31eb9348d0228aa92df54aafe2cc7cb2a9b3e6c2e1727c00062f1d` |
| `demo/review/quiz-coverage.md` | `8582bcbc45e940fbe1e1eba45fe43d02d071681976572e40bee5ed979117c29b` |

Final sanitized per-case artifact SHA-256: `21e2362c4dc8756a8745a4e0c3ba5a92295c8da90c3f64fc3e830cf3eccd0cd0`.

## Scope and remaining acceptance

No external provider/model/token/billing/account call, real private key, cost-file
initialization, credentials, remote publication, extra endpoints or competing state
store were introduced. Fresh-process tests deny network access before target imports,
prevent cost-file reads/writes, compare no-key and synthetic-key outcomes, and verify
unchanged production/review/fixture bytes. Safe verifier failures expose only fixed
language/status labels, without study content, credentials, paths or tracebacks.

The optional Docker exact allowlist still contains only the existing Summary runtime;
shared imports and frontend generated contracts remain present and their hashes are
refreshed. Quiz modules/JSON stay excluded until the later practice consumer. The
staged smoke establishes import compatibility, not a new built-container/platform
claim. Earlier accepted/review/in-progress Epic 1 states and their evidence gaps are
unchanged; previous container evidence is not relabelled as a new image run.

Camilla's human source/answer review and the aggregate manual Epic 2 review remain
pending as instructed. Later Quiz request/confirmation/feedback UI, results/review/
restart and live model evaluation belong to their approved later stories. No current
accepted-content failure is hidden by a threshold or location-only success.

## Parent matrix audit and mandatory review outcome

All three required review layers completed. Every finding has an individual verdict
in the specification. Final fixes strengthen equivalent-option rejection and assert
the surviving count stated in the reduced-set notice, clarify catalogue consistency
and Q8 classification, and retain durable per-case evidence. No introduced defect
remains unresolved. Blind 7 and Edge 2 share one **pre-existing** unchanged file-reader
check/open race, reproduced only with owned temporary files; it is tracked in
[deferred work](deferred-work.md) and the owner's issues list. No remote/browser
exploit or production mutation is claimed.

| Frozen matrix row | Executed passing coverage (base test names; all parameter cases passed) |
| --- | --- |
| Language/detail, order/count/no score | `test_production_both_languages_both_summary_details_and_no_mutation`, `test_order_keys_counts_original_context_and_round_trip` |
| Whole malformed shape before sources | `test_whole_shape_rejected_before_any_source_checks`, `test_duplicate_json_keys_reject_before_filtering`; includes both new equivalent-option cases |
| Whole-question filtering/zero/reduced | `test_bad_reference_removes_whole_question_with_no_orphan_sources`, `test_empty_excerpt_is_source_failure_and_rolls_back_entire_question`, `test_zero_valid_fails_and_inputs_never_mutate`, `test_bad_reference_filters_whole_question_and_zero_usable_fails` |
| Original Unicode/whitespace/repetition | `test_unicode_original_boundaries`, `test_repeated_excerpt_skips_excluded_occurrence`, `test_partial_combining_and_changed_numbers_are_not_fuzzy` |
| Asset failures/safe outcomes | `test_selected_missing_has_no_fallback_and_nonzero_cli`, `test_wrong_language_rejects_selected_only`, `test_missing_tampered_shared_assets_reject_both`, `test_links_special_files_oversize_and_extra_catalogue_entries_reject`, `test_safe_failure_privacy` |
| Key/network/cost isolation | `test_fresh_process_no_key_synthetic_key_denied_network_and_cost_isolation` (valid/unavailable/invalid, each no-key and synthetic-key process) |

Spec status `done` records completed implementation/review; sprint Story 2.1 remains
`review` until aggregate human Epic 2 acceptance, as instructed. Epic 1 states and
all original source/Quiz asset bytes remain unchanged.

## Owner closure — 2026-12-06

Owner-reported manual functional acceptance and requested Epic closure are recorded in [Epic 2 acceptance](epic-2-acceptance-2026-12-06.md). Sprint Epic 2/Stories 2.1–2.3 are done by that decision; earlier pending aggregate wording above is historical. Unreported platform/accessibility/human factual-review evidence remains unverified, not inferred from functional approval.
