# T1 operator pilot: prepare one Summary call05 (six calls total)

Current owner authorization expands the total pilot count to6. Claims01/02/03/04
are permanent:4 used,2 slots remain before05. This prepares only one nb/brief
Summary on approved six-page T1-live-pilot.pdf. Call06 is not automatically allowed.
Default CLI and normal app startup stay offline; execution needs a separate exact
owner approval. Retain model google/gemini-3.5-flash-lite, google-vertex/global,
USD1.50 pilot ceiling, USD0.35 future hold and8192 output. New verbatim-quotation
prompt is locally checked, not live-verified.

Call04 returned HTTP200 but failed source acceptance. Backend-reported cost was
USD0.0045467, already settled known4546700/held[]. **Do not reconcile or reset it.**
The historical manual call03-zero audit remains unchanged. Preparation validates
that audit through the old prepared04 packet, then its exact claim04 and backend
transport/result settlement. No key-value read or account API is needed.

1. Keep all old evidence/ledgers and four claims in the same ignored private0700
   directory. No new ledger, overwritten evidence, deleted claim or reservation.
2. Record owner-only0600 call-limit evidence: owner, total_api_calls6,
   next_call_number5, max_new_calls1, execution_authorizedfalse,
   material_sha256 and pilot_ceiling_nanodollars1500000000. This records only
   preparation/count approval, never execution permission.
3. Create immutable0600 settlement proof with status provider-settled,
   call_number4, claim_sha256 matching claim04, exact transport_reference and
   result_reference from claim04.run_id, current ledger_inventory and accounting
   version1/known4546700/held[]. Receipt.sent must be true and actual_nanodollars
   exactly4546700; result must bind the same run/function/accounting. No mutation.
4. After mandatory review, create a new disabled packet: status
   prepared-not-execution-authorised, execution_authorizedfalse, next_call_number5,
   max_new_calls1, calls_used_before4, calls_remaining_before2, total_api_calls6,
   reservation_nanodollars350000000, conservative_bound_nanodollars335052800,
   no_automatic_retriestrue, pilot_ceiling_nanodollars1500000000, functionsummary,
   languagenb, detailbrief and exact material_sha256.
   Bind previous_retry_reference (exact prepared04), settlement_reference and
   call_limit_reference, all four prior_claims, current ledger/code/protocol/lock,
   current exact prompt/body/schema, approved retained source/map and existing
   individually referenced owner policy facts. Keep historical reconciliation
   references identical to prepared04. Configuration.account_revision is the new
   settlement reference hash; parameter_revision is current schema hash, revision
   is original APPROVAL_SHA256 and policy_revision is existing owner-policy hash.
   Configuration.enabledfalse/syntheticfalse and recomputed fingerprint/count.
   New implementation_review must have status pass/scope single-summary-retry,
   nonempty reviewer and exact implementation/material/body/schema/config hashes.
5. Validate the exact outgoing schema with the installed isolated official Google
   SDK native/strict Vertex diagnostic, with network denied and no Client/key.
   This checks local format only, not OpenRouter translation or remote acceptance.
   Check offline using the actual CLI with credential loading/network forbidden:
   `run_t1_pilot.py --summary-retry <private05-binding> --material <approved-PDF>`.
   Normal six-page extraction/source validation, exact prompt/count/config and
   current accounting/predecessor/review gates must pass. It reports0 calls,
   livefalse and2 remaining slots. Old04 packets/approvals reject.
6. Later obtain separate owner execution approval bound to this exact packet,
   configuration with only enabledtrue, call_number5/functionsummary/max_new_calls1,
   owner/current_acknowledgementtrue. Only then may an authorized operator add
   --live-approved and --execution-approval. This guide is not authorization.
   Backend loader alone handles the key after all gates; dry checks use only
   key-file continuity metadata, never values.

Future approved05 exclusively/fsyncs claim05 before one send, with no fallback,
retry, Quiz/cards or automatic06. Unknown charges keep their fresh hold and stop;
valid usage.cost settles without reducing prior known charges. Existing05 blocks
replay before key loading. After05,1 of6 slots remains. Output acceptance does not
prove factual quality; mandatory private source/rubric checks still apply. Story
4.8/4.9/quality/freeze remain incomplete. Private PDFs/results/keys never enter Git.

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
