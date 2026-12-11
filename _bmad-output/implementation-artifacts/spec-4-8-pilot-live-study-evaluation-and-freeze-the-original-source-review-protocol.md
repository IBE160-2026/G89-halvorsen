---
title: '4.8 Pilot evaluation and original-source review protocol'
type: 'feature'
created: '2026-12-11'
status: 'done'
execution_status: 'blocked-pilot-and-freeze'
baseline_commit: 'eb0d791a15259631ce63ae5fb92de8c6a6cde4aa'
route: 'dispatch'
story_key: '4-8-pilot-live-study-evaluation-and-freeze-the-original-source-r'
review_loop_iteration: 0
context:
  - '{project-root}/_bmad-output/implementation-artifacts/epic-4-context.md'
  - '{project-root}/_bmad-output/planning-artifacts/epics-drafts/story-4-8.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Own-PDF integration has offline evidence, but no authorised T1 pilot or original-source protocol freeze.

**Approach:** Prepare the canonical pilot/protocol handoff. Record missing authority/observations explicitly. Execution and freeze remain blocked until authorised and evidenced; document completion never means Story completion.

## Boundaries & Constraints

**Always:** All seven canonical blocks bind. Camilla owns permission/evidence decisions. Separate local/API/retention/repository/demo uses. Before transfers verify policies/settings, source revision, acknowledgement, exact request/context/charge proof, native setup and spending authority. Preserve US$5 project/provider lifetime-no-reset limits, prior charges/holds, 8192 ceiling, verified rates/all dimensions and conditional US$0.35 reservation.

**Never:** Read T1–T3/private PDFs, credentials, accounts or real ledgers; contact providers/token services; spend; enable live startup; create a real budget; publish/push. No new evaluation framework, automatic batch, fallback, repair, model judge, threshold relaxation or substitutions. Existing saved demo, permissions, runtime, dependency pins and Docker allowlist remain unchanged. Collective manual Epic 4 review stays pending.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|---|---|---|---|
| Current preparation | Missing T1 authority/revision/account proof | Reviewable plan and named owner/actions; pilot not performed, freeze blocked | No invented source points, costs or observed UX |
| Authorised future pilot | Exact T1 revision; fixed nb/brief session | Acknowledgement → initial Summary → sources → explicit Quiz then cards/practice; at most three initial generation calls | Extra/manual calls require separate concrete approval; retain failures/holds |
| Stop/reduced output | Resource/setup/text stop or omitted items | Failure handling scored separately; nonempty reduced sets retain actual counts | Zero/malformed/stopped content never passes quality |
| Pre-scoring freeze | Completed pilot and original-PDF authority | Versioned maps/rules/tasks fixed before full outputs are viewed/scored | Draft maps stay draft without calibration; relevant changes require revision/rechecks/re-pilot |
| Quality | Full matrix and reviewed original sources | Per-case coverage/correctness/support/joint/location results | No pooled pass, replacement samples or location-only factual acceptance |

</frozen-after-approval>

## Code Map

- `backend/app/{preflight,generation,budget}.py`: immutable proof, explicit injection, numeric accounting; ordinary CLI has no live composition. Document blocker; no invented launch command.
- `backend/app/sessions.py`, `frontend/src/study/useStudySession.ts`: existing journey, observed only after permission.
- `demo/review/permissions.md`: derivative-only approval; no T1–T3/provider authority.
- `README.md`, Story 4.7 spec/verification: reuse offline results; no reruns.
- `.gitignore`, `deployment/context-files.json`: preserve private/delivery exclusions.

## Tasks & Acceptance

**Execution:**
- [x] `evaluation/epic-4/pilot-plan.md`: fixed T1 nb/brief session, three-call sequence, concrete API/cost approval request conditional on verified bounds, gates, expected outcomes and built-app observations. Record no approval/live setup.
- [x] `evaluation/epic-4/protocol.md`: draft source-map format, rubric/counting, defects/retests and SM-6 plan. Freeze requires actual pilot; no fabricated target/source expectations.
- [x] `evaluation/epic-4/cases.json`: enumerate exactly 12 separate-session Summaries (T1–T3 × nb/en × brief/detailed), six cards and six Quiz cases (T1–T3 × nb/en). Stable IDs bind source/map revisions, settings, gates, timing and blocked status; unknown bindings stay unresolved.
- [x] `evaluation/epic-4/readiness.md`: seven-block checklist, separate pilot/freeze statuses (pass/fail/blocked/unverified), evidence register, owner/actions, access/retention/review-delete conditions. No private content/paths.
- [x] `README.md`: link handoff and reflect on rationale/limits/remaining work. Update spec/log, honest sprint status; amend checkpoint into one local Story commit.

**Acceptance Criteria:**
- Given original-PDF review authority is missing, when drafting maps, then five Brief/core and ten Detailed slots remain unverified; require core inclusion, physical passages, T2 p12/T3 p30 visual omissions and original-PDF evidence.
- Given full outputs, when scoring, then Brief covers all five, Detailed those five plus three; no Summary factual error/unsupported addition/unclear judgement passes. Freeze evidenced short-source adaptations before scoring.
- Given usable items, when scoring, then review all ordinary ten items; deterministic same-item samples if larger. Correctness/support/joint each require 9/10 or all if smaller. Inspect every contributing location and combined support; reject zero sets/quality-based selection.
- Given SM-6, when calibrating, then freeze equivalent manual/app tasks including reading/review/corrections/failures/recovery, start-stop/count rules, exposure/order/environment, usefulness/friction and provisional target after pilot; latency proves no savings/learning.
- Given this package, when reviewing locally, then all canonical obligations are traceable without calls/private material/accounting; blocked pilot/freeze establishes neither readiness nor final candidate adoption.

## Implementation Notes

- Prepared [pilot plan](../../evaluation/epic-4/pilot-plan.md),
  [draft protocol](../../evaluation/epic-4/protocol.md),
  [exact 24-case manifest](../../evaluation/epic-4/cases.json) and
  [seven-block readiness/evidence handoff](../../evaluation/epic-4/readiness.md).
  Pilot not performed and freeze blocked; source/map/configuration/timing bindings
  remain unresolved. Five core/ten eligible slots contain no private source content.
- README links and reflection added. No runtime/dependency/startup/permissions/
  Docker allowlist changes, private PDF/account/key/real-ledger reads, service calls,
  real budget creation, spending, publication or push. Story 4.7 offline evidence is
  linked, not rerun or relabelled as live evidence.
- Source review, concrete API/cost authority, verified setup, actual pilot, defect
  resolution/calibration and post-pilot freeze remain owner-gated execution work;
  completing this package does not complete those Story obligations.

## Spec Change Log

- 2026-12-11: Implemented preparation/handoff within frozen intent. No intent,
  thresholds, permissions or execution authority changed.

## Review Triage Log

| Finding | Verdict | Verified evidence and route |
|---|---|---|
| Blind B1: full-matrix prerequisite calls/costs | medium | Each of 12 practice cases uses a fresh session plus Summary; 24 cases imply36 calls,39 including pilot. Pilot-only ceiling hides full inventory. Patch call inventory and unresolved remaining-budget calculation; never equate reservations with actual spending. |
| Blind B2: pilot versus full authorization | medium | E-API describes three pilot attempts but every full case references it. No execution occurs, but later gate completion could be misread. Patch explicit scope/case/attempt binding; pilot approval cannot satisfy full-case approval. |
| Blind B3: acknowledgement specificity | medium | Generic E-ACK text names T1 although T2/T3 also reference it. Patch per-case upload/snapshot binding and fresh evidence requirements. |
| Blind B4: sample before/after rejection | medium | First-ten original order does not explicitly distinguish removed versus displayed items. Patch deterministic displayed-valid selection preserving original positions and separate rejection record; zero cannot pass. |
| Blind B5: fronts/stems/options | medium | Unit text names answers/key/explanation, leaving question/front factual claims implicit. Patch explicit full-item factual/support review. |
| Blind B6: point coverage decision | medium | Numeric examples exist, but qualifications/partial coverage/duplicates are unspecified. Patch source-faithful meaning rule and borderline example, before scoring. |
| Blind B7: SM-6 metric/calculation | medium | Active/elapsed time recorded, but target metric/units/formula/aggregation fields absent. Patch explicit unresolved freeze fields; do not invent pilot-calibrated values. |
| Blind B8: freeze record structure | medium | Prose lists bindings without a concrete status/approval/supersession record. Patch safe-ID record format, private evidence references and blocked/approved/invalidation fields. |
| Blind B9: reproducible integrity check | low | Only command into disposable /tmp is retained. The source was inspected by root, but future reviewers cannot reproduce it from Git. Patch retain the small offline checker with portable root; no evaluation framework or app imports. |

Edge-case layer returned `[]`; verification-gap layer reported no gaps. Each blind finding was verified against the complete documents; all nine route to direct patches, without new product behavior or authority. No grouping, loopback or deferral needed.

## Verification

- One offline Python integrity check: parse `cases.json`, assert exact unique 12+6+6 Cartesian combinations, settings and unresolved/blocked bindings; validate local Markdown links. No app imports, network or private reads.
- Inspect all seven canonical acceptance blocks against readiness links, counting examples, evidence handling and blocked freeze conditions. Read full diff; mandatory implementation/review workflow applies. No runtime changes justify repeating app/browser/container suites.

### Executed preparation integrity check — 2026-12-11

Command: `python3 /tmp/story48_integrity_20261211.py` (one offline, standard-library
check; temporary script, not an application framework). Parsed the manifest and
asserted exact unique Cartesian cases and separate sessions, settings, unresolved
revision/timing bindings, gates and blocked status. Validated all 56 local Markdown
links/anchors across the three handoff Markdown files and README.

```text
PASS: 24 unique separate sessions; exact 12+6+6 combinations/settings; all required bindings unresolved, gates/blockers retained.
PASS: 56 local Markdown links (including anchors) across 4 files; no application imports/network/private reads.
```

No app/browser/container suites were repeated for this documentation-only increment.
This verifies package integrity, not live acceptance or a post-pilot freeze. Matrix
rows concerning authorized future calls/quality/stops are predeclared protocol
rules with blocked observations, not executed live tests.

### Root document acceptance audit

Read the complete staged diff, temporary integrity-check source and all four artifacts. All seven canonical blocks are traceable in readiness. Matrix audit: current missing-authority state is covered by the executed blocked/null/authorization checks; future pilot, stop/reduced-set, freeze and quality rows are checked as retained document rules against canonical requirements, with observations explicitly blocked. No future live behavior is claimed tested. Reviewed numerical examples independently: 5+2 and 4+5 fail Detailed; 5+3 meets coverage only; disjoint correctness/support failures produce 8/10 joint; 7-item sets require 7/7; zero has no passing denominator.

### Final patch verification and handoff

All nine direct review corrections were inspected against the patch. The final
portable check ran once after the corrections:
`python3 evaluation/epic-4/check_integrity.py`.

```text
PASS: 24 unique separate sessions; exact 12+6+6 combinations/settings; all required bindings unresolved, gates/blockers retained.
PASS: 56 local Markdown links plus 24 JSON timing links (including anchors); 36 unresolved scoped initial attempts; no application imports/network/private reads.
```

Delivery audit passed: all63 allowlisted file hashes unchanged, evaluation excluded,
no real budget directory, frozen intent byte-identical to approved checkpoint and
only content-safe documentation/checker/log/status files changed. No runtime suite
was repeated. Mandatory three-layer review complete; nine findings patched, none
deferred. `done` describes this approved preparation specification only; sprint
`review` is the documentation handoff. Canonical Story4.8 pilot/calibration/freeze
obligations remain blocked, not completed; Story4.9 execution remains gated.
