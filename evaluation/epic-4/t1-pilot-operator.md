# T1 operator pilot: final prepared Summary attempt (call04)

`run_t1_pilot.py` defaults to a fixed offline status with zero private reads,
credential access or sends. Normal application startup remains disabled for live
generation. The existing three-function authority cannot be reused after the failed
Summary and schema repair. The new path prepares only Summary nb/brief on the
approved six-page source; execution still requires separate concrete owner approval.

The owner now reports Activity **after failed call03**: spendUSD0, requests0,
tokens0, balanceUSD5. A fresh explicit audited Budget.reconcile has reconciled the
call03 USD0.35 hold to known0/held[] using that report. This is complete; do not repeat it. Preserve prior call02 audit
and all failed attempts. This is operator reconciliation, not provider usage.cost;
HTTP400 or missing usage alone never releases a hold. No automatic reconciliation
runs in this CLI. Keep the new raw before/intent/complete audit and original claims.

Performed manual reconciliation sequence (operator-only; do not rerun it):
stop pilot activity and confirm no pilot.owner; hash all claims01/02/03 and inspect
the sole existing numeric ledger. Exclusively save its exact before bytes and an
intent binding the fresh owner report, reconciled_call_number3, before hash/state,
all claim hashes and requested known0/held[]. Only after these records are durable,
open the existing ledger with `Budget(existing_directory)` and call
`budget.reconcile(0, [], verified=True)` once. Save a completed immutable audit
binding the intent/before/after hashes, exact after state and unchanged claims,
new_calls0/future_calls_authorizedfalse. Stop on any mismatch or partial audit;
inspect it before resuming, never repeat or overwrite evidence automatically.

1. Preserve the original authority, failed request/response/transport evidence and
   permanent claims 01/02/03 in their current ignored private directory. One call
   slot remains. Do not create another ledger or pilot directory.
2. Finish mandatory implementation review before creating a fresh exclusive 0600
   binding packet. Keep `status: prepared-not-execution-authorised`,
   `execution_authorized: false`, configuration `enabled: false`, call 04,
   `next_call_number: 4`, `calls_used_before: 3`, `calls_remaining_before: 1`,
   `max_new_calls: 1`, nb/brief, reserve 350000000 and pilot ceiling 1500000000.
   Refresh the exact source, request/schema, configuration, conservative estimate,
   implementation/protocol/lock hashes, reviewed map, current ledger inventory,
   reconciliation reference and all three prior claim hashes. Add immutable
   `previous_authority_reference` (original reviewed authority supplies individually
   referenced facts only) and a new passing `implementation_review` reference.
   Preserve the previous prepared packet; never overwrite reviewed evidence.
   The final disabled configuration uses `revision: APPROVAL_SHA256` (the exact
   frozen approved intent hash), `parameter_revision: <current schema_sha256>`,
   `policy_revision: <SHA256 of the exact existing owner-policy-confirmation.json>`,
   and `account_revision: <reconciliation_reference.sha256>`. Preserve the approved
   model/service/upstream and `synthetic: false`. Recompute its fingerprint and
   prepared estimate with `enabled: false`; the separate execution binding is
   derived by changing only `enabled` to true.

   `implementation_review.reference` must point to a structured current review
   record with `status: pass`, `scope: single-summary-retry`, a nonempty `reviewer`,
   and exact `implementation_hashes`, `material_sha256`, `body_sha256`,
   `schema_sha256`, `configuration_sha256` matching the final packet (the disabled
   prepared configuration). Create this record only after mandatory review. A
   hash-matching arbitrary file or old passing review cannot satisfy this gate.

   Add `reconciliation_intent_reference` and `reconciliation_before_reference`,
   each the usual private `{path, sha256}` reference. The completed audit must bind
   those hashes with `intent_sha256`/`before_sha256`, and its `after_sha256` must
   match the current sole ledger inventory hash. Require completed status
   `manually-reconciled`, exact zero `after_state`, `claims_unchanged: true`,
   `new_calls: 0`, `future_calls_authorized: false`. The preserved raw before ledger
   and intent `before_state` must both be version1/known0/held[350000000]. Intent must include `reconciled_call_number: 3`, covering the latest failed
   attempt. Intent
   status is `operator-reconciliation-intent`; it retains nonempty `basis`,
   `source`, `activity_period`, `scope`, exact original `claims`, `before_sha256`,
   `requested_after` version1/known0/held[], `total_spend_usd: "0.00"`, `requests: 0`,
   `token_volume: 0`, `balance_usd: "5.00"`, `not_assumed_from_http_status: true`,
   `provider_usage_cost_in_failed_response: null`, `future_calls_authorized: false`.
   These checks consume the existing audit without reconciling again. Activity's
   requests0 does not change the three consumed permanent call slots.

   The reviewed map must still bind the exact source, five unique nonempty core
   IDs and point membership. `retained_source_reference` must bind the exact
   snapshot `{source_sha256, pages: [{physical_page, text}], spans:
   [{physical_page, start, end}]}`. Both dry preparation and the live preloader
   reconstruct the source and compare that full snapshot, not merely its hash.
3. Revalidate the exact private body with the existing offline Google diagnostic.
   Check locally using `run_t1_pilot.py --summary-retry <private-binding.json>
   --material <private-T1-live-pilot.pdf>`. This invokes normal PDF/source policy,
   checks six pages, rebuilds only Summary and checks exact body/schema/estimate,
   current code/runtime, claim and reconciliation bindings. It reads no credential
   value, changes no accounting and sends nothing. Success reports prepared,
   execution disabled, zero calls and one remaining slot.
4. Obtain a later owner decision on that concrete reviewed packet. A separate
   private approval must explicitly contain `execution_authorized: true`, `owner`,
   `current_acknowledgement: true`, `prepared_binding_sha256` of the exact packet,
   `configuration_sha256` of its configuration with only `enabled` changed to true,
   `call_number: 4`, `max_new_calls: 1`, and `function: summary`. The packet hash
   transitively binds exact body, source, code, schema, ledger and predecessors.
   No earlier approval or CLI flag supplies this decision.
5. Only after that decision, an owner may choose to invoke the same command with
   `--live-approved --execution-approval <private-approval.json>`. This documented
   command is not permission. Missing or mismatching approval fails before the
   backend credential loader. Source/packet, current acknowledgement, preflight,
   ledger, runtime and key-file metadata are rechecked before loading.

Future approved execution reserves a fresh US$0.35 under the unchanged US$5
lifetime cap, 8192 output ceiling and approved price/estimate controls. It creates
and fsyncs claim04 exclusively before the single Summary dispatch. Any existing04,
changed binding, unknown hold, failed send, crash or failed rubric stops execution;
claims survive failure and prohibit replay. Preserve full private output/error
and accounting evidence. No automatic retry, fallback, Quiz or cards follows.
Unknown charges retain their hold. After call04 no call slots remain; no
permission for call04 is provided here. Successful Summary review reports
`summary-only-reviewed-pilot-incomplete`, never completion of Story4.8, the full
pilot or live quality acceptance based on local tests.

## Historical three-function authority format

The following documents the original runner controls. Its authority is retained
as evidence and cannot pass the legacy guard while claim02 exists.

Before live invocation, complete the mandatory implementation reviews. Keep the
authority JSON and all referenced evidence in the existing ignored private pilot
directory, with owner-only file/directory permissions. Do not copy credentials,
source passages or generated content into this public operator document.

The authority file has these required fields:

- `approval_sha256`: runner's `APPROVAL_SHA256`, the hash of the complete frozen
  owner-intent block, including its delimiters. Mutable status/review notes are
  outside this authority hash.
- `material_sha256`: runner's fixed `MATERIAL_SHA256`.
- `pilot_ceiling_nanodollars`: `1500000000`.
- `billing_dimensions`: exactly `["prompt", "completion", "request"]`. Unknown
  dimensions block admission; no blanket default confirms evidence.
- `facts`: every `preflight.FACTS` key separately represented as
  `{"status":"confirmed","reference":{"path":"relative-private-file","sha256":"…"}}`.
  The referenced file must directly establish the fact; unknown/blocked facts
  must remain unknown/blocked and stop execution. The estimate fact references
  the owner's explicit estimate approval, never an exact-tokenizer claim.
- `implementation_review`: `status: pass` and the same reference shape pointing
  to completed mandatory review evidence.
- `implementation_hashes`: mapping of each `backend/app/*.py`, this runner and
  `evaluation/epic-4/protocol.md` to its current SHA256, relative to the repo root.
- `reconciliation`: `known: 0`, `held: []`, `inventory` mapping every current
  project `budget.json` relative path to its exact-file SHA256, and `reference`
  to an independently reviewed reconciliation record. The runner compares this
  with a full project inventory, observed account zero usage, no generation
  claims and dedicated-key owner evidence. Absence alone never establishes zero.
  Existing ledgers must be zero/hold-free and are reopened; multiple ledgers
  block. A new private ledger is created only after this reconciliation passes.

Invoke only after reviews, with the exact current SHA256 of the private authority
file supplied as `--review-sha256`:

```sh
.venv/bin/python evaluation/epic-4/run_t1_pilot.py \
  --live-approved --material /private/location/T1-live-pilot.pdf \
  --authority /private/location/reviewed-authority.json \
  --review-sha256 REVIEWED_AUTHORITY_FILE_SHA256
```

All source/body/context/evidence gates run before the backend credential loader.
The actual generation path additionally reserves the existing durable US$0.35
hold, rechecks source/session/transfer gates and creates an exclusive fsynced
`api-call-02.claim` (then03/04) before the single bounded send. Estimate admission
uses `8 * len(exact_body_bytes) + 65536`, labelled **estimated**, with the approved
250000/context limits. The price bound uses full model capacity, US$0.3350528,
regardless of the smaller estimate; the US$0.35 hold and US$5 lifetime protection
remain unchanged. Returned total `usage.cost` settles known charges; absent,
invalid or over-reserve usage keeps its hold and stops the pilot.

Each returned candidate, exact request, validated result and accounting snapshot
is retained privately. After each accepted result the process prints only a safe
run ID, function and result-artifact SHA256. It retains the session/exclusive owner
and waits at most600 seconds for a private rubric assessment. Review the exact
result against the original PDF, retained-source map and existing protocol; schema
acceptance and located quotations alone do not establish factual correctness.

Write `<run_id>-<function>-assessment.json` privately with these fields:

```json
{
  "run_id": "EXACT_PRINTED_RUN_ID",
  "function": "summary",
  "artifact_sha256": "EXACT_PRINTED_RESULT_FILE_HASH",
  "source_sha256": "FIXED_APPROVED_SOURCE_HASH",
  "rubric_sha256": "CURRENT_PROTOCOL_FILE_SHA256",
  "status": "pass",
  "reviewer": "REVIEWER_ID",
  "unresolved": [],
  "claim_judgments": [
    {"unit_id": "summary:block:0",
     "claim": "Every substantive claim or full practice unit, individually reviewed",
     "status": "supported", "physical_pages": [1],
     "source_basis": "Private original-source support and qualifications"}
  ],
  "coverage": {"covered": ["P01", "P02", "P03", "P04", "P05"], "missing": []}
}
```

Coverage is required for Summary. Review every complete Quiz/card unit, including
premises, distractors and explanations, against the protocol. Do not write `pass`
for incomplete coverage, unsupported content or unresolved judgments. A failure,
missing/mismatched assessment or wait timeout stops further sends. These are pilot
rubric judgments; the runner never asserts collective manual acceptance, a frozen
full protocol or full-matrix evaluation success.

Never delete a call claim or release an uncertain hold to retry. Timeout/crash
consumes its slot until independently resolved; a crash also leaves the durable
owner requiring verified operator recovery. Default startup and successful offline
tests grant no live authority. No live call is a configuration test.

The reviewed authority also binds `pyproject.toml` and `uv.lock` in
`implementation_hashes`. Installed Python and each applicable runtime dependency
must match the pinned lock closure; the check runs offline before credential use.
`credential_continuity` contains only the private `.env` metadata fields `dev`,
`ino`, `size`, `mtime_ns`, `ctime_ns`; both timestamps must predate the successful
account claim. The exact metadata is rechecked before and after backend loading.
Any change stops execution without a control API or another account lookup.

Bind the separately reviewed exact-source pilot map in authority as
`pilot_map: {status: "reviewed", reference: {path, sha256}, review_reference:
{path, sha256}}`. Preserve the map's six-page pilot source role and original core
IDs (`P01`…`P05`); it is separate from the full-matrix T1 source. Assessments must
include `pilot_map_sha256` and use these map core IDs for Summary coverage.

Each `claim_judgments` entry additionally requires a unique `unit_id`, covering
**all** accepted Summary blocks (`summary:block:0`, `summary:block:1`, …) or every
accepted Quiz/card item's actual `id`. Each judgment covers the whole unit and
its claims, qualifications and contributing references. Summary assessments also
require `quality_judgments`, with keys `language`, `readability`, `organisation`,
`relevance`, `repetition`, `detail`, `omissions`; every value has explicit
`status: "pass"` and a substantive `basis`. These checks ensure review completeness
and binding; trusted human/agent judgment determines semantic truth.

The exact accepted assessment bytes are retained in an exclusive
`<run_id>-<function>-assessment-accepted.json` snapshot. Its SHA256 is recorded in
the function's review-binding file and final completion evidence. Later edits to
the assessment input do not change the accepted evidence.

For this runner alone, an explicitly injected private response sink retains
bounded response bytes/status, including failed/malformed envelopes. It records
no request headers. Backend memory redacts literal and JSON-escaped credential
echoes before persistence, and rejects credential-bearing model content before
validators/publication. Default adapters retain no response evidence. Candidate
transport evidence uses a fully tagged tree (`decimal`, `object`, `array`, etc.)
to preserve the complete `strict_json` numeric domain without changing validator
inputs; a numeric schema violation remains a rejected candidate.
