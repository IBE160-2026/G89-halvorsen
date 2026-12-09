---
title: '4.5 — Complete study requests and local transfer eligibility'
type: 'feature'
created: '2026-12-09'
status: 'done'
baseline_commit: '5c09433e1a25cd3b0c5caac6ec72d7900fa653d3'
route: 'dispatch'
story_key: '4-5-prepare-complete-study-requests-and-block-unverified-externa'
review_loop_iteration: 0
context:
  - '{project-root}/_bmad-output/implementation-artifacts/epic-4-context.md'
  - '{project-root}/_bmad-output/planning-artifacts/epics-drafts/story-4-5.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** SourceReady lacks complete-request construction and local eligibility checks.

**Approach:** Add an internal builder/gate, ephemeral owned plans and offline tests. All seven canonical Story 4.5 acceptance blocks remain binding.

## Boundaries & Constraints

**Always:** Bind exact immutable body/schema/configuration, function/settings and accepted scope to current parent-owned session/attempt. Check lease without renewal, current-upload acknowledgement and snapshot identity. Same-session retry/function changes reuse acknowledgement; new sessions do not. Browser/PDF/worker flags confer no authority.

Include ALL eligible original-language spans with authoritative 1-based physical-page boundaries/excluded gaps. Separate canonical instructions/schema from hostile document data. Summary uses selected level; cards/Quiz ignore level, normally ten grounded varied items (fewer when justified); Quiz has four options, one key and wrong-answer explanation. Require original quotations/pages and separate contributing references; location proves no factual quality.

Require confirmed service/upstream/account/material-policy/parameter evidence applicable to exact revisions. Fixed provisional route/model; no fallback/tools/retry/repair. Require verified complete-request counting/bounding for actual protocol, including schema/markers/instructions, output8192 and all reasoning/context dimensions. Separately enforce 100,000 retained code points; characters/unverified tokenizers prove no fit. No cutting or external token check. Consume the later owning120-second deadline without resetting it.

Verify every billed dimension with exact/upward arithmetic and adopted rate ceilings; bound must fit conditional US$0.35. Provider lifetime/no-reset US$5 proof and local accounting remain admission requirements. Eligibility never reserves or permits transfer. Later owner rechecks exact plan/configuration/ack and atomically reserves via4.4 before transfer; accounting receives numbers only.

Release owned content on replacement/end/expiry; preserve accepted work. No content/history/technical policy logs or learner messages. Saved flows bypass preflight/credentials/accounting. Fixtures never establish real verification; unknown/changed evidence blocks.

**Never:** Outbound/account/token checks, real ledger/key/account setup, spending/transfer authority, source selection/translation/OCR/retrieval/chunking/padding, Summary-as-source, automatic continuation, new browser endpoint/mode/key/consent screen or push. One local commit with logs; grouped manual Epic review.

## I/O & Edge-Case Matrix

| Given | When | Then |
|---|---|---|
| Accepted scope and owned fixture facts | Build eight variants | Full scope/schema and correct language/level |
| Hostile text, excluded gaps, multiple pages | Serialize | Inert boundaries; no app-added paths/keys/IDs/progress |
| Missing/cross-session ack, stale/ended/expired/replaced source | Prepare/recheck | Safe rejection; no lease renewal or revived state |
| Unknown/changed route/account/policy/parameters/count proof | Check | Block without external lookup or substitution |
| Retained/context/output boundaries | Count complete request | Fit or block; include overhead/reasoning, no cutting |
| Rates/other charges/seed limits or stale funds observations | Cost check | Conservative bound or block; no reservation permission |
| Mutable/mismatched/superseded plan | Recheck/end | Reject and release owner-held content |
| Saved learning/status/navigation | Use normally | No preflight-driven call, ledger access or practice loss |

</frozen-after-approval>

## Code Map

- `backend/app/source_policy.py`: validate immutable scope/original spans; avoid legacy PageSnapshot limits.
- `backend/app/contracts.py`: canonical Summary/Quiz/FlashcardCandidate schemas; no new output family/browser export.
- `backend/app/sessions.py`: `_live`, `_lock`, `_Preparation.scope/registration`, settings/invalidation. Internal owner methods only; lazy dependency preserves saved startup.
- `backend/app/budget.py`: numeric constants/arithmetic only, no ledger/plan calls.
- `.dockerignore`, `deployment/context-files.json`: exact source hashes; reuse no-key/no-ledger regressions.

## Tasks & Acceptance

- [x] `backend/app/preflight.py`: internal plan/evidence/outcome contract, canonical request, revision binding and complete context/cost checks; default real configuration blocked.
- [x] `backend/app/sessions.py`: owned attempt/ack/scope/deadline checks, supersession/cleanup; no saved-flow changes.
- [x] `backend/tests/test_preflight.py`: all variants/matrix rows, hostile data and complete bounds with synthetic evidence and denied networking/accounting.
- [x] `backend/tests/test_preflight_sessions.py`: ack reuse/isolation, stale/end/expiry, cleanup/log privacy and accepted-state preservation.
- [x] `README.md`, `.dockerignore`, `deployment/context-files.json`, dated evidence/sprint/spec/log: operator checklist, fixture provenance/remaining gates, mandatory review and one commit.

**Acceptance:** Given owned fixtures, when local checks run, then all canonical obligations pass without provider/ledger interaction. Given unavailable real verification, when preparing live eligibility, then safe blocking preserves the active session and accepted work.

## Implementation Notes

Canonical immutable JSON includes every eligible original-language span and exact
physical boundaries plus canonical candidate schema; no source filtering/translation.
Strict configuration/evidence/count records bind exact revisions and hashes. Default
real configuration is disabled. Synthetic eligibility is explicitly marked and grants
no transfer/reservation. Owner tickets have no content; rechecks rebuild the body and
compare scope/ack/settings/evidence. Late foreign tickets cannot clear newer plans.
Cleanup and configuration invalidation discard owner-held content; saved startup
uses lazy imports and bypasses preflight/accounting. No new browser API or transport.
333 affected tests and four fresh-process no-key controls passed before review.
Final consolidated 238 checks passed after review, covering every frozen matrix row. Exact 62-file staged fresh-process harness
blocks networking/ledger access and observes blocked real defaults. No new image,
actual provider proof or native-platform parity is claimed. Mandatory review is complete, verified patches pass and no new finding is deferred.
See [final evidence](story-4-5-verification-2026-12-09.md).

## Spec Change Log

## Review Triage Log

All three required layers reported before triage. Each finding is retained;
verified internal patches preserve frozen intent and expose no browser surface.

| ID | Layer | Verdict | Evidence and route |
|---|---|---|---|
| B1 | Blind | medium | `validate_scope` can raise PdfFailure while validating a malformed original map, outside the owner handlers' caught types. The required malformed-snapshot boundary needs safe outcomes. Patch both catches and a page-map regression with valid owner IDs. |
| B2 | Blind | medium | Recheck validates lease before reconstruction and uses one earlier clock for eligibility. Reconstruction/checking can cross lease or generation expiry. Patch final owner/time checks and advancing-clock regressions. |
| B3 | Blind | medium | Prepare hashes evidence after checking its expiry; final publication checks only lease/generation deadline. Evidence expiring during this work can retain an eligible ticket. Patch final evidence validity. |
| B4 | Blind | low | Private slot lacks evidence expiry, so observed expired facts retain an obsolete body until later generation expiry/recheck. Extend existing observed-expiry cleanup with the stored evidence deadline. Patch. |
| B5 | Blind | medium | Replacement evidence is passed to recursive asdict before primitive validation; cyclic malformed fields can escape RecursionError instead of the required safe rejection. Validate before hashing and test. Patch. |
| B6 | Blind | medium | Missing financial observations silently use defaults (zero usage/other charges and adopted rates), despite requiring verified complete monetary inputs. Require explicit numeric evidence; fixture values stay explicit. Patch. |
| B7 | Blind | medium | Current clock tests expire before operations, so they cannot detect B2/B3 crossing construction/hash/check boundaries. Add targeted advancing-clock coverage. Patch tests. |
| B8 | Blind | false | Existing parametrized FACTS tests already cover `count-method` unknown/blocked while its reference matches CountProof.method_revision. The separate changed-method test verifies binding, not independent audit. Module docstring explicitly trusts server-operator evidence; no independent provider verification is claimed. Reject; clarify that trust boundary in operator prose without inventing a verifier. |
| E1 | Edge | medium | Same evidence-expiry publication root as B3: hashing occurs after initial eligibility and before retention. Group with B3 for final current-time evidence checks. Patch. |
| V1 | Verification | medium | Pre-verified gap: changed configurations hit fingerprint mismatch before disabled/fixed-destination gates. Add otherwise valid matching records for disabled/service/model/upstream cases and owner no-ticket assertions. Patch tests. |
| V2 | Verification | medium | Pre-verified gap: equal included-output/reasoning rates mask omission of the higher reasoning rate. Add unequal-rate exact bound and conditional-seed rejection. Patch tests. |
| R1 | Root | medium | Root reproduced owned Plan.deadline=None escaping TypeError in `_live` before recheck's safe boundary. Required malformed-plan rejection must apply at owner access too; clear invalid metadata safely without eager saved-path imports. Patch/test. |
| R2 | Root | low | Parametrized offline guard denies TCP connect but leaves DNS/connect_ex/UDP unguarded; staged fresh-process audit already denies all networking. Extend the parameterized guard directly so future accidental external checks cannot precede a caught connection error. No actual traffic observed. Patch fixture. |

B3/E1 share the same publication-time evidence root. Clock coverage supports the
related time patches; other findings remain separate causes. No intent gap, public
API addition or new deferred finding. Real verification and transport remain blocked.

Patch outcome: safe malformed-data rejection, final ownership/time checks, observed
evidence-expiry cleanup, mandatory numeric observations and independent guard/cost
tests are verified. The matrix maps to `test_preflight.py`,
`test_preflight_sessions.py` and the staged-context harness; each covering test ran
in the final 238-pass command. No new deferred finding. Frozen intent is unchanged.

## Verification

Run preflight/lifecycle and affected session/no-key/no-ledger/schema/context tests. Deny network/ledger operations. Reuse unaffected evidence; record missing real/provider/platform proof without claiming live readiness.
