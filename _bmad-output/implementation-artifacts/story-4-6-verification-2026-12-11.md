# Story 4.6 verification — 2026-12-11

All generation evidence uses owned synthetic text, exact in-process HTTPX
MockTransport and temporary numeric directories. No real credential, provider,
account, project ledger, private PDF or paid operation was accessed. Synthetic
proofs cannot enable the real transport.

- Implementation targeted chain/session/preflight/budget/saved checks: 272 passed.
- New generation chain/transport/lifecycle checks: 69 passed; standalone frontend
  schema boundary check passed. Later focused fault-latch cases: 2 passed.
- Native frontend production build and generated contract agreement passed.
- One broad implementation run: 983 passed, 1 skipped, 19 failed. Four failures
  were stale delivery hashes, two were intentionally changed SourceReady read
  expectations (fixed; both variants passed), thirteen were sandbox loopback
  restrictions. No second broad run. After hash refresh and local loopback access,
  affected context/network/upload-transport/smoke modules: 87 passed in 5.91s.
- Local hash-bound build: exact 63-file allowlist; synthetic private/cost exclusions
  passed. Image `ai-study-buddy-demo:story-4.6`, linux/arm64, initial image config
  `sha256:73aaf02deb9d4d7cc8faccc4eb4314eb53d2c760b3dd66e56bce2d9bbc0fbb66`.
- `scripts/verify_generation_container.py`: eight complete variants passed in
  read-only, UID10001, init, cap-drop, pids64/memory256MiB/tmpfs16MiB container;
  network=none, no mounts. Exact body, canonical sources, one dispatch, replay
  deduplication, numeric settlement and saved lazy independence verified. Initial
  probe fixture lacked the required Summary heading; fixture corrected and probe
  passed without a runtime change or rebuild.
- Final default launcher checked without a key and with the owned dummy key:
  startup guard before app import, package inventory (HTTPX2 2.17.0 runtime,
  no pytest/Node/uv), exact native/image source+asset hashes, runtime hardening,
  loopback serving and clean diagnostics passed in both modes.

## Matrix audit

| Frozen row | Executed coverage |
|---|---|
| Eight variants | `test_eight_complete_chains_exact_body_sources_and_settlement`; container probe |
| Duplicate/retry/busy | `test_distinct_manual_retry_busy_controls_and_preserved_results`; eight-variant replay |
| Changed gates/reservation | `test_failed_gates_never_transfer`; `test_change_during_numeric_reservation_never_sends_and_releases_provably_unsent` |
| Bounded response/deadline | `test_rejects_without_retry_and_closes`; `test_deadline_during_receipt_closes_before_return_and_keeps_unknown_usage`; `test_total_deadline_stops_indefinitely_pending_body_and_keeps_unknown_hold` |
| Shape/source/item/hostile | `test_shape_first_and_whole_item_source_rules`; `test_observed_omission_notices_attached_and_excluded_gap_rejected` |
| End/expiry/cancel/stale/control | `test_controls_invalidate_first_and_join_local_request_before_slot_release`; reservation/validation/blocked-settlement lifecycle tests |
| Numeric outcomes/fault/restart | `test_invalid_result_unknown_and_excess_charges_are_truthful`; ambiguous-usage and settlement-fault tests; existing budget tests |
| Saved/dummy-key independence | saved session regressions; container lazy-import probe and two default-launcher modes |

## Evidence limits

Timeout behavior includes a scaled real asyncio deadline for indefinitely pending
receipt and injected monotonic boundary checks; this is not an unscaled 120-second
network endurance measurement. Native macOS and isolated Linux/arm64 evidence
establish local behavior only. Native Windows remains unsupported/unverified as
recorded in prior stories. Actual provider/routing/policy/account/context/count/
rate/usage/settlement/lifetime proofs and explicit spending/transfer authority remain
absent and blocked. No T1–T3 quality evaluation or collective manual Epic acceptance
is claimed. Browser continuation belongs to Story 4.7.

## Reviewed final state

All three mandatory review layers completed. Seven direct code/test entries were
patched: last-moment deadline check, falsey malformed message controls, server
intent rejection, simultaneous admission, source/session isolation, inclusive/
chunked response limits, and offline non-synthetic transport configuration.
Native bounded-work spot measurements were 6.162ms for a maximum retained source
build and 2.303ms for large flat JSON decode; no harmful control stall was shown.
Two low/complexity suggestions and a request for another broad run were rejected
with evidence in the spec triage log. One medium/unverified cleanup-platform
obligation is appended to deferred-work.md: actual stuck HTTPX-close/filesystem
faults need native/unscaled five-second/31-minute evidence. Normal close meets the
five-second target in executed isolation tests; no resources are detached to meet it.

Final consolidated affected suite after patches: **547 passed in 3.84s**, including
94 generation/contract cases. Command scope: generation*, preflight*, budget*,
saved Summary/Quiz/cards sessions, preparation contracts, container context and
smoke helper tests. No second whole-project run. Contract agreement, unchanged
approved frozen block, no project cost directory and clean diff formatting passed.

The transport source change required a final hash refresh and local rebuild.
Reviewed image config: `sha256:00277e6ab5c95c05d90861be5c8bdb401e7cc85ba210608c265933e82088d01b`;
manifest: `sha256:92b9099c45fa058ae2d609205d4ca94ca6c515455cb27d6f679fe64094eb4653`.
Eight network=none generation variants passed again. Both keyless/dummy-key
standard launcher hash/package/hardening/serving/log checks passed against this
image. Frontend build/source remained unchanged by the review patches and its
native-built bytes matched the reviewed image.
