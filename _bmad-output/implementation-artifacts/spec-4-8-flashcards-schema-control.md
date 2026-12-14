---
title: '4.8 Correct Flashcards provider maxima and run one authorized control'
type: 'bugfix'
created: '2026-12-14'
status: 'done'
route: 'oneshot'
baseline_commit: 'b0674910bf000fa5b273ad9e541a4109b680f000'
story_key: '4-8-pilot-live-study-evaluation-and-freeze-the-original-source-r'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

The owner requests moving to Flashcards, investigating the same JSON-schema
limits as Summary/Quiz, local repair/tests first, and conditionally authorizes
one new API call if that structural problem is found. Inspection confirms two
nested maxItems still sent for Flashcards:10 cards and8 references per card.
Apply the identical provider-only omission, preserving all backend bounds and
source/shape validation; Summary/Quiz wire and all non-schema request fields stay
unchanged. Remote causation for Flashcards is not proven before testing.

Use this explicit new one-call authority for Flashcards08 only, total8 historical
calls. Preserve all permanent01–07 claims and knownUSD0.0169738/held[]. Same
approved six-page source, nb language, accepted Summary05 seed, model/upstream,
8192 output,USD0.35 per-attempt reservation,USD1.50 pilot andUSD5 project limits.
No account/token probes, Summary/Quiz calls, automatic retry/repair/refill or push.
Backend loader alone handles the credential; no agent key/.env content access,
display or logging. Execution follows mandatory local tests and blind review.

Extend the evaluation-only practice runner with an explicit08/flashcards purpose,
not a generic counter/retry. Bind actual accepted/settled Quiz07 lineage, unchanged
prior state/source/seed, current code/schema/request/config/estimate and this
original owner instruction. Retain the real private agent quality assessment of
Quiz07 and its three unresolved explanations. The owner's explicit continuation
supersedes the old07/cards sequence for this separate generation experiment;
never fabricate human Quiz acceptance, waive defects, overwrite initial outputs
or claim full Quiz/pilot quality. Flashcards generation independently uses the
original PDF, not Quiz answers. Old6/quiz,7/cards and7/quiz gates remain unchanged.

Dry/default paths load no key, reserve nothing and send nothing. Cover complete
owned loader/dry/execute/no-replay chains, invalid lineage/quality/authority/ledger
and unknown-cost failure with fake backend/source only. Revalidate actual private
source/seed/preflight and SDK format offline before exactly one authorized send.
Claim/fsync08 before send; preserve initial private response/candidate/result/
subset/actual cost, retain unknown holds, then stop for card quality review.
No further call or implied protocol freeze, full-matrix result or4.8/4.9 closure.
Update current documentation truthfully and retain historical receipts unchanged.

</frozen-after-approval>

## Implementation Notes

One cohesive bounded control: backend/app/preflight.py provider projection,
provider/generation regressions, existing evaluation runner plus owned route
tests, and exact derived Docker/delivery source hashes. No new public API or UI.
No intent gaps: the user already authorizes the one external call conditionally,
and the exact two matching maxima are confirmed. Keep monetary ceilings fixed.

Confirmed exact Flashcards schema projection changes only two maxItems: cards10
and references8. Fixed new schema SHA256
cbc4c0785ff4fefce29182f7fcd301fb4ebe696c6f420bbfdf0a58858f7f3ed3;
fixed owned request830372ca… restores pre-repair1dd8100a… when only old schema
is substituted. Summary/Quiz golden bytes remain unchanged. Backend max10/max8,
nonempty/shape/source checks and inclusive10×8 still execute through MockTransport.
One initial test used c.source_ids instead of c.answer.source_ids; corrected test
field access, no product change.192 schema/generation/practice checks pass in6.05s.
SDK3.7.0 accepts all3 actual wire projections offline, no Client/network/key.

New08 route binds original accepted/settled07, exact prior packet/claim/body/schema/
configuration and all seven claims, retained Summary/source references, existing
zero-cost06 audit and original agent quality assessment with three unresolved
findings. No false human Quiz review is created. New single-call owner instruction
explicitly selects08/cards,8total,maxnew1 and unchanged money bounds. Default/dry,
full execution/replay, failure/unknown hold and nine rebound gate cases covered
with owned data/backend only. Existing6/quiz,7/cards,7/quiz routes still pass.
Only affected preflight/context manifest hashes refreshed in Docker/delivery
inventories; no image build or historical evidence upgrade.

## Review Triage Log

Blind floor8 from56.694kB; all claims checked individually. Other review layers
are skipped as prescribed for oneshot; no separate implementation agent required.
- B1 medium/patch: bind original detailed Quiz07 review by a separate private
  reference and the assessment's detailed_review_sha256, not only the count3.
- B2 medium/patch: reference an independently preserved original owner instruction
  and require exact owner/statement/source/function/material/conditional scope.
- B3 medium/patch: seven coherently rebound07 packet/claim/body/schema/config
  negatives reach the inner lineage checker and never load key/send.
- B4 medium/patch: changed known, unexpected hold and extra ledger are covered
  with refreshed outer bindings; current financial state cannot drift.
- B5 medium/patch: snapshot all pre-existing private fixture evidence except the
  numeric directory and prove packets/results/transports/source/seed/quality/
  instruction/claims remain byte-identical through success and failure.
- B6 medium/patch: add settled-cost invalid-result path, recording charge while
  releasing hold, retaining rejected candidate/result and blocking replay.
- B7 medium/patch: assert response/transport candidate/result/subset/completion or
  stop records, plus ledger and claim08 before dispatch, for all3 outcomes.
- B8 low/patch: exact commands and pinned local environment recorded below.

No deferred finding or intent change. Post-review all106 practice tests pass in
8.18s. Original backend projection repair remains covered by provider/generation
checks;230 preflight/session/provider-config/delivery checks with57 subtests pass.

## Reproducible local verification

From repository root, using existing installations only:
- `.venv/bin/python -m pytest -q backend/tests/test_provider_schema.py backend/tests/test_generation.py backend/tests/test_t1_practice_pilot.py`: initial192 passed in6.05s.
- `.venv/bin/python -m pytest -q backend/tests/test_preflight.py backend/tests/test_preflight_sessions.py backend/tests/test_provider_config.py backend/tests/test_delivery_records.py`:230 passed/57 subtests in1.12s.
- `.venv/bin/python -m pytest -q backend/tests/test_t1_practice_pilot.py`: post-review106 passed in8.18s.
- `/private/tmp/ibe160-model-check/bin/python evaluation/epic-4/check_vertex_schema.py`: SDK3.7.0/all3 wire native+strict pass, zero provider calls.
- Environment inspected: CPython3.14.7, pytest9.2.0, uv0.12.15 on existing macOS
  installation. No frontend/runtime installation, full UI rerun or image build.
Final actual request SDK/dry diagnostic and body/schema/packet hashes follow
post-review private preparation; no execution-ready binding predates that review.


## Final private checks and actual authorized08

Post-review private packet SHA256
0566d921f6e5b728470c101a88fff57be2e88ee3aef72af3db7d489738f0b029
binds final corrected request SHA256
ddb705513893944c7b4c97584c3621988e86360663e1e42fc751c2856c34be0e
and schema cbc4c078…. Restoring only old Flashcards schema gives ad8a1578…;
no non-schema request field changes. Final estimate181352 input/8192 output fits
250000 input/1048576 combined, but remains engineering estimation, not exact
counting. Conservative bound335052800 fits350000000; prior known16973800 plus
reservation350000000 fits1500000000 pilot/5000000000 project ceilings.

- `.venv/bin/python /private/tmp/ibe160-flashcards08-dry.py`: actual source/seed/
  authority/preflight passes with credential loader/socket/DNS denied; no sends.
- `/private/tmp/ibe160-model-check/bin/python /private/tmp/ibe160-flashcards08-sdk.py`:
  exact final body, native schema, strict conversion and GenerateContentConfig
  pass on existing google-genai3.7.0, no Client/key/provider request.
- Source/config/built/evidence hashes and116 requirement bindings verified. Full
  link checker still has the separately tracked pre-existing README HTML-anchor
  parser gap; no full integrity PASS or new image is claimed.

One real08 executed after conditional owner authority, review and dry checks.
run_id t1-practice-1797282836089321000: HTTP200, finish_reason stop, backendaccepted.
Ten initial cards; eight retained in original order: card1,2,4,6,7,8,9,10.
card3 and5 omitted, no refill. Eight accepted sources. card3 has one nonmatching
quotation on physical2; card5 has a nonmatching quotation on physical5 alongside
a valid second reference. The whole invalid card is excluded. The two bad quotes
are neither exact nor NFC/whitespace-normalized substrings on their cited page
or any other retained page. No source text or returned content is copied here.

Read-only revalidation of the actual typed candidate against the retained source
reproduces every accepted field/source/notice except session-derived documentId.
This verifies source-gate/subset behavior, not factual quality of eight cards.

Actual usage cost7208600 nanodollars (USD0.0072086). Known total24182400
(USD0.0241824),held[]. Claims01–07 hashes unchanged;08 permanent,8/8 used,0 left.
Owners released. Result SHA256
61386bdaa7e9a55e2adcd60c802a984df2ffd6b8fc7ddd6235e0de01b99d0ee6.
Exact request/redacted response/typed candidate/result/subset/completion are
immutable0600/Git-ignored. Backend alone handles key; agent never reads/displays/
logs .env/key values. No Summary/Quiz/account/token probe, repeat or push.

Matching schema structure was confirmed locally; this corrected request is
remotely accepted. No paid old-schema comparison was made, so a prior Flashcards
HTTP400 root cause is not claimed. Card factual/support quality, eight-of-eight
small-set review, rejected-item analysis and owner review remain pending, as do
Quiz findings, actual practice UX, calibration/freeze/full evaluation/platform
follow-ups.4.8/4.9 remain review/incomplete. Any ninth call needs new explicit
scope/authority and current bindings; monetary ceilings and history do not reset.


## Later offline quality review - 14 December 2026

At the owner's request Codex reviewed all eight displayed cards in original order
against the original PDF and hash-checked original-page renders. Source-relative
whole-card correctness8/8, semantic support8/8, same-item joint8/8 and displayed
locations/exact quotations8/8. No observed blocking answer/source defect; one
optional editorial observation in card9 repeats the source's abbreviated wording.
Initial10 cards/11 references and card3/5 rejection history are preserved. This
is not10/10 for initial output or owner factual acceptance/full pilot completion.
See [quality review](../../evaluation/epic-4/flashcards08-quality-review.md).
Zero new API calls/key access, original evidence/accounting/claims unchanged.
