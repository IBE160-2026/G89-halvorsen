# Story 4.4 accounting verification — 9 December 2026

Implementation and mandatory three-layer review complete; sprint **review** retains
Windows and the agreed collective Epic 4 owner review. Every monetary fixture is
synthetic, not actual account evidence. No real ledger/account/key/provider-limit
setup, PDF extraction, provider call, purchase or push was performed.

## Numeric and durable contract

Version-1 state contains only known charges and ordered positive held amounts in
integer nanodollars (1 USD = 1,000,000,000 units), with strict schema/version limits.
Exact decimal conversion rounds upward; floats/nonfinite/unsupported values fail.
Fixed US$5 allowance and conditional US$0.35 seed do not establish pricing, context,
provider lifetime cap or spending authority. Later integration owns those gates.

Only explicit verified operator setup/reconciliation can establish monetary state;
missing/corrupt state never initializes zero. Live owner-local capabilities have no
study objects/identities. Weak completed bookkeeping preserves duplicates for live
handles without indefinitely retaining released handles. Unknown usage keeps holds;
reopened holds pause admission. Actual charges survive invalid/ended study outcomes;
above-reserve charges remain truthful, retain a hold and block further admission.

All storage operations are anchored to the opened directory. Numeric writes flush
and fsync, atomically replace, fsync the directory, verify written/canonical inode
and exact bytes, and recheck ownership before permission. Complete pending state is
durably promoted before reconciliation can consume its charges/holds. Faults poison
admission. Unsafe/corrupt partial sidecars remain blocked for operator investigation.

An owned fixture proved native flock alone does **not** block a Docker Desktop
container on the same bind mount. The empty atomic `budget.owner` directory adds
cross-kernel exclusion. Crash leaves a blocked claim; recovery requires independently
verified shutdown of ALL owners, never age/PID guessing. No IDs/times are persisted.

## Executed final checks

```sh
uv run --locked pytest -q backend/tests/test_budget.py backend/tests/test_budget_storage.py backend/tests/test_container_context.py::test_accounting_directory_and_all_sidecars_excluded_before_transfer
```

**92 passed in 0.71s**: 91 numeric/storage cases plus runtime-directory exclusion.
This covers every frozen matrix row together with the mounted probe below: exact
allowance/rounding/schema bounds, concurrent arrivals/owners, both completion orders,
over-reserve below-cap blocking, delayed/duplicate/mismatched capabilities, unknown
restart, monotonic recovery, actual subprocess crashes before/after reservation and
settlement replacement and during pending reconciliation, partial-write/flush/fsync/
replace/permission failures, dangling symlinks/FIFOs, directory/next-file substitution,
fork ownership, and saved startup importing no accounting module. No case skipped.

Earlier affected bootstrap/demo/Quiz/Flashcards/session/context suite: **312 passed**;
its one sandbox-denied listener test subsequently passed with local socket permission.
Unaffected saved behavior is reused; no broad UI rerun was needed. All 12 review
findings have individual evidence/verdicts in the spec and were corrected; none deferred.

## Final local container

```sh
uv run --locked python -c 'from scripts.docker_demo import build; build(tag="ai-study-buddy-demo:story-4.4")'
uv run --locked python scripts/verify_budget_container.py
```

Final manifest: `sha256:74d2344f4289c32f404c1a4ab772234764d5a08f445d5ffa3be0c74015fe92f9`.
The exact **61-file** hash-bound staged context and numeric sidecar exclusions passed.
The unchanged frontend production build was reused from the exact matching cache.

Final probe passed on observed **Darwin/arm64** and asserted **Linux/arm64** Python:
uncontended acquisitions under the same fixture permissions, bidirectional ownership
conflicts, SIGKILL blocked restart, verified stopped-owner recovery without amount
edits, native reading of the exact recovered held state, recreated-container hold
persistence, verified reconciliation and duplicate settlement charged once. Only one
fresh temporary numeric DIRECTORY was mounted. UID10001, init, read-only root,
network none and existing memory/capability/process limits; owned containers and
fixtures removed. No project storage/source/credentials were mounted. Initial build
was refreshed after review changed storage; only the final image is acceptance evidence.

## Remaining gates

Windows is explicitly **blocked/unimplemented and unverified** for this service;
macOS/container results prove no Windows lock/filesystem parity. No power-loss or
universal filesystem guarantee is inferred from process-crash/fsync evidence.
Provider/account terms, trustworthy usage reports, lifetime cap, full request/context/
charge bounds and transfer/spending authority remain later Epic 4 obligations.
Collective manual Epic review remains open. Numeric tests establish no learning quality.
