# Story 1.3 verification — 3 December 2026

## Owner acceptance update — 4 December 2026

Camilla approved the combined Epic 1 implementation and reported successful manual
session ending on macOS. All six independent service acceptance blocks below
already have passing technical evidence and mandatory code review is complete;
sprint Story 1.3 is now **done**. Existing tests were reused without rerunning them.
Owned-clock expiry checks are explicitly allowed; a real 31-minute wait is not a
missing service criterion. This decision does not pass Story 1.1's Windows gate,
Story 1.2's full human factual review or the later UI's accessibility checks.
See the [current combined decision](epic-1-review-2026-12-04.md).

## Scope and result

Technical service integration passes on the native macOS environment using the
locked CPython 3.14.7 / pytest 9.2.0 / Node 26.8.2 / npm 11.19.1 baseline.
The final post-review backend run passed **180 tests**, including **50 session cases**.
Canonical contracts/types, frontend lint/build, unchanged four-variant asset
verification and actual loopback session lifecycle/restart also passed.

This is service/contract evidence. It does not certify complete human factual
review of Story 1.2's summaries, Windows execution, a future browser controller,
confirmation/reader UI, accessibility, parser processes, Docker or live generation.
Existing Story 1.1 Windows/manual-accessibility and Story 1.2 full human-review
limits remain open. No provider use or external material transfer was authorized.

## Final post-review verification

After the targeted patch run (84 session/bootstrap cases), the parent inspected the
patches and ran the complete required checks once. Every command below exited **0**:

| Command | Final observed result |
| --- | --- |
| `UV_CACHE_DIR=/private/tmp/ibe160-uv-cache uv run --locked --offline pytest backend/tests` | **180 passed in 2.47s**, including 50 session cases on native macOS. |
| `UV_CACHE_DIR=/private/tmp/ibe160-uv-cache uv run --locked --offline python scripts/check_contracts.py` | Backend schema and generated TypeScript agree. |
| `npm --prefix frontend run lint` | oxlint, no errors. |
| `npm --prefix frontend run build` | TypeScript and Vite production build pass, 19 modules, 69ms Vite build. |
| `UV_CACHE_DIR=/private/tmp/ibe160-uv-cache uv run --locked --offline python scripts/verify_demo_data.py` | nb-brief, nb-detailed, en-brief, en-detailed: valid. |
| `UV_CACHE_DIR=/private/tmp/ibe160-uv-cache uv run --locked --offline python scripts/smoke_sessions.py` | Native no-key/dummy-key isolation, capacity, fixed variants, heartbeat, repeated ending and shutdown/restart pass; no external traffic or protected-file/cost changes. |
| `git diff --check` | No output/errors. |

The final native test used the approved loopback permission because restricted
execution cannot bind the local port. It did not allow external connections.
A separate no-network mocked-client probe checked all five stateless operations,
explicit caller handles and cookie/cache/referrer options; it also confirmed the
helper validates the envelope rather than every nested response field.

The initial outputs below remain historical evidence; the final table supersedes
their pre-review test count. No PDF, summary-content or human-review rerun was
necessary: those assets did not change.

## Initial executed commands and observed outputs

Commands ran from the repository root. The sandbox denied uv's default home-cache
write, so `UV_CACHE_DIR=/private/tmp/ibe160-uv-cache` was set for Python commands;
no dependencies, pins or locks changed. Exit status was **0** for each successful
command below. Output excerpts are literal; the full pytest progress is included
without its environment/root-directory preamble.

Initial pre-review run: `UV_CACHE_DIR=/private/tmp/ibe160-uv-cache uv run --locked pytest backend/tests`

```text
collected 170 items

backend/tests/test_bootstrap.py ..................................       [ 20%]
backend/tests/test_demo_data.py ....................................     [ 41%]
backend/tests/test_sessions.py ........................................  [ 64%]
backend/tests/test_summary_validation.py ............................... [ 82%]
.............................                                            [100%]

============================= 170 passed in 2.37s ==============================
```

`UV_CACHE_DIR=/private/tmp/ibe160-uv-cache uv run --locked python scripts/check_contracts.py`

```text
Backend schema and generated TypeScript agree.
```

`npm --prefix frontend run lint`

```text
> ai-study-buddy-frontend@0.1.0 lint
> oxlint
```

`npm --prefix frontend run build`

```text
> ai-study-buddy-frontend@0.1.0 build
> tsc -b && vite build

vite v8.4.0 building client environment for production...
transforming...
✓ 19 modules transformed.
rendering chunks...
computing gzip size...
dist/index.html                   0.47 kB │ gzip:  0.30 kB
dist/assets/brand-B5kww7S8.svg    1.31 kB │ gzip:  0.78 kB
dist/assets/index-BqbPRgx4.css    7.56 kB │ gzip:  2.44 kB
dist/assets/index-DNlnwtPs.js   224.19 kB │ gzip: 70.10 kB

✓ built in 51ms
```

`UV_CACHE_DIR=/private/tmp/ibe160-uv-cache uv run --locked python scripts/verify_demo_data.py`

```text
nb-brief: valid
nb-detailed: valid
en-brief: valid
en-detailed: valid
```

`UV_CACHE_DIR=/private/tmp/ibe160-uv-cache uv run --locked python scripts/smoke_sessions.py`

The first restricted attempt could not bind `127.0.0.1` (`PermissionError`, exit
1); the approved native loopback run then completed successfully with exit **0**:

```text
PASS: native no-key/dummy-key session isolation, two-workspace admission, fixed saved variants, heartbeat, safe repeated ending, clean shutdown/restart; no external traffic or protected-file/cost changes.
```

`git diff --check` completed with exit **0**, no output.

## Matrix-to-test evidence

Names below are in `backend/tests/test_sessions.py` unless otherwise stated.
Synthetic negative/control data is labelled under `backend/tests/fixtures/sessions/`;
positive production integration uses the independently approved assets unchanged.

| Spec matrix row | Executed evidence |
| --- | --- |
| Admission | `test_atomic_admission_up_to_two_without_eviction_or_queue`; `test_create_rejects_missing_choices_ack_and_client_authority` (9 cases); `test_no_create_fields_are_implicitly_borrowed` (4 cases); native smoke's third admission returns `capacity` without changing the other sessions. |
| Isolation | `test_independent_clients_explicit_handles_fixed_choices_and_owned_responses`; `test_admission_owns_snapshot_and_cancel_confirmation_preserves_accepted_material`; `test_atomic_acceptance_mutation_boundaries_failure_preservation_manual_retry`. Distinct HTTP clients share only the authority, use distinct explicit handles/document instances, receive no cookie and cannot borrow implicit choices/acknowledgement. Returned and adapter-retained nested data is detached. |
| Lease | `test_lease_exact_boundary_checked_before_every_contact` (read/heartbeat/new-attempt); `test_quiet_reading_heartbeat_no_absolute_cutoff_and_wrong_handle_no_renewal`; `test_server_work_never_renews_and_expired_publication_cannot_recreate`; `test_publication_rechecks_lease_after_validation`; text-free controls reject client timestamps/settings/completions. Five hours of accepted heartbeats remain valid; exact expiry and uncertain-wake reads reject. |
| Ending | `test_confirmed_end_invalidates_before_delayed_cancellation_and_holds_slot`; `test_admission_owns_snapshot_and_cancel_confirmation_preserves_accepted_material`; native repeated end/read/other-client checks. Unknown/repeated ends are safe; cancellation is no command. Server invalidation precedes task cancellation; delayed/unreachable responses cannot restore server authority. Browser synchronous clearing is a documented future-consumer obligation, not a UI verification claim. |
| Cleanup/restart | `test_operating_sweep_releases_actual_task_snapshot_and_summary_references` uses weak references to prove actual task/snapshot/material release at the owned-clock 30-minute-plus-30-second sweep point; `test_running_maintenance_releases_orphans_without_further_client_contacts` exercises the real maintenance loop with an accelerated interval and release under the five-second target; `test_shutdown_joins_owned_tasks_and_sweep_restart_restores_nothing`; native smoke restarts real processes with previously active handles unavailable. Delayed adapters keep capacity until actual exit. |
| Publication | `test_atomic_acceptance_mutation_boundaries_failure_preservation_manual_retry`; `test_publication_rechecks_lease_after_validation`; shared `test_summary_validation.py` and unchanged `test_demo_data.py` coverage. Whole acceptance reuses `accept_summary`; invalid settings/shape/source leave earlier full content/source/notice bundles unchanged. |
| Stale work | `test_wrong_session_older_duplicate_and_ended_results_are_stale`; `test_server_work_never_renews_and_expired_publication_cannot_recreate`; `test_internal_loader_failure_is_safe_no_automatic_retry`. No view/navigation state enters relevance, no completion HTTP endpoint exists, and only an explicit new request creates an attempt. |
| Privacy/key independence | `test_privacy_failures_and_logs_never_echo_raw_input_header_or_paths`; `test_internal_loader_failure_is_safe_no_automatic_retry`; `test_admission_asset_failure_safe_does_not_hold_capacity`; `test_controls_are_text_free_no_body_completion_or_time_authority` (3 endpoints); `test_fresh_process_network_denied_key_independence_and_protected_files` (6 cases: accepted/source-rejected/shape-rejected × no-key/dummy-key). Networking is denied before app import; body/header errors are content-free; asset/review/cost bytes are unchanged and no cost directory appears. Native processes also deny outbound connections and compare protected bytes. |

## Six canonical acceptance blocks

1. Canonical pure contracts define random capability/attempt/document-instance IDs,
   fixed choices, acknowledgement, remaining-duration units and discriminated safe
   outcomes. Generated types agree before the stateless client consumes them. One
   lifespan-owned store is the only authority; no later UI or provider is needed.
2. Admission/isolation tests prove fresh fixed settings and acknowledgement per new
   document instance, distinct per-client handles and atomic two-workspace capacity
   including delayed cleanup. The runtime loader authenticates the pinned approved
   PDF/snapshot and only the requested hash-bound candidate.
3. Owned clocks prove renew-before-expiry, rejection at the exact boundary, no
   server-work/client-timestamp renewal and no absolute cutoff. Real maintenance
   and weak-reference checks prove orphan cleanup/task release without a real
   30-minute wait. The production sweep constant remains 30 seconds.
4. Confirmed ending invalidates before cancellation/release and is idempotent.
   Cancellation sends nothing. Delayed release holds capacity; restart restores
   nothing. Future browser clearing/heartbeat/wake rules are documented in README
   and client comments; browser behavior remains subsequent work.
5. Publication reuses strict complete Summary/source acceptance under the same
   ownership/lease/current-attempt lock and swaps the entire accepted result.
   Failure preserves prior material. Stale/duplicate/wrong-session work cannot
   reconstruct data; no automatic repair/repeat/fallback or navigation coupling.
6. Independent multi-client, network-denied fresh-process, owned-clock and native
   lifecycle checks pass, with safe exposed/logged failures and unchanged assets,
   review records and cost state. Actual factual/demo acceptance stays separate.

## Implementation observations and limits

The exact-boundary test found a floating-point subtraction edge during development;
expiry now compares `now >= last_contact + 1800` directly, and all three contact
operations reject at the boundary. Publication rechecks that deadline after
validation without renewing it.

The default saved adapter does bounded local reads with no worker/executor/thread
that can outlive cancellation. An owned deliberately delayed cancellation fixture
proves capacity is retained until actual task exit; the service does not report an
early release. Shutdown joins owned tasks and the sweep before dropping the store.
No production slow-disk fault injection or future parser cleanup is claimed.

No ordinary history, browser storage/controller, UI/design, upload/parser, model
SDK, provider/token/billing request, cost initialization, extra worker or Docker
was added. Device originals are never opened through the API; shared approved
assets and review records remain unchanged. The one local story commit, review
triage, sprint status and session log are finalized by the parent workflow.

## Review patches and additional regression evidence

All 14 reviewer findings have individual verdicts in the spec. Eleven patch rows
(ten root causes including the duplicate delayed-task finding) are resolved; three
low-risk rows are rejected with reasons. Nothing was deferred and no approved
requirement was changed. Additional cases prove:

- `test_default_loader_binds_candidate_to_admitted_manifest`: a coordinated changed
  candidate/manifest cannot replace the identity admitted into the existing session.
- `test_superseded_owned_attempts_are_bounded_until_actual_release`: two unreleased
  tasks maximum per workspace; 100 further starts return capacity without renewal,
  replacement, queue or loss of accepted material; explicit retry works after exit.
- `test_success_then_loader_exception_preserves_exact_accepted_bundle_without_retry`
  and `test_stale_loader_exception_cannot_reject_loading_replacement`: exception
  paths preserve full accepted material and the current replacement attempt.
- `test_unattended_expiry_running_material_retains_capacity_until_release`: operating
  sweep invalidates active retained task/material at the owned 1830-second point;
  capacity stays occupied until actual weak-reference release at 1835 seconds,
  before the 31-minute ceiling, without another client contact.
- `test_control_body_limit_runs_before_json_parser` and
  `test_chunked_control_body_stops_receiving_before_downstream_parser`: 4096-byte
  cap applies before JSON parsing even without Content-Length.
- Malformed UTF-8, forbidden origin, method/path and unexpected-failure cases use
  content-free typed outcomes with common no-store/security headers.
- `test_serialized_wire_schema_requires_defaulted_response_fields`: discriminators
  and heartbeat interval are required in wire schemas/types, while internal defaults
  remain usable.

Known limits remain explicit: small bounded default disk reads/validation are
synchronous; production slow-disk fault injection was not performed. The stateless
client trusts complete typed backend responses after checking their envelope; it
is not a duplicate nested runtime validator. No current UI consumes these methods.
Full human factual review, Windows and later browser/UI criteria remain unverified.
