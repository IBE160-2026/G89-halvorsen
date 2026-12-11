---
title: '4.8 Run the authorised T1 pilot with conservative token estimates'
type: 'feature'
created: '2026-12-11'
status: 'draft'
route: 'dispatch'
review_loop_iteration: 0
story_key: '4-8-pilot-live-study-evaluation-and-freeze-the-original-source-r'
context: []
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

Run the three remaining authorised T1 generation attempts using the original
`google/gemini-3.5-flash-lite`, OpenRouter and only `google-vertex/global`.
The owner explicitly replaces exact counting with a conservative estimate and
raises the pilot ceiling to US$1.50. This is a narrow pilot admission revision,
not permission to weaken source validation, enable normal startup, or switch models.

## Boundaries & Constraints

**Always:** Only the already inspected six-page T1-live-pilot.pdf, SHA256
`60e8e03ef19f8f325c0c99aa268ed7de3666e22bf6ac08a2ad5d0ae59e2da363`.
Existing local/external/private evidence permissions, global processing and accepted
Google Safety Retention apply. Preserve logging/training/sharing-off owner evidence.
One serial Summary nb/brief, then Quiz, then Flashcards in the same fresh study
session, with Summary acceptance required before practice generation. At most three
additional sends, one attempt per function; the previous account GET remains call1.
Reserve an exclusive durable call claim before sending; a timeout/crash consumes
that slot until resolved, never automatically retries it. Stop on safety, accounting,
service, source-validation or deadline failure; do not spend the remaining slots
to repair an invalid Summary. Record unavailable results honestly.

Use `8 * len(exact_serialized_body_bytes) + 65536` as the explicitly estimated input,
including schema, instructions, markers and a large framing/conversion allowance.
It is an owner-approved engineering estimate, not exact counting or a proven
tokenizer upper bound. Require estimate<=250000 and estimate+8192<=1048576;
otherwise stop without a count API or source cutting. Bind the estimate method,
body/schema/configuration hashes and approval revision in server-owned evidence.
Keep output max8192 including reasoning, 120 seconds and one heavy operation.

Enforce documented provider price filters: prompt<=US$0.30/M,
completion<=US$2.50/M, per-request price zero. No tools, plugins, search, audio,
images, explicit cache creation or fallback. If this exact endpoint cannot support
the parameters, stop. Retain the existing stricter US$0.35 durable reservation per
request: even full model input1048576 plus8192 output has a token-price maximum
US$0.3350528, or US$1.0051584 for three, below US$1.50. Estimate-based price is
not substituted for this model-capacity cost envelope. Reconcile existing project
accounting against the observed zero usage, no generation claims and dedicated-key
owner evidence before creating any new ledger; never assume absent means zero.
Keep US$5 lifetime/no-reset protection. Parse documented usage.cost as total account
charge; missing/invalid/over-reserve cost retains its hold and stops further sends.
Do not release uncertain charges on elapsed time or pretend missing usage is free.

**Never:** Read/output credentials in the agent, frontend or logs; backend may use
the already approved private .env loader in memory. No additional authentication,
token-count, polling or repair APIs. No other PDF input, source trimming, schema
field removal, validator bypass, secret/private evidence in Git or Docker, push,
automatic app-wide live activation, claim of full-matrix success or manual acceptance.

## I/O & Edge-Case Matrix

| State | Expected behavior |
|---|---|
| All gates and local tests pass | Send at most the three authorised attempts serially; preserve private evidence and validated artifacts |
| Different source/body/approval, oversized estimate, unsupported price/routing | Reject before credential use/send |
| Existing claim, unresolved hold, timeout or ambiguous billing | Stop; retain durable conservative state; no retry |
| Invalid output/source support or missing cost | Preserve private attempt evidence, fail acceptance, stop further sends |

</frozen-after-approval>

## Code Map

- `backend/app/preflight.py`: canonical complete request and hash-bound admission.
  Preserve model/rate/source gates; label the approved pilot estimate accurately.
- `backend/app/budget.py`: unchanged US$0.35 reservation/US$5 project protection,
  identity ownership and holds. No need to raise the application seed.
- `backend/app/{provider_config,generation,sessions}.py`: reuse backend-only loader,
  no-retry bounded transport, source-ready/session lifecycle and candidate validators.
- `evaluation/epic-4/`: add a bounded operator pilot runner with offline default,
  immutable approval/material checks, claims, safe output and private storage.
- `backend/tests/`: existing generation/source/budget fixtures; add focused pilot
  tests. No unrelated browser/container rebuild for a backend/operator-only change.
- `private/evaluation/t1-live-pilot-2026-12-11/`: existing approved evidence/drafts,
  not live authority by themselves. Rebuild current requests instead of sending
  stale drafts. `.env` and all four named PDFs are ignored/untracked.

## Tasks & Acceptance

- [ ] `backend/app/preflight.py` — add enforced provider price ceilings and explicit
  estimate semantics without conflating estimated and exact evidence.
- [ ] `evaluation/epic-4/run_t1_pilot.py` — compose the existing real backend path,
  complete independently referenced evidence, reconciled durable accounting,
  unique call claims and private artifacts. Default offline; explicit approved
  live invocation only after mandatory review. Log no source or raw exceptions.
- [ ] `backend/tests/test_t1_pilot.py` — exercise the matrix using synthetic sources,
  MockTransport, temporary ledgers and denied outbound network; confirm zero sends
  for failed gates and never more than three sends across restarts.
- [ ] Existing preflight/transport targeted tests — verify changed price fields,
  unchanged output/rate/model gates and normal startup remaining disabled.
- [ ] Pilot evidence/readiness/session log — after mandatory implementation/review,
  execute permitted attempts only if all gates pass; assess retained-source support
  privately with the existing rubric and report actual calls, costs and failures.

Given authorised exact source and reviewed evidence, when admitted, then all
existing transfer/source/budget gates still run before the single transport send.
Given returned content, when validators/rubrics run, then traceable quotations and
page references remain mandatory; schema success alone is not factual acceptance.
Given default startup or unapproved input, when invoked, then no real call occurs.

## Investigation Evidence

Existing draft input estimates: Summary187360, Quiz177856, Flashcards175456 tokens;
largest with8192 output195552. Final price-filtered bodies must be rebuilt/recounted.
These are deliberately conservative estimates, not formal context-fit guarantees.
Official [model limits](https://docs.cloud.google.com/gemini/platform/models/gemini/3-5-flash-lite),
[standard Vertex rates](https://openrouter.ai/google/gemini-3.5-flash-lite),
[enforced price filtering](https://openrouter.ai/docs/guides/routing/provider-selection),
and [total usage.cost](https://openrouter.ai/docs/cookbook/administration/usage-accounting)
were checked without authenticated/model API requests. The implementation must
reject unknown billing dimensions rather than mark every fact confirmed by default.

## Implementation Notes

Route dispatch: no unresolved owner intent; real transfers/spending are irreversible,
and composition spans admission, transport and durable evidence. Checkpoint1 applies.
Baseline: `657c37a51079b3e3dd12191326fa7233929ca6ba`. Sprint already review;
actual pilot/full Story4.8 completion is not asserted by this draft.

## Verification

Run only new pilot tests and directly affected preflight/transport tests offline,
then mandatory BMAD reviews. Before live invocation inspect private-file permissions,
Git exclusions, exclusive claims and durable accounting. Never use a live call as
an additional configuration test. Record any failed safety gate with a safe reason.
