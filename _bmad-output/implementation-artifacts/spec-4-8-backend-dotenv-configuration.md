---
title: '4.8 Backend-only dotenv configuration'
type: 'feature'
created: '2026-12-11'
status: 'done'
route: 'oneshot'
story_key: '4-8-pilot-live-study-evaluation-and-freeze-the-original-source-r'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

The owner explicitly narrows the pending pilot draft to backend configuration only. Load OPENROUTER_API_KEY from a local private .env through an explicit backend-only factory into the existing adapter/disabled Service. Add an offline CLI configuration check, with optional explicit fixture path for synthetic tests. No automatic reading during saved startup, live authority, real API/account calls, pilot, real budget, source inspection or output of secrets. Keep all generation gates unchanged. Never open the real .env during agent tests; only synthetic keys/files. Fixed safe errors, no secret repr/log/frontend/build inclusion, private regular-file checks and bounded simple dotenv parsing without evaluation/interpolation. Support plain or quoted single-line values, ignore unrelated assignments, fail closed on missing/empty/duplicate/invalid key. No new dependency or general dotenv framework.

Verify actual factory wiring and CLI success/failure using synthetic files with outbound denied, plus affected saved startup and delivery exclusion checks. Update only backend configuration/CLI, focused tests, README, exact Docker metadata and session log; no push. T1 material/cost permissions remain pending. Small reversible change, no unresolved choices or external effects; BMAD oneshot route.

</frozen-after-approval>

## Implementation Notes

Implemented `backend.app.provider_config.service_from_env_file()` and explicit
`backend.app.main --check-provider-config [ENV_FILE]`. The factory injects the
credential into an adapter with live_authorized=False and a disabled Service;
no transport call, budget or frontend state is created. Default saved CLI does
not load credentials. Private regular files, POSIX ownership/permissions, bounded
UTF-8 reads and visible ASCII single-line values are enforced; no interpolation
or environment fallback. Fixed safe errors suppress source exception rendering.
Real .env was never opened: only metadata and Git exclusion were checked.

Verification: initial focused config/bootstrap/context run116 passed; one local
socket test failed solely because sandbox bind was denied. Only that case was
rerun with local-socket permission:1 passed. After review corrections, only changed
config tests and exact context completeness ran:32 passed. Delivery audit:64 exact
hashes correct, .env excluded and0600, Git ignored/untracked. No provider/account/
T1/budget access or API calls; no broad test repetition or container rebuild.

## Review Triage Log

BMAD oneshot uses its single prescribed blind review layer; no additional layers
or implementation agents. Floor:10.546kB → N4. Every finding verified separately.

| Finding | Verdict and disposition |
|---|---|
| Non-ASCII/C1 accepted | medium, patched. HTTP headers require ASCII; old splitlines also truncated C1 separators. Explicit LF splitting/ASCII validation and four synthetic regressions pass. |
| Ownership guard untested | medium verification gap, patched. Synthetic fstat owner mismatch now exercises fixed-error rejection; no real file ownership altered. |
| Module CLI not tested as process | low, patched. Two subprocess cases run documented module command with synthetic paths, minimal environment and sitecustomize socket/DNS denial; return codes/fixed stdout/empty stderr verified. |
| Notes/session log unfinished | low, completed in finalization. Implementation notes and same-feature session log now record scope, executed checks and deferred pilot authority. No runtime defect or new deferred issue. |

No findings remain deferred. T1 permissions/cost approval/authentication remain
unverified and unexecuted, independently of completed backend configuration.
