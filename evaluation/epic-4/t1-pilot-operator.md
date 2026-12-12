# Authorised T1 operator pilot

`run_t1_pilot.py` defaults to a fixed offline status with zero private reads,
credential access or sends. Normal application startup remains disabled for live
generation. This runner is restricted to the approved six-page T1 source, Summary
nb/brief → Quiz nb → Flashcards nb. No retry or repair is authorised.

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
