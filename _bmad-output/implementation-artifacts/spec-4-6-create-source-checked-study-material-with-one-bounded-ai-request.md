---
title: '4.6 — One bounded source-checked generation attempt'
type: 'feature'
created: '2026-12-11'
status: 'done'
baseline_commit: 'd70e4072d662638528c9a820b800febd3a11d62f'
route: 'dispatch'
story_key: '4-6-create-source-checked-study-material-with-one-bounded-ai-req'
review_loop_iteration: 0
context:
  - '{project-root}/_bmad-output/implementation-artifacts/epic-4-context.md'
  - '{project-root}/_bmad-output/planning-artifacts/epics-drafts/story-4-6.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Own-PDF requests lack a bounded dispatch/validation/settlement/publication chain.

**Approach:** Connect authority, preflight, accounting and validators through one HTTPX adapter and offline harness. All seven canonical Story 4.6 blocks remain binding.

## Boundaries & Constraints

**Always:** Explicit function intents bind current SourceReady/ack/settings/attempt and shared heavy slot atomically. No extra workspace/queue/permit or replay dispatch; manual retry gets a distinct bound intent/attempt identity. Busy preserves ready/accepted work. Status/navigation/practice never generate.

One monotonic 120-second deadline covers admission through publication. Recheck owner/lease/ack, exact 4.5 body/configuration and applicable authority/evidence before send. Durably reserve via 4.4 first; provably unsent holds need verified numeric release. Preserve US$5/8192/rate ceilings/conditional US$0.35; absent real proof/ledger blocks.

Send exact bytes once to fixed verified routing. Disable retries/fallback/tools/redirects/repair/refill/partial streams. Independently bound response receipt/decoding. Keep controls responsive; invalidate first, close/join resources before permit release. No provider cancellation/deletion/billing promise.

Reuse shape-first/source validators: any bad Summary reference rejects all; cards/Quiz filter whole bad items only after valid shape, requiring nonempty sets/actual counts. Preserve original-span/NFC/whitespace and inert rendering. Model text never chooses app metadata/actions. Attach observed notices, never quality proof.

Publish complete results atomically for the current timely function attempt only. Failures preserve unrelated accepted work/practice; no demo substitution. Settle trustworthy actual charges despite failure/staleness/end. Unknown usage keeps holds; excess charges/accounting faults block. Accounting receives numbers only; release transient content/handles without history/content logs.

**Never:** Real provider/account/key access, paid calls, ledger setup, purchase or push. Owned fixtures/numeric directories and fake HTTPX transport only; network denied. Real defaults block; synthetic facts cannot enable real dispatch. Saved flows remain key/provider/ledger-free. No new UI/steps or continuation. One local commit/log; grouped manual review.

## I/O & Edge-Case Matrix

| Given | When | Then |
|---|---|---|
| Eight function/language/level fixtures | Explicit attempt | One exact dispatch, canonical sources/result and numeric settlement |
| Duplicate/manual retry/shared-slot busy | Admit | No replay/queue; distinct retry; valid state preserved |
| Missing/changed gates or reservation failure | Before send | Zero transfers; safe typed failure; no guessed free usage |
| Slow/oversized/redirect/refusal/truncated response | Receive/decode | Bound/deadline stop, no fragments/retry; unknown holds retained |
| Shape/source/item/zero-item/hostile fields | Validate | Whole shape first, correct whole-result/item rules |
| End/expiry/cancel/stale/config change/control traffic | Work/finish | Responsive controls, no late revival; cleanup before release |
| Known/unknown/duplicate/above-reserve charges, write fault/restart | Finalize | Truthful numeric accounting or held/blocked recovery |
| Saved flows/dummy key | Build/start/study | No provider/preflight/ledger interaction or silent fallback |

</frozen-after-approval>

## Code Map

- `backend/app/sessions.py`: sole authority/heavy slot/tasks; own sources currently fail saved-only `_view/read` and starters. Preserve saved/lazy paths.
- `backend/app/preflight.py`: exact plans/evidence; distinguish source versus generation attempt. Real defaults disabled.
- `backend/app/budget.py`: synchronous numeric durability; slow IO outside session lock/event loop, join owned work after cancellation.
- `backend/app/{summary,quiz,flashcard}_validation.py`: reuse canonical source/result acceptance.
- `backend/app/contracts.py`, `main.py`: existing routes are demo/empty-body only: extend own document/failure and bound intent identity so replay differs from manual retry.
- `pyproject.toml`: inspected installed HTTPX2 2.17.0 async/mock/raw/retry interfaces; promote exact dev pin to runtime. Delivery package checks need updating.

## Tasks & Acceptance

- [x] `backend/app/generation.py`: service/HTTPX adapter, strict envelope/usage/outcomes; independent 1MiB raw JSON cap, identity encoding/no unbounded decompression; disabled default.
- [x] `backend/app/{sessions,preflight,budget}.py`: ownership/gates/numeric accounting, single deadline, cleanup and atomic publication; no study references retained for settlement.
- [x] `backend/app/contracts.py`, `scripts/export_contracts.py`, `frontend/src/api/{schema.json,types.ts}`: minimal document/status extensions; preserve canonical accepted results/routes/UI.
- [x] `backend/tests/test_generation{,_sessions,_transport}.py`: matrix/eight variants, dispatch/deadline/cleanup, numeric faults/restart and saved regressions.
- [x] `pyproject.toml`, `uv.lock`, `.dockerignore`, `deployment/context-files.json`, `scripts/smoke_containers.py`, README/evidence/sprint/spec/log: runtime pin, safe delivery/docs, mandatory review and one commit.

**Acceptance:** Given offline fixtures, when the chain runs, then canonical obligations pass or missing real/platform proof stays blocked. Given absent keys/accounting, when saved flows run, then normal learning stays independent.

## Implementation Notes

Implemented one owner-bound dispatch chain, with server-issued intent replay protection, off-loop joined numeric work, strict 1MiB transport decoding, canonical validation and atomic relevant publication. Defaults and synthetic/live isolation remain fail-closed. See [dated evidence](story-4-6-verification-2026-12-11.md) for executed matrix coverage and evidence limits. Mandatory three-layer review completed; seven small code/test entries patched, two negligible bounded-CPU findings rejected, repeated broad-run request rejected, one medium/unverified platform evidence obligation deferred. Final affected verification: 547 passed; contract agreement and reviewed image probes passed.

## Spec Change Log

## Review Triage Log

All three mandatory layers completed before triage. Edge-case hunter returned no findings. Blind finding-floor arithmetic is review metadata, not a defect.

| ID | Finding | Verdict, evidence and route |
|---|---|---|
| B1 | Repeated preflight builds hold lock | low — Calls are synchronous and were already present in 4.5. An owned maximum 100,000-character build measured 6.162ms locally; no harmful control delay is demonstrated. Moving authority checks outside the lock adds races/complexity beyond a direct correction. Reject under the low/complexity rule; retain bounded local checks. |
| B2 | JSON decoding on event loop | low — Independent 1MiB input cap bounds both decodes; an owned 900kB flat payload decoded in 2.303ms. Publication has a final monotonic check and outer timeout; no late publication or material control stall demonstrated. Reject costly off-thread lifecycle complexity for this negligible bounded operation. |
| B3 | Deadline can expire during client construction | medium — Final owner recheck precedes synchronous HTTPX setup, and no clock sample follows setup. A clock advanced during request construction reaches send. Patch: sample immediately before sent marker/send, with an offline regression. |
| B4 | Indefinite cleanup / release-target evidence | maybe-false — Joined cleanup deliberately retains ownership; synthetic held-close tests prove that invariant, not actual production HTTPX or OS hangs. Whether real close/fsync can exceed the target/orphan bound remains unverified and requires native fault-injection/unscaled lifecycle evidence. Defer medium/unverified platform evidence; never detach resources merely to free capacity. Add a normal-close target assertion with lifecycle test changes. |
| B5 | Falsey malformed envelope control fields accepted | medium — `refusal:false`, `tool_calls:{}`, `function_call:[]` pass truthiness and can accept otherwise valid content. Patch direct absent/null/allowed-empty-list predicates; add malformed cases. |
| B6 | Simultaneous admission missing | medium — Current replay/busy coverage calls sequentially; no concurrent real-owner barrier covers contention. Patch tests for same intent and different functions, exactly one reservation/dispatch. |
| B7 | Cross-session / stale-attempt late result missing | medium — Lifecycle tests cover end/expiry/config, but do not submit another workspace/source identity. Patch focused isolation tests and unchanged current result/attempt assertions. |
| B8 | Inclusive cap and chunked overflow missing | medium — Oversize is currently a single chunk; no exact-cap success. Patch transport boundary tests using a valid padded envelope and multi-chunk overflow. |
| B9 | Non-synthetic HTTPX configuration untested | medium — All executed adapter calls use MockTransport synthetic branch. Patch offline interception of real transport/client construction with explicit dummy injection; assert fixed route/header/TLS/retry/proxy/redirect settings and one send without a socket. |
| B10 | Run broad suite again | false — Every reported failing category has a passing targeted replacement: refreshed context hashes, two changed SourceReady expectations, and 13 permission-blocked cases within 87 passing affected tests. No unresolved failure was identified. User explicitly requests targeted checks and no repeated broad runs. Reject; run final affected checks after patches. |
| V1 | Server-issued intent rejection unverified | medium — Preverified gap: valid-schema wrong/function-foreign tokens are absent from real-owner tests; Spy tests cover routing only. Patch arbitrary/foreign token cases asserting unchanged intent/attempt/slot/funds and zero dispatch. |


## Verification

Final affected run: **547 passed in 3.84s**, including 94 generation/contract checks. Reviewed linux/arm64 image rebuilt after the transport patch; eight offline variants and both default-launcher key modes passed. Native frontend production build was reused because the review patch changed backend transport/tests only. `check_contracts.py`, frozen-block equality, manifest source/hash checks and `git diff --check` passed.

Run targeted chain/financial tests, affected saved/API/contract/build/context checks and available isolated native/container evidence. Reuse unaffected tests; no real calls/private extraction; mark unavailable Windows/provider/quality proof.
