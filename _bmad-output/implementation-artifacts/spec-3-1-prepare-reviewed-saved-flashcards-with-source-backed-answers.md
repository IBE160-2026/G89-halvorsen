---
title: '3.1 — Reviewed saved Flashcards'
type: 'feature'
created: '2026-12-07'
status: 'done'
baseline_commit: 'ca1604007279eaa2e4a2122af5acffc6b8b323c4'
route: 'dispatch'
story_key: '3-1-prepare-reviewed-saved-flashcards-with-source-backed-answers'
review_loop_iteration: 0
context:
  - '{project-root}/_bmad-output/implementation-artifacts/epic-3-context.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The saved demo lacks accepted bilingual Flashcards for later recall practice.

**Approach:** Prepare normally ten cards per language, contracts and verification against approved edition 2. All six Story 3.1 blocks in `epics.md` remain binding.

## Boundaries & Constraints

**Always:** Reuse approved PDF/snapshot/exclusions. Freeze inventory before authoring/scoring. Review all fronts/answers, language, clarity, coverage/repetition, references and joint support against the original. Per-language correctness/support/same-card joint thresholds: ≥9/10 or all for smaller sets; all locations pass. Correct/retest every defect. Record owner/use/access/deletion conditions, revisions and defects/retests outside logs. Separate editorial/location/human evidence; retain existing gaps.

Validate whole shape before filtering; invalid references remove whole cards transactionally. Publish only nonempty subsets with original sources, actual counts/notices. Authenticate/revalidate each load, independent of Summary detail. App owns accepted IDs/counts; sources belong to answers.

**Never:** Author cards during planning; change source scope; add UI/endpoints/stores, scores/ratings/history, Quiz keys/options or workers/infrastructure. No provider/token/billing/key/cost access, repair/refill/retry/fallback, synthetic final assets or executable markup. Preserve Summary/Quiz. One local Story commit includes logs; no extra commit/push. Manual Epic 3 review follows all stories; no learning-gain claims.

## I/O & Edge-Case Matrix

| Input/state | Required result |
|---|---|
| nb/en, either detail | Same ordered language set, answer sources/count/notices; no practice state |
| Bad shape/types/bounds/authority or duplicate JSON keys | Reject whole reply before source checks |
| Empty excerpt/missing-page/nonmatching/excluded source, also among valid ones | Drop whole card; no orphan sources/notices; reduced set warns with actual count; zero fails |
| Unicode/whitespace/repeated excerpts | Exact then NFC/whitespace only; original highlights; no fuzzy/compatibility/case/number/punctuation edits |
| Missing/tampered/wrong-language assets, links/special files | Safe typed unavailable/invalid; nonzero CLI, no fallback/content/path dumps |
| No key/synthetic key, denied network | Identical results; no key/cost access/mutation; inert markup |

</frozen-after-approval>

## Code Map

- `backend/app/contracts.py`: sole schema owner; reuse source/coherence primitives. Empty excerpts fail sources; malformed fields reject whole replies.
- `backend/app/summary_validation.py`: reuse transactional `SourceResolver.resolve` unchanged.
- `backend/app/demo_assets.py`: pinned `load_document`, bounded `_read_json`, same-buffer hash/parse. Existing reader race remains tracked.
- `backend/app/quiz_{validation,assets}.py`: reuse patterns; hashes do not certify editorial correctness.

## Tasks & Acceptance

**Execution:**

- [x] `demo/review/flashcard-{coverage,quality}.md`, `permissions.md`: freeze inventory; record original review/revisions/conditions/limits.
- [x] `backend/app/contracts.py`: bounded candidate/accepted/catalogue/outcome models.
- [x] `backend/app/flashcard_validation.py`: shape validation, per-card resolver transactions/notices.
- [x] `demo/assets/flashcards/{nb,en}.json`, `flashcard-manifest.json`, `backend/app/flashcard_assets.py`: author approved-source sets; authenticated language-specific loading.
- [x] `scripts/verify_flashcard_data.py`, `README.md`: independent safe verifier.
- [x] `scripts/export_contracts.py`, `frontend/src/api/{schema.json,types.ts}`: register/regenerate.
- [x] `backend/tests/test_flashcard_{validation,data}.py`, `backend/tests/fixtures/flashcards/`: labelled matrix/bounds/ordering/rollback/revalidation/isolation tests.
- [x] `.dockerignore`, `Dockerfile`, `deployment/context-files.json`, `backend/tests/test_container_context.py`: five new runtime files, reviewed hashes/counts, staged import/loading/exclusion checks.
- [x] `_bmad-output/implementation-artifacts/{sprint-status.yaml,story-3-1-verification-2026-12-07.md}`, this spec, `.logs/camilla-halvorsen/`: six-block evidence/manual follow-up; single commit after Build review.

**Acceptance Criteria:**

- Given approved material, when verified, then all six blocks have evidence and human gaps remain explicit.
- Given existing behavior, when shared contracts/packaging change, then regressions pass with earlier acceptance states preserved.

## Implementation Notes

- 2026-12-07: Camilla approved the specification and implementation. Leave changes uncommitted for parent Build review; parent owns the single Story commit including session log.

## Spec Change Log

## Review Triage Log

| Finding | Verdict / route | Evidence and disposition |
|---|---|---|
| Blind 1: document override | low / patch | The helper accepts an unchecked supplied document; current load_flashcards never supplies it. Remove the unused argument to keep future adapters on pinned loading. |
| Blind 2: duplicate answer source IDs | false / reject | Resolver deduplicates source records while preserving reference ordering; no card UI/source controls are introduced here. No current consumer creates duplicate controls; duplicate references retain correct associations. |
| Blind 3: accepted aggregate text | false / reject | accept_flashcards revalidates the complete candidate and its 24,000-character bound before constructing output. No current loader decodes arbitrary accepted DTOs as an acceptance bypass. |
| Blind 4: accepted notices | false / reject | The sole publishing path derives required disclosures and actual-count reduced notices unconditionally; every load reruns acceptance. Direct DTO construction is not content acceptance. |
| Blind 5: whitespace schema | low / patch | Python rejects whitespace-only fields but exported schemas omit this constraint. Add non-whitespace patterns without changing accepted text. |
| Blind 6: credential-access audit | low / reject | Test instrumentation does not guard every environment/credential access. Production imports were traced: no environment lookup, credential-file read or provider import occurs. Additional hypothetical guards add complexity without a demonstrated access path; evidence is scoped to these traced operations. |
| Blind 7: datagram audit | low / reject | Harness does not intercept every socket method. The CLI/loader/validator and their imports contain no sendto/sendmsg or outbound call; denied connect/DNS verifies the exercised path, not universal process confinement. No universal outbound guarantee is inferred. |
| Blind 8: Summary directory dependency | low / reject | load_document deliberately authenticates the shared approved dataset. Missing/unexpected Summary files damage that baseline and safely fail; decoupling it would change pre-existing shared behavior for an uncommon local corruption case. |
| Blind 9: stale issues | low / patch | The planning entry still awaits already granted approval; close it and retain the current manual-evidence follow-up. |
| Blind 10: README paths | low / patch | Two filenames lack working evidence links; directly link all three files. |
| Verification 1: answer preservation | medium / patch | Pre-verified mutation replaced every answer with incorrect text while all 80 tests passed. Assert distinct retained front/answer values and associations before/after filtering. |

Edge-case layer returned no findings. No new deferred issue; existing shared-reader race remains in its prior tracking record.


## Verification

- `uv run --locked pytest backend/tests`
- `uv run --locked python scripts/check_contracts.py`
- `npm --prefix frontend run lint`
- `npm --prefix frontend run build`
- `uv run --locked python scripts/verify_demo_data.py`
- `uv run --locked python scripts/verify_quiz_data.py`
- `uv run --locked python scripts/verify_flashcard_data.py`
- `uv run --locked python scripts/docker_demo.py verify-context`

Expect passing checks and four Summary/two Quiz/two card variants. Review originals separately from locations. Check changed Docker COPY/loading; broaden browser/container tests where affected.


### Implementation verification — 2026-12-07

All implementation/data/review tasks are prepared. 452 backend tests pass; schema,
frontend lint/build, four Summary/two Quiz/two Flashcards variants and exact 53-file
context verification pass. See `story-3-1-verification-2026-12-07.md` and
`demo/review/flashcard-quality.md` for exact revisions, six-block traceability,
first defects/retests and separated editorial/location/human evidence. Last task
remains unchecked pending parent Build review and the required single Story commit
including session log. Changes remain uncommitted; no push. Manual Epic 3 review,
human original-PDF sign-off and existing platform/accessibility/reader-race gaps
remain explicit.

### Final parent audit — 2026-12-07

Read the staged implementation diff and review fixes. All three review layers completed; individual verdicts appear above. Every matrix row is covered by executed passing cases in the final 454-case suite: production language/detail selection; whole-shape/duplicate-key rejection; invalid-source rollback/reduced/zero cases; Unicode original boundaries; asset rejection/privacy; fresh-process isolation and inert markup. Final contract/lint/build, all eight saved variants and 53-file context checks pass. No introduced deferred finding. Human acceptance stays pending in sprint review. Single local Story commit includes session log; no push.
