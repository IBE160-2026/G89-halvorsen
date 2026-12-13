---
title: '4.8 Prepare one reconciled, explicitly approved Summary retry'
type: 'feature'
created: '2026-12-13'
status: 'done'
baseline_commit: '4db7c0010acf03ece654cd4c0551fc84044ff516'
route: 'dispatch'
review_loop_iteration: 0
story_key: '4-8-pilot-live-study-evaluation-and-freeze-the-original-source-r'
scope: 'local-preparation-only'
context: []
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

Prepare exactly one controlled Summary retry after the repaired JSON schema.
Keep google/gemini-3.5-flash-lite, google-vertex/global, nb/brief, the approved
six-page T1-live-pilot.pdf and total pilot cap US$1.50. Preparation is authorized;
actual generation needs a later concrete owner approval, never inferred here.

## Boundaries & Constraints

**Always:** Preserve original failed-call evidence and permanent claims01/02.
Owner reports Activity for the last month: spend0, requests0, tokens0, balance5.
An explicit audited Budget.reconcile has now changed known0/held0.35 to known0/
held0, based on that report, not on HTTP400 or missing usage. Preserve private
before/after audit. Do not repeat reconciliation or reduce known spending.

Two total call slots remain. The proposed single call is03; after it only04 may
remain. Create03 exclusively and fsync before send, including on later failure.
No deleted claims, alternate directory, auto-retry, fallback, Quiz/cards continuation
or inferred completed pilot. Reserve a fresh US$0.35 using unchanged US$5 lifetime,
8192 output and approved estimate/price controls. Unknown new charges keep their
hold and stop. Existing authority from before schema repair is not reusable.

Bind current exact source/body/schema/configuration/code/lock/protocol/map,
reconciliation inventory and original claim hashes. Default/dry operation must not
read a key or send; pending execution approval fails before credential loading.
Explicit future execution approval must match this one body/configuration and
claim03 scope. Recheck source, current acknowledgement, estimate/context/price,
accounting, runtime and key-file metadata before the existing backend-only loader.
Keep strict application/source validation and complete private output/error evidence.

**Never:** Real API/account/token calls in this increment, key-value inspection,
private material in public Git/logs/UI, actual cost reset, automatic holds release,
model changes, rubric relaxation, new app features or GitHub push. No live quality,
remote schema acceptance or Story4.8 completion is asserted by local tests.

## I/O & Edge-Case Matrix

| State | Required behavior |
|---|---|
| Valid reconciled01/02 and prepared Summary | Report locally prepared, not execution-authorized; zero real sends |
| Missing approval or changed source/body/code/ledger/prior claim | Fail closed before credential read or dispatch |
| Approved synthetic one-call execution | Exactly one Summary dispatch/claim03; preserve01/02; no Quiz/cards |
| Existing03, unknown hold, crash or failed send | No replay; preserve accounting and evidence; stop |

</frozen-after-approval>

## Code Map

- `evaluation/epic-4/run_t1_pilot.py`: load_authority and compose reject every
  generation claim; ClaimedAdapter starts at02 and run_session loops all functions.
  Add a narrowly bound single-Summary resume path; keep legacy guards/defaults.
- `backend/app/budget.py`: existing reconcile/reserve/settle API; no storage redesign.
  Current real ledger was explicitly reconciled once under owner's instruction.
- `backend/app/preflight.py`: repaired serializer and conservative estimate stay
  unchanged; no model/context/rate research or relaxed validator.
- `backend/tests/test_t1_pilot.py`: synthetic authority/claim/admission/rubric helpers;
  extend these instead of adding a new framework.
- Private prepared binding/request and reconciliation audit are already created,
  ignored and0600; packet status is prepared-not-execution-authorised, enabledfalse.
  Input estimate190112/output8192; schema hash starts de2329ac; body hash starts
  e3376c13. Final runner review must refresh dependent code/configuration bindings.

## Tasks & Acceptance

- [x] `evaluation/epic-4/run_t1_pilot.py`: bounded retry authority/dry-check path,
  immutable predecessor matching, one-call claim03 adapter/session selection,
  future explicit execution gate and Summary-only completion wording. Preserve
  original failure/privacy/accounting/cancellation controls and no-retry behavior.
- [x] `backend/tests/test_t1_pilot.py`: test every matrix row with owned synthetic
  evidence, numeric temp directories, fake credentials/transports and outbound
  denial. Confirm missing approval never reaches loader; changes cannot bypass
  claim/body/current-ledger bindings or start a second function.
- [x] `evaluation/epic-4/t1-pilot-operator.md`: exact preparation/approval sequence,
  one-call limits and stop conditions; no executable command implies permission.
- [x] Private T1 binding packet: refresh after mandatory review, revalidate exact
  prepared body with existing offline Google diagnostic, retain executionfalse.
  Never overwrite old reviewed authority or failed attempt evidence.
- [x] Existing4.8 session log/issues/spec: record operator reconciliation separately
  from provider-reported usage.cost, preparation/review/remaining call count and
  still-required owner execution approval. One local commit, no push.

Given pending execution approval, when preparing/checking, then no credential or
external operation occurs. Given a valid future approved synthetic run, when
completed, then exactly one Summary call is recorded and pilot completion is not
claimed. Given changed bindings or an existing03, when checked, then no send occurs.

## Implementation Notes

No intent gaps; live execution is deliberately outside current scope. Dispatch
because this extends reviewed operator authority across reconciliation, permanent
claims and current-request binding, beyond a simple schema/parameter edit.
Already authorized operational work is complete: audited known0/held0 reconciliation
and private exact-source request/binding draft; no code or live path changed yet.

## Verification

Use only focused existing pilot/preflight/schema tests and Google SDK diagnostic;
all execution tests use synthetic transport and temporary state. Reuse prior
schema/control results. Complete mandatory BMAD implementation/review before final
private binding. No real ledger mutation, source transfer or provider call in tests.

Implementation handoff: runner, focused tests and operator sequence are complete.
245 focused pilot/preflight/schema tests reported passed; all four matrix rows
covered by executed positive/negative synthetic cases. Parent read the complete
runner diff and test/operator changes. Private binding refresh and final session
records are deliberately post-review tasks; no private approval or API call made.

## Review Triage Log

All three layers completed before classification; none skipped. Each finding is
judged separately. Fixes remain in the new operator/private-binding/test surface,
with no broader authority or product changes and no real accounting operation.

| ID | Verdict / route | Evidence and disposition |
|---|---|---|
| B1 approval bytes | medium / patch | require_retry_approval validates one read and hashes another; take one byte snapshot so claim binds exactly validated consent. |
| B2 config provenance | medium / patch | revision/parameter_revision/policy_revision accept arbitrary nonempty strings despite approved evidence. Derive/check them against original approval, current schema and owner policy evidence. |
| B3 implementation review | medium / patch | A referenced file with external status pass need not bind current implementation hashes. Validate its structured current-code review binding. |
| B4 reconciliation provenance | medium / patch | A hash-matching arbitrary reference plus zero ledger does not prove the documented operator reconciliation. Validate completed audit, intent/before/after state/hash and prior claims against current inventory, without mutating amounts. |
| B5 pilot-map semantics | medium / patch | Retry checks reference equality but omits legacy source/core/membership checks. Reuse equivalent semantic validation in both paths. |
| B6 retained source | medium / patch | Hash of arbitrary source reference passes without matching rebuilt pages/spans. Compare its source/pages/spans to actual preparation before admitting the bound body. |
| B7 CLI positive chain | medium / patch | Composition test bypasses loader and patches binding; add actual CLI dry matching/mismatched chain with owned six-page source and loader forbidden. |
| B8 interruption boundaries | medium / patch | Timeout is tested, reservation/claim cancellation boundaries are not. Add owned-state faults before/after durable03, asserting conservative holds/claims and zero further dispatch/replay. |
| E1 approval read race | medium / patch | Same double-read outcome as B1 independently confirmed; same single-buffer fix, retained as individual finding. |
| V1 CLI mismatch regression | medium / patch | Pre-verified gap: removing main's prepared-source check leaves suite passing. Exercise main with matching and internally intact but source-mismatching request, assert no loader/send. |

B1/E1 share the approval snapshot defect; B7/V1 share missing CLI wiring coverage
but retain both positive-chain and negative-mismatch assertions. All other findings
have distinct bindings/boundaries. No intent gap, loopback or newly deferred issue.
Patches return to the original implementer; final verification and private packet
refresh follow. Frozen intent remains unchanged.

## Final verification

All ten individual review findings fixed; none deferred. Parent audited the patched
runner, operator sequence and synthetic regressions. Final focused verification:
274 pilot/preflight/provider-schema tests passed in6.20s; official Google SDK3.7.0
native/strict Vertex diagnostics pass. Actual private exact-source body passed
native Google configuration/schema validation again. No real API or key value read.

Final exclusive0600 private packet and structured current implementation review
created after fixes, preserving original authority, draft and failed evidence.
The actual preparation CLI passed on the approved six-page source with credential
loader and outbound operations forbidden: prepared-not-execution-authorised,
zero generation calls, live disabled, two slots remain. Afterward numeric inventory
and claims01/02 hashes were unchanged, known0/held0, no03 and no pilot.owner.

Final packet SHA256:
`768b49c4f2cd6ad1087b67ff735fd40fd7f6007cb28c788aed933898bb736986`.
Exact body remains
`e3376c130e1bb5b462d69863f36ef2403518dcaa893a2b2726a853c681caadee`.
Future enabled configuration fingerprint:
`d7806b084d381b8faeb47b2bb07d10de4ffca9649e061f7fd3eb3c7f702b34ce`.
No execution approval created. Pending separate owner decision permits only one
call03 Summary, freshUS$0.35 hold under unchangedUS$1.50 pilot ceiling; after that
only04 may remain. No repeat reconciliation, hold reset, Quiz/cards continuation,
model change, source transfer, Docker/runtime/UI change or push. This preparation
spec is done; canonical4.8/live acceptance/quality/freeze remain incomplete.
Frozen intent SHA256 remains
`794d38b64ce8c12a7ab3c17ae757191044eba05ba1300588c17c343dd21081c8`.
