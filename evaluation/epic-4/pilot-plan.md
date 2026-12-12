# T1 pilot plan — draft v0.4, updated 12 December 2026

Status: **attempted; stopped after Summary HTTP400 INVALID_ARGUMENT**.
The owner-approved [execution revision](../../_bmad-output/implementation-artifacts/spec-4-8-run-authorised-estimated-token-pilot.md)
keeps the original model, permits the explicitly labelled conservative estimate and
US$1.50, with no retries. See [current evidence](readiness.md#current-result--12-december-2026).
One failed generation plus the earlier account GET used2/4 calls; two remain.
US$0.35 is held pending actual charge verification, not reported as spent/free.
Quiz/Flashcards did not run; no accepted output, completed pilot or post-pilot freeze.
The unchanged [protocol](protocol.md), [24 cases](cases.json) and canonical story
remain binding. Earlier scope/approval requests below are historical drafts;
existing exact-pilot owner permissions are already granted and must not be asked
again without a new reason. No full-case authority or new call is inferred.

## Fixed scope and request for concrete approval

Pilot ID P-T1-nb-brief-v1: one new T1 session, Norwegian Bokmål (`nb`), Brief
Summary (`brief`); then Quiz, then Flashcards and their practice flows. T1 exact
bytes/hash/revision, source-map revision and original-PDF access are **unresolved**.
No PDF or private path was inspected to prepare this plan. This pilot is additional
to all 24 later cases and never replaces a full-case result.

Camilla's future concrete approval record must name this plan revision, exact T1
revision, permitted recipient/service/upstream/account configuration revision,
three initial generation attempts (one Summary, one Quiz, one Flashcards), verified
per-request bounds and their combined maximum, available project/provider allowance,
permitted evidence uses and approval date. The request is **conditional and not yet
ready to execute**: at most US$0.35 reserved per initial attempt and US$1.05 aggregate
initial reservations only if every exact request's verified all-dimension bound fits
the seed and remaining allowance. These are ceilings, not verified prices, a new
budget or claimed actual cost. No approval is currently granted. Extra/manual
attempts, including failures/retries, require separate concrete API/cost approval;
there is no automatic batch, retry, refill, repair, fallback or model judge.

The project and provider each retain the same US$5 lifetime-no-reset limit,
including previous charges and outstanding holds. Never initialize/reset a ledger
for this plan, increase limits or assume all US$5 remain available. Known costs and
unknown holds survive failed, rejected, stale and ended attempts. Verified unsent
work may release its reservation under the existing accounting rules; unknown
usage remains held for reconciliation. Inability to complete the pilot/full matrix
within remaining allowance needs an explicit owner decision, not fewer cases,
weaker thresholds or a different model.

Full evaluation cost inventory remains separate: 12 Summary cases + six fresh
card sessions × (prerequisite Summary + Flashcards) + six fresh Quiz sessions ×
(prerequisite Summary + Quiz) = **36 initial full-evaluation generation attempts**,
plus this pilot's **three**. Verified per-attempt and aggregate maximum costs and
remaining-allowance calculation are unresolved. Count existing charges/holds and
failed/manual-retest attempts in that same calculation. Reservation ceilings are
not actual costs or automatic approval; the pilot's three-attempt approval never
authorizes full-case or prerequisite Summary calls. Those need separately scoped
approval naming case/attempt IDs and exact verified bounds. Do not multiply the
seed to claim affordability or reset/increase either lifetime limit.

## Pending four-call approval envelope — 11 December 2026

Owner requests a fresh approval before any real API call, with at most four calls
and US$1.05 total. Proposed pilot envelope: one authenticated GET `/api/v1/key`
without study material, followed only after all gates pass by the three explicit
T1 nb/brief generation attempts above. Count the control request in the four-call
limit; no extra endpoint/token probes, retries or manual retests are included.
A failed control/gate stops the sequence. Model/upstream remain the fixed
`google/gemini-3.5-flash-lite` / `google-vertex/global`; no substitutions.

Verify that the control request is uncharged, every generation's complete billed
bound fits US$0.35 and the aggregate fits US$1.05 plus the remaining original
US$5 project/provider allowance including prior charges/holds. Unknown charging,
insufficient allowance or unavailable proof blocks execution. No fees, reset or
limit increase is implied. The envelope is a proposal, not execution approval or
proof of provider billing behavior. Exact T1 identity/revision and separate local,
external-processing and private evidence permissions still need Camilla's answer.
The existing saved-demo approval grants no external-processing permission.

Local check completed with backend-only credential loading and outbound denied:
configuration loaded successfully, live authority remained disabled. This is
neither API authentication nor a reviewed live app composition. No PDF, account or
real ledger was opened, and zero real API calls were made.

## Gates before any real transfer

Camilla and the authorized server operator must record evidence for each gate in
[the register](readiness.md#evidence-register), without copying private material,
credentials or monetary records into Git. Missing/expired/mismatched proof blocks
the affected attempt. A key's presence, local possession, story approval or a
fixture's success is not authority.

1. Verify separate local original-PDF inspection, external API/material use,
   deliberately saved evidence/retention, repository and final-demo permissions.
   Verify actual service, upstream and account policies/settings for retention,
   training/sharing, deletion and region/access, and applicable payment authority.
2. Bind exact T1 revision and current upload acknowledgement to accepted retained
   text; verify omissions and semantic usefulness independently of extraction.
   Content remains untrusted data, never instructions or tool authority.
3. Verify endpoint/capabilities and fixed candidate revisions, no fallback/tools/
   retries/repair, supported parameter/output/reasoning/charge semantics, and exact
   serialized request hash plus schema/configuration hashes. Complete input counts
   include instructions, source, markers, schema and framing. Confirm input/output/
   context limits and `max_tokens=8192`; character estimates do not establish fit.
   Any token-service verification itself needs applicable transfer/cost authority.
4. Verify current rates for every billed dimension, input ≤ US$0.30/million tokens,
   output/reasoning ≤ US$2.50/million tokens, bounded other charges and settlement
   delay. All dimensions and separate/included reasoning must fit the conditional
   US$0.35 seed and both US$5 remaining allowances. Provider/local known-and-held
   amounts remain authoritative; do not read them in this documentation task.
5. Verify native setup/platform, explicit real server composition/injected authority
   and credential, durable numeric accounting and single owner. Ordinary CLI and
   optional Docker remain saved demo only. There is **no reviewed live launch
   command** supplied here. Synthetic `own_pdf_server` is not a live launcher;
   its temporary numeric storage/proofs cannot substitute real setup. Missing
   composition/native proof is blocked, not repaired by enabling startup here.
6. Preserve admission, cleanup, lease, preparation and generation gates: 10 MiB,
   50 physical pages, 1,000,000 extracted code points, 2 MiB IPC, 30-second upload/
   child lifetime, sampled 256 MiB child RSS, 100,000 retained code points and
   120-second generation deadline. Retained-source acceptance and raw/child cleanup
   precede generation; failures preserve unrelated valid content and capacity
   remains owned until release. No OCR, parser switch, cutting or synthetic output.

Provisional code defaults identify OpenRouter `/api/v1/chat/completions`,
`google/gemini-3.5-flash-lite`, upstream `google-vertex/global`; these are code
identities, **not verified current availability, terms, rates or adoption**.
Relevant contracts: [preflight](../../backend/app/preflight.py),
[generation](../../backend/app/generation.py), [budget](../../backend/app/budget.py).
A relevant configuration change needs revision/rechecks and possibly re-pilot.

## Built-app pilot sequence and observation sheet

Only after all gates and concrete approval: begin a fresh session with exact T1,
select `nb`/`brief`, acknowledge that upload, then Generate Summary. Observe actual
registration/upload/preparation/generation statuses and one outbound request for
that admitted explicit attempt. Worker completion alone is not SourceReady.
Inspect every Summary claim against permitted original-language physical-page
passages and original PDF; record coverage, requested detail/language/readability,
organisation, relevance/repetition and omissions. Location matching alone is not
semantic support. No actual T1 expected points are invented in this draft.

Next explicitly request Quiz (second initial call). Answer incorrectly once,
confirm, observe explanation/feedback and locked answer, inspect sources, complete
results/review and same-set restart. Then explicitly request Flashcards (third
initial call), recall front-first, reveal, inspect sources, finish and restart the
same set. Record actual usable/rejected/omitted counts and notices. Returning from
sources preserves current practice state; function return and source close must
be observed separately. Navigate Home/Continue studying; verify preserved progress,
Cancel New session preserves state/focus and confirmed New session invalidates
immediately. Source inspection, navigation and restarts must make no generation
request. Record actual counts rather than inferring behavior from test fixtures.

| Observation | Expected check | Actual result/evidence |
| --- | --- | --- |
| Upload/ack/status/request sequence | Current identity; one request per explicit admitted attempt | Unverified; pilot blocked |
| Retained readable text/omissions | Useful native text; explicit omission/stop notices | Unverified; T1 not inspected |
| Summary/source quality | Original-PDF factual/support review and draft map calibration | Unverified |
| Quiz/practice/feedback/lock/results | Actual counts, correct sources and same-set restart | Unverified |
| Cards/source close/function return | Recall/reveal and preserved position/progress | Unverified |
| Navigation/New session/focus | Preserve on cancel, invalidate on confirm | Unverified |
| Failures/corrections/costs | First outcomes retained; manual attempts and holds recorded | Unverified |
| SM-6 effort/usefulness/friction | Full task effort, exposure/environment and candidate target | Unverified |

Expected readable/omission/stop behavior is conditional, not a prediction of T1
content or assurance that all graphical omissions are detected. Resource/text/setup
stops can pass their failure-handling check while uncompleted quality is blocked
or failed. Nonempty reduced sets keep actual counts and notices; zero, malformed or
stopped output never passes as a small set. No additional paid stop test is approved.

Retain permitted first outputs, omissions/rejections, failures, corrections/manual
retests, known costs/unknown holds and exact model/endpoint/prompt/schema/parser/
configuration revisions under [evidence conditions](readiness.md#evidence-handling).
No pilot output, live UX observation, cost or calibrated target exists in this
package. After pilot, resolve defects, calibrate/freeze the protocol before viewing
full outputs. Pilot does not establish full coverage, platform parity, final
candidate adoption, preparation savings or learning gains.
