# Story 4.3 — source policy verification, 2026-12-09

Implementation evidence, with collective owner acceptance still open. No provider,
model, billing or external document transfer was performed. No new demo was selected.

## Observed rules and limits

IPC v2 retains every original physical page and bounded same-pass diagnostics.
Policy v1 takes the exact complement of unsafe original spans, merges overlapping
exclusions, accepts useful short text without a minimum, and stops above 100,000
retained Unicode code points including whitespace. No truncation or source repair.
Image evidence is limited to observed direct page image operators (including inline images); nested Form resources are deliberately not inferred; C0 corruption
excludes its original line (diagnostic overflow excludes that exact whole page).
Unlocated unreliable evidence stops; generic parser warnings do not prove loss.
There is no universal table, association, reading-order or semantic detector.

Shared citation tests cover excluded/partial/across-gap/wrong-page references,
exact-before-NFC/whitespace matching and original highlights. Summary rejects the
whole result; Quiz/cards filter whole items. Context remains inside eligible spans.
Assessment uses the remaining preparation deadline and holds admission until raw
cleanup and owner-task release. Atomic publication rechecks identity, lease,
settings and transport release. Status contains safe metadata/notices, never text.

## Checks

- Implementation agent: 207 targeted policy/scope/readiness and saved Summary/Quiz/
  card validation regressions passed; 102 worker/preparation contract/session and
  in-process transport tests passed (eight native HTTP cases deferred to root).
- Generated JSON schema/TypeScript contracts and frontend production build passed.
- Native macOS/asyncio real chunked HTTP synthetic probe passed: three original
  physical slots, 26 retained code points, observed graphics notices on pages 1
  and 3, no empty-page scan/blank assertion. Cancel/end cleared scope; child/raw
  scratch and heavy admission were released; original synthetic bytes unchanged.
- Exact approved demo derivative local HTTP policy check passed: SHA-256
  `5022ba76174adabef1b7dfceaa796f27ff78179231db12ec0e2e29faa0171084`,
  26 physical pages, 55,340 retained code points, no emitted diagnostic notices.
  Permission: existing `demo/review/permissions.md` and dated demo approval permit
  local checking of this exact derivative. Raw text was neither printed nor saved
  in this evidence. This does not extend the saved demo's editorial eligibility.

- Root: all eight native HTTP/shutdown/parent-loss/restart cases passed (six
  native-named cases plus two uploaded-parent-loss cases). A separate affected
  IPC/supervisor run passed 25 tests. No actual 30-second watchdog rerun was needed.
- Exact container context/exclusion checks passed 50 tests; the one listening
  guard case initially hit sandbox socket denial, then passed with local socket
  permission. This was an environment restriction, not an application failure.

## Mandatory review and final checks

All three BMAD layers completed. Each of 14 findings has its own evidence/verdict
in the spec. Verified defects were patched: adversarial label regex backtracking,
cooperative scanning, label-only classification, nested Form resource-name
misattribution, whitespace handling, safe stop reasons/deadline codes, distinct
hashed source identity and truthful notices. Missing valid own-Summary and unknown
language UI assertions were added. No new finding was deferred.

Final edited-file backend run: **240 passed in 31.74s**:

```sh
uv run --locked pytest -q backend/tests/test_source_policy.py backend/tests/test_source_scope.py backend/tests/test_source_preparation.py backend/tests/test_pdf_worker.py backend/tests/test_summary_validation.py backend/tests/test_quiz_validation.py backend/tests/test_flashcard_validation.py
```

This includes every frozen matrix row, exact 100,000/100,001 boundaries, immutable
original exclusions, wrong/partial/across-gap quotes, Unicode original highlights,
whole-result/item rejection, cancellation/lease/settings/cleanup/deadline races,
and real synthetic nested-Form collision. The adversarial scan is now linear and
yields after each 4096 processed code points; the cancellation regression passed.
The unlocated-corruption route is injected policy evidence, not a claim that the
current worker detects arbitrary semantic corruption.

The single new Chromium source-panel regression passed: undetermined language
label, original `lang` attributes and exact original highlights/context. Contract
drift check passed. Final native synthetic and exact approved-demo HTTP probes
were rerun after the policy fixes and retained the metadata outcomes above.

## Local container

One final controlled build passed with an exact **60-file** hash-allowlisted staged
context and synthetic private-file exclusions. No workspace context or bind mount.

```sh
uv run --locked python -c 'from scripts.docker_demo import build; build(tag="ai-study-buddy-demo:story-4.3")'
uv run --locked python scripts/verify_pdf_upload_container.py
```

Image manifest: `sha256:e8f186edbf3b3dfd32f82a8f8ad893e25d790860e1c99cb5b92f4793c1c80e16`.
Production TypeScript/Vite build passed inside that final image. All three focused
linux/arm64 modes passed: real chunked HTTP to SourceReady then cancellation/end
and pending-body stop; detached worker shutdown/reaping; killed parent and actual
restart with stale-handle rejection, scratch release and fresh admission. UID
10001, init, network none, read-only root, capability drop, 16 MiB tmpfs and existing
memory/process limits were used; owned test containers were removed. These are
neither Windows parity nor hard native RSS guarantees. Original synthetic bytes
were unchanged. Unaffected saved-playback and 30-second watchdog evidence is reused.

## Remaining evidence

Native Windows Proactor is unavailable and remains unverified. The single approved
derivative is not representative-corpus or visual/semantic acceptance. Absence of a notice
proves neither absence of graphics nor correct reading order. T2 page 12/T3 page
30 comparisons remain unverified: their originals lack separate recorded local-use
permission in this run. Owner review of Epic 4 remains grouped after implementation.
The internal protocol adds no browser uploader, automatic AI continuation or cost
permission; those are separate stories. Location validity proves no factual or
learning quality.
