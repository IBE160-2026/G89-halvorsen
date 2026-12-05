---
title: '2.1 — Reviewed saved Quiz sets'
type: 'feature'
created: '2026-12-04'
status: 'done'
route: 'dispatch'
story_key: '2-1-prepare-reviewed-saved-quiz-sets-with-strict-structure-and-s'
review_loop_iteration: 0
baseline_commit: 'db2d1d569577ec033c7e78c0654232ab3d909ad0'
context:
  - '{project-root}/_bmad-output/implementation-artifacts/epic-2-context.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The saved demo lacks accepted bilingual Quiz material.

**Approach:** Prepare normally ten questions per language, canonical contracts, reusable acceptance and local verification against the approved original.

## Boundaries & Constraints

**Always:** Preserve all six canonical Story 2.1 blocks in `epics.md`. Reuse approved edition 2 and its independently pinned snapshot, physical slots, eligibility/exclusions and original-language sources. Existing approval plus this request authorizes Quiz preparation; extend recorded evidence/use conditions without new publication/provider authority. Freeze the full review inventory before authoring/scoring. Review every question, four options, unique key, explanation and contributing/combined source support per language. Apply the existing same-item correctness/support thresholds, at least 9/10 or all if fewer; correct/retest known defects regardless of threshold. Separate Codex editorial judgments, location checks and pending human acceptance.

Validate the whole shape before filtering. Reuse exact-then-NFC/whitespace matching and original highlights. Any bad reference removes its entire question; publish only a nonempty valid subset, actual count and honest notices atomically. Zero valid fails. Freeze ordered questions/options and strict zero-based keys; application owns accepted identities/settings/counts. Both Summary levels reuse the selected-language set. Bound text/references/context; rejected items leave no sources/notices. Authenticate bytes and revalidate every load.

**Never:** Add practice UI, endpoints/session stores, scoring/history, PDF workers, external calls, credentials/cost access, automatic repair/refill/retry, fallback languages, synthetic final assets or active markup. Preserve Summary behavior and existing Epic 1 evidence gaps. Aggregate manual Epic 2 review remains pending. One local Story commit includes logs; no extra log commits or push.

## I/O & Edge-Case Matrix

| Input/state | Required result |
|---|---|
| nb/en, either detail | Matching set, ordered questions/explanations/original sources, actual count; no score |
| Malformed fields/types/bounds/options/key/duplicate JSON | Reject whole reply before source checks; safe typed failure |
| Wrong/empty/excluded/page-mismatched reference, including one among several | Remove entire question; reduced nonempty subset gets notice; zero valid fails |
| Unicode/whitespace/repeated excerpts | Original highlight boundaries; no fuzzy/case/number changes |
| Missing/tampered/wrong-language assets, symlink/special files | Unavailable/invalid outcome without fallback or content/path dumps |
| No key/synthetic key, denied network | Same results; unchanged assets/costs |

</frozen-after-approval>

## Code Map

- `backend/app/contracts.py`: sole strict contract authority; reuse references/sources.
- `backend/app/summary_validation.py`: share `_locate`, normalization and bounded resolution transactionally; preserve Summary all-or-nothing semantics.
- `backend/app/demo_assets.py`: reuse pinned `load_document` and bounded duplicate-key-safe same-buffer reads/hashes; preserve four Summary verifier statuses.
- Existing schema generator derives frontend types. Docker context is an exact allowlist: preserve existing Summary imports; package Quiz runtime with its later consumer.

## Tasks & Acceptance

- [x] `demo/review/quiz-{coverage,quality}.md`, `permissions.md`: freeze expectations; record every key/claim/reference, exact revisions, original-PDF comparisons, defects/retests and human-review limits.
- [x] `backend/app/contracts.py`: bounded Quiz candidate/accepted/catalogue/outcome contracts; no score.
- [x] `backend/app/summary_validation.py`, `quiz_validation.py`: shared resolver, whole-shape validation, transactional question filtering and resource limits.
- [x] `demo/assets/quizzes/{nb,en}.json`, `quiz-manifest.json`, `backend/app/quiz_assets.py`: approved-source sets and authenticated, language-specific loading/revalidation.
- [x] `scripts/verify_quiz_data.py`, `README.md`: independent safe two-language verifier, nonzero failures.
- [x] `scripts/export_contracts.py`, `frontend/src/api/{schema.json,types.ts}`: regenerate from backend.
- [x] `backend/tests/test_quiz_{validation,data}.py`, `backend/tests/fixtures/quiz/`: owned labelled matrix fixtures, ordering/bounds, source rollback, Unicode, tampering, privacy and fresh-process key/network/cost isolation; retain Summary regressions.
- [x] Sprint/spec/verification documents and `.logs/camilla-halvorsen/`: actual results and pending manual Epic 2 review documented. Parent audited all six matrix rows against passing JUnit cases and read the staged diff; the single Story commit follows mandatory Build review.

**Acceptance Criteria:**
- Given approved source material, when both sets undergo implementation/editorial checks, then all six canonical blocks have traceable evidence and human acceptance remains explicitly pending.
- Given current Summary/session/source behavior, when shared code changes, then relevant regressions pass without changing earlier formal acceptance states.

## Implementation Notes

- 2026-12-04: Camilla explicitly approved this specification and implementation. Preserve the frozen block verbatim. The parent Build agent performs final review, log reconciliation and the single local Story commit after all checks; implementation handoff must leave changes uncommitted. Existing dirty files are this approved planning/context/session-log work, not unrelated user changes. Use Norwegian conversation and English product/technical documents per the recorded user language preference.

## Spec Change Log

- 2026-12-05: No frozen intent/boundary/matrix changes. Implementation follows the approved scope; empty bounded Quiz excerpts are source failures while malformed excerpt fields remain whole-shape failures.

## Review Triage Log

| Finding | Verdict / route | Verified evidence and disposition |
| --- | --- | --- |
| Blind 1 — equivalent options | medium / patch | An owned candidate with `First` and `First ` was accepted. Compare NFC/collapsed-whitespace keys without rewriting output, and test whitespace/canonical-equivalence duplicates. |
| Blind 2 — accepted DTO text bound | false / reject | Every production accepted bundle comes from `accept_quiz`, which revalidates the complete `QuizCandidate` and its 24,000-character bound before building the DTO. No current caller decodes arbitrary accepted data as an acceptance bypass; direct DTO construction is not source/content acceptance. |
| Blind 3 — accepted DTO notice coherence | false / reject | `accept_quiz` unconditionally supplies saved/location disclosures and adds reduced-set when the actual count is below ten; the loader always reruns it. No caller passes a manually assembled DTO to a consumer. Direct construction does not reproduce missing notices on this data path. |
| Blind 4 — accepted DTO highlights | false / reject | `_locate` rejects empty excerpts and returns a nonempty eligible span; `SourceResolver` constructs the highlighted original segment before any result can publish. No current runtime caller treats direct DTO decoding as reference acceptance. |
| Blind 5 — editable Quiz catalogue | low / patch documentation | Rebinding a locally edited catalogue can make structurally/location-valid new text pass, as the deliberate false-claim test already shows. Clarify that catalogue consistency is not independent editorial certification; only PDF/snapshot identity is independently pinned. Recorded Git revisions and separate semantic review remain required. |
| Blind 6 — Summary-directory coupling | low / reject | `load_document` deliberately checks the existing approved dataset, including its Summary catalogue. Removing its directory or inserting unexpected assets does invalidate the shared baseline; a decoupling refactor for a manually damaged developer tree is disproportionate to this rare local-verifier case. No normal approved dataset is blocked. |
| Blind 7 — check/open filesystem race | medium / defer | An owned temporary-file swap in `Path.open` reproduced symlink acceptance. The exact `_read_bytes` implementation predates this Story and is unchanged; track descriptor-safe shared reading separately. No current production file was modified by the probe. Shared root cause with Edge 2. |
| Blind 8 — Q9 distractor difficulty | maybe-false / reject | Correctness, unique key, relevance and two-passage support pass independent original review. The proposed assessment weakness would require learner/item analysis to establish; wording length alone does not establish a failed understanding assessment. Any remaining concern is pedagogical polish, not an unverified medium/high defect. |
| Blind 9 — Q8 classification | low / patch documentation | The finalized prompt directly recalls Sensing. Preserve the frozen inventory/denominator and append a post-authoring classification correction; change no prompt, key or source. |
| Blind 10 — temporary per-case evidence | low / patch | The JUnit file is temporary. Preserve a sanitized durable case/outcome inventory from final verification, without machine identity, private paths, output or study content. |
| Edge 1 — dangling ancestor status | low / reject | An owned dangling ancestor produces unavailable instead of invalid. Both are safe non-success states allowed by the frozen matrix; no file is accepted. This rare misconfiguration does not justify adding another ancestor guard solely to refine its status label. |
| Edge 2 — selected file swap | medium / defer | The same owned swap reproduces the pre-existing `_read_bytes` check/open race. File hashing/parsing still share one buffer, but a path replacement can evade the earlier file-type check; grouped with Blind 7 for one shared-reader follow-up. |
| Verification 1 — reduced-notice count | medium / patch | Pre-verified mutation changed the displayed surviving count to ten with all 84 Quiz tests still green. Add an assertion for nine usable questions in the existing filtered-ten-to-nine case. |

## Verification

- `uv run --locked pytest backend/tests`
- `uv run --locked python scripts/check_contracts.py`
- `npm --prefix frontend run lint`
- `npm --prefix frontend run build`
- `uv run --locked python scripts/verify_demo_data.py`
- `uv run --locked python scripts/verify_quiz_data.py`

Expect passing regressions/drift/lint/build, four valid Summary variants and two valid Quiz variants. Independently compare every actual question/key/explanation/reference against the original PDF; location checks alone prove no factual acceptance. Run targeted browser/container regression if shared changes affect those paths.


### Implementation results — 2026-12-05

- 338 backend tests passed; 84 new owned Quiz matrix tests. Full per-case JUnit: `/private/tmp/story-2-1-tests.xml`.
- Contract drift, frontend lint/build, four Summary variants and both ten-question Quiz variants passed.
- Targeted browser regressions: 11 Source-panel + four real approved Summary language/detail journeys passed. Exact existing 42-file Docker context and staged Summary import/validation passed; Quiz runtime packaging stays with its later consumer.
- Original comparison: 26/26 slots; independent pdfplumber locations 11/11 per language. Two Codex editorial passes reviewed every actual item/option/key/explanation/reference and Q9 combined support: correctness/support/joint 10/10 each language. Minor en Q1 wording corrected and retested; Unicode fixture expectation corrected without production normalizer changes.
- [Complete six-block traceability, exact revisions and actual results](story-2-1-verification-2026-12-05.md); [editorial review](../../demo/review/quiz-quality.md). Human source/answer acceptance and aggregate manual Epic 2 review remain pending; earlier Epic 1 gaps/states unchanged.
- Implementation handed to parent Build review without commit/push. Parent owns final review/log reconciliation and the single local Story commit.

### Final Build review and verification — 2026-12-05

All three required review layers completed; every finding has an individual verdict above. Equivalent-option validation, the reduced-count assertion, catalogue/classification documentation and durable sanitized test evidence were corrected. The pre-existing shared file check/open race is recorded once in [deferred work](deferred-work.md); no unresolved introduced defect remains.

Final post-patch verification: **344/344 backend cases passed**, including **90 Quiz cases** (58 validation, 32 data), with no skips/errors/failures. Contract drift, frontend lint/build and all six saved-data variants pass. The unchanged source-panel/real-journey browser evidence remains 15 passing cases; no new UI/browser branch was introduced by the small Quiz uniqueness correction. [Durable final per-case outcomes](story-2-1-test-results.json) retain sanitized identities and statuses. The approved frozen block, original PDF/snapshot and both Quiz asset hashes remain unchanged.

Implementation/specification completion is `done`; formal sprint Story 2.1 stays `review` for the explicitly deferred aggregate human Epic 2 acceptance. All documentation and the session log are included with the implementation in one local conventional Story commit; no push.
