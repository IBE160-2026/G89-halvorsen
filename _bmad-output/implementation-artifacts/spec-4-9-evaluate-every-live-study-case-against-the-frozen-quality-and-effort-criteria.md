---
title: '4.9 Prepare the full evaluation handoff without bypassing Story 4.8'
type: 'feature'
created: '2026-12-12'
status: 'done'
route: 'dispatch'
baseline_commit: '8bc916409bd461854a9ae0c69f8a67c5169ff47e'
review_loop_iteration: 0
story_key: '4-9-evaluate-every-live-study-case-against-the-frozen-quality-an'
scope: 'local-preparation-only'
execution_status: 'blocked-by-incomplete-story-4-8'
context: []
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

Start Story4.9 with an honest, reviewable full-evaluation handoff. Story4.8 remains
incomplete: its Summary attempt failed HTTP400 INVALID_ARGUMENT, the offline schema
repair has no new provider acceptance, actual cost remains unknown with US$0.35
held, and live Summary/Quiz/Flashcards, quality/practice observations, calibration
and protocol freeze remain blocked. Do not convert reviewed implementation into
completed pilot evidence or infer the remote error's precise cause.

This increment prepares the result record, compact report and integrity checks
locally. It does not execute or complete the canonical full evaluation. Preserve
all seven canonical4.9 acceptance blocks as pending obligations, with owner/actions.

## Boundaries & Constraints

**Always:** Reuse the existing24-case manifest:12 separate-session Summary cases
(T1–T3 × nb/en × brief/detailed),6 Flashcards and6 Quiz cases (T1–T3 × nb/en).
The fresh prerequisite Summaries for practice make36 initial full-evaluation
attempts; they are not24 automatically authorised calls. The separate six-page
pilot replaces no original full-case T1. Existing original-T1/T2/T3 permissions,
source/frozen-map revisions, upload/ack/snapshot, protocol/configuration, per-attempt
approval and verified maximum-cost bindings remain unresolved.

Keep Brief5/Detailed5+3, every Summary factual claim, same-item correctness/support/
joint9/10-or-all and every displayed location. Smaller sets require all-pass;
zero/malformed/stopped cases cannot pass. No output-selected expectations/samples.
SM-6 tasks/target must be frozen before scoring, counting reading/review/corrections/
failures/recovery and exposure/order/environment/usefulness/friction. Unknowns stay
null/unverified; no speedup or learning claim.

All24 case results initially remain blocked with null observations/scores/evidence.
Keep the last reported2/4 pilot calls used,2 remaining and US$0.35 hold separate
from unverified actual cost/current allowance. Pilot permission never authorises4.9.
Preserve US$5 lifetime limits/8192 output/US$0.35 seed; no inferred full-matrix bound.

**Never:** API/account/token/model calls, credential/private-PDF/output/account/
ledger access, running the app/pilot/timing exercise, retries, hold release/reset,
source inspection or transfer, source cutting, model/route changes, new batching/
test platform/model judge, changed thresholds, privacy permission expansion, push,
Story4.8 completion or unverified quality/platform/UX PASS. No backend/runtime change.

## I/O & Edge-Case Matrix

| State | Expected record/check behavior |
|---|---|
| Current incomplete4.8 | Every full case blocked; identify dependency, owner/action; all observed scores/evidence null |
| Missing/duplicate/extra case or altered settings | Reject report integrity; preserve exact12+6+6 manifest |
| PASS or numeric score without pilot/freeze/authority | Reject the preparatory record; do not manufacture evidence |
| Missing timing or unknown cost | Unverified/blocked, never zero/free/faster; no execution authority |

</frozen-after-approval>

## Code Map

- `evaluation/epic-4/{cases.json,protocol.md,pilot-plan.md,readiness.md}` supplies
  case IDs/36 attempts, rubric, failure/repair facts and unresolved gates.
- `evaluation/epic-4/check_integrity.py` is the stdlib-only metadata/link checker;
  extend it, without app/private imports. New records reference existing case IDs.
- Existing4.8 local specs being done or sprint review never proves pilot acceptance.

## Tasks & Acceptance

- [x] `evaluation/epic-4/full-evaluation-results.json` — versioned24-case blocked
  record; output/revision/evidence/defects, Summary coverage/factual/language/location,
  practice original/usable/sample/correctness/support/joint/location values null.
- [x] `evaluation/epic-4/full-evaluation.md` — compact24-cell status report,
  seven-block traceability,36-attempt inventory, separate blocked SM-6 measurement
  sheet, inherited4.8 failure/hold/permission/freeze gates and concrete owners/actions.
- [x] `evaluation/epic-4/check_integrity.py` — verify complete unique case linkage,
  fixed settings, blocked/unscored/unauthorised preparation, links and no fabricated
  timing/cost/quality evidence. Static success proves record integrity only.
- [x] `backend/tests/test_full_evaluation_records.py` — synthetic positive and
  matrix-row rejection cases; no app/service/private reads or real test results.
- [x] `evaluation/epic-4/readiness.md`, `README.md`, spec/sprint/session log — link
  preparation separately from completed evaluation; preserve4.8 incompleteness and
  all actual live/testing/API-failure documentation, with no new observed PASS.

Given unchanged manifest and absent completed pilot/freeze, when the report is
prepared and checked, then all24 cells remain blocked and all observations null.
Given altered case inventory, unsupported PASS, score or timing, when checked,
then integrity fails. Given this increment is reviewed, when statuses are saved,
then only local preparation may be complete; canonical4.9 execution stays blocked.

## Implementation Notes

No intent gaps; prerequisites are known blockers, not waivers. Dispatch introduces
a result contract consumed by report/checker/tests across five artifacts and handoff
links. Checkpoint1 approves preparation only, never full execution. Planning context:
`3fad71abf9b134317bb10d22ab4cabac9b7b1116`.

## Verification

- `python3 evaluation/epic-4/check_integrity.py` — exact inventory/link/blocked-record
  integrity only, with no application/private import or outbound operation.
- `.venv/bin/python -m pytest backend/tests/test_full_evaluation_records.py -q` —
  only synthetic metadata regressions. Reuse prior app/schema results; do not rerun
  browser/container/provider suites. Complete mandatory BMAD reviews after approval.

## Implementation record — 12 December 2026

Local preparation is implemented and ready for review only. The versioned public
result contract keeps all 24 cases blocked/unscored/unauthorised with null observed
fields; the compact report links all 36 initial attempts and seven pending canonical
blocks, owners/actions and separate blocked SM-6 sheet. README/readiness distinguish
this handoff from completed evaluation and retain all inherited live failure facts.
The checker validates exact linkage/settings, null evidence/timing/cost, inventory,
unique pending blocks and local links without application/private imports.

Verification: `python3 evaluation/epic-4/check_integrity.py` passed for record
integrity only (71 local Markdown links, 24 timing links, three result links).
`.venv/bin/python -m pytest backend/tests/test_full_evaluation_records.py -q`
passed 31 synthetic metadata regressions. No app/browser/container/provider suites
were rerun; prior runtime/schema evidence is reused. No API/account/token/model
calls, app/pilot/timing run, private input access, hold release/reset, backend/runtime
change or push occurred. Mandatory review and session handoff follow; canonical
Story 4.9 execution and all seven acceptance blocks remain blocked/pending behind
incomplete Story 4.8 and unresolved authority/freeze/cost bindings.

Root audit: complete changed code/report and every JSON key/value reviewed, with
identical null-row bodies de-duplicated and all24 distinct bindings inspected.
Matrix coverage: empty blocked record; missing/duplicate/extra/settings rejection;
unsupported PASS/score/evidence rejection; unknown timing/cost/allowance/hold
rejection, all included in the reported31 passing synthetic tests. Last task's
session log is updated; final review/result completion notes follow separately.


## Review Triage Log

All three layers completed before classification. Each finding was judged before
shared-root-cause grouping. Fixes stay in the unpublished local preparatory record,
report/checker/tests; no product/API/runtime or execution surface is introduced.

- B1 medium / patch: regex-selected rows ignore an extra T4 scored row. Parse
  complete named tables, with exact inventory and column counts; grouped with E1.
- B2 low / patch: acceptance obligations can lose owner/action text without failing
  integrity. Require explicit nonempty owner/action cells; no semantic truth claim.
- B3 medium / patch: tables-only report omits dependency/unknown-cost/authority
  warnings yet validates. Check the required handoff notices explicitly.
- B4 low / patch: optimized Python erases assertions, including new constraints.
  Fail fast explicitly in optimized mode; no need to rewrite unrelated legacy logic.
- B5 medium / patch: ordinary JSON loads accepts conflicting duplicate keys. Reject
  duplicate object keys in public metadata before validation; no private input.
- B6 medium / patch: SM-6 only has a global worksheet, leaving per-case binding/
  observation slots ambiguous. Add all24 blocked/null per-case timing records.
- B7 medium / patch: shared effort fields do not distinguish manual/app work. Add
  separate null breakdowns and unresolved duration units; keep target unverified.
- B8 medium / patch: practice prerequisite and target attempt first outcomes cannot
  be distinguished in the case-level field. Add null records linked to the36
  already declared attempts; case-level observation refers to the target function.
- B9 medium / patch: aggregate cost alone has no per-attempt charge/hold/evidence
  slots. Add null approval/transfer/bound/charge/hold fields to those attempt records;
  never allocate seed amounts or fabricate actual charges. Grouped with B8.
- B10 low / patch: historical pilot snapshot lacks provenance/date/revision. Add
  public source evidence and immutable revision, without account/ledger access or
  asserting freshness. Preserve actual cost/current allowance as unknown.
- E1 medium / patch: extra scored rows with unknown IDs/columns evade the regex;
  same root cause as B1, reject all unsupported rows in the full table.
- E2 medium / patch: extra PASS acceptance-block row is ignored while seven pending
  rows remain. Enumerate every acceptance row and reject extra/duplicate/completed.
- E3 medium / patch: fabricated SM-6 report speedup passes because only JSON timing
  is checked. Validate every measurement-table value as null/blocked/unverified.
- V1 medium / patch: pre-verified regression gap in main() wiring; direct-validator
  tests cannot detect main dropping validation. Exercise invalid temporary public
  metadata through main and assert no PASS, without unrelated link failures.

All 14 findings were fixed by the retained implementation agent; none waived or
deferred. Root reviewed the patched checker/tests/report and complete metadata
semantics, including all 36 attempt bindings and separate null manual/app timing
records. Final focused verification: 122 synthetic tests passed; integrity checker
passed for 24 blocked cases, 36 unresolved attempts, 72 Markdown links, 24 timing
links and three result links. Approved frozen intent SHA256 remains unchanged:
`e03e94cbba15759146f8bae68a94ab0c24a7b652f1c9a46be0f2e0ff6c2b8ef9`.

The bounded local-preparation spec is done; canonical Story4.9 is not complete.
Sprint remains review. Story4.8 and all seven canonical4.9 execution obligations
remain incomplete/pending. No app/API/private source/account/ledger access, runtime
change, hold release/reset or push occurred. Session log and issues are updated;
the local draft checkpoint is consolidated into one Story4.9 commit.
