# Story 1.6 — optional Docker delivery verification, 4 December 2026

Status: **implementation and mandatory three-layer review complete; sprint review**. The confirmed defect was the container guard denying asyncio buffered TCP replies. The targeted correction preserves new-outbound/DNS/datagram denial. All final post-review checks below pass on the observed native macOS/local Docker linux/arm64 target. Historical failed attempts remain labelled separately. Human factual/platform/manual-accessibility acceptance is not inferred. No push, provider call or cost occurred.

## Final post-review verification — 4 December 2026

The parent inspected the complete baseline diff and all review patches, audited every task/matrix row, then ran the required checks once on the final combined implementation. All commands exited 0. The artifact retains image/manifest ID `sha256:e9aeedb39002263ecfec49ff5cd07ba277c1a9f58520b971ae21d463aaf808cb`; source assets, application/native/frontend code, dependency locks and base images are unchanged by the wrapper/test review patches.

| Final check | Observed result |
| --- | --- |
| `UV_CACHE_DIR=/private/tmp/ibe160-uv-cache uv run --locked --offline pytest backend/tests -q` | **254 passed in 3.24s**, no skips/errors. Includes real 8MiB buffered reply, activation/removal-mutant, unsafe-builder/client-input and cleanup/hardening regressions. |
| Contract agreement / four-variant verifier / frontend lint and build | All pass; JS remains 262,579 bytes with the previously recorded native/container SHA-256. |
| Native bootstrap and session process smokes | Both pass: absent/dummy key, private routes, dev startup, occupied port, four real variants, capacity/isolation/heartbeat/ending/restart and protected-byte/cost checks. |
| Native development browser suite | **58 passed in 35.5s**, no skips; includes actual Vite proxy/HMR. |
| External built-native browser suite | **57 passed in 33.5s; 1 dev-only HMR skip**. No Vite/API spawned by Playwright. |
| Exact context/preflight + pinned image rebuild | Pass: 42 allowlisted hash-bound inputs, no private context transfer, unchanged final image identity. Controlled client reaches the same local docker driver/engine and Compose v5.5.1 without host auth/proxies or secret environment. |
| Documented Docker up / external built-container browser / down | Up complete-body/hash gate passes; **57 browser cases passed in 35.8s; 1 dev-only HMR skip**; down removes the owned service/network. |
| Complete actual-container smoke | Pass: both key states, all four exact accepted variants/source bundles, launcher-before-import denial in the actual image, owned negatives, all stage/final-layer/runtime/UID/process/mount checks, dropped capabilities/no-new-privileges/PID64/memory256MiB, accepted Summary before recreation, final protected asset/review/cost bytes unchanged. |
| Actual stop / forced kill / restart / recreation | **0.227s / 0.116s**, exits 143/137; actual PID0/closed host port, no app-owned stopped layer/export data, tmpfs erased, old handles rejected, new container identity and parity pass after recreation. |
| Cleanup and repository checks | Owned services/listeners removed; no unrelated container mutation or global prune. Frozen approval and manifest hashes preserved; local doc links and git diff whitespace checks pass. |

The 57-case production suites exclude only the source-mutating Vite/HMR case, which passed in the separate 58-case native development run. Real journeys and labelled route/clock fixtures remain distinct; existing owned-clock lease evidence is not an observed 30-minute production wait. Full human factual review, VoiceOver/NVDA, actual browser zoom/physical-device observations, native Windows and other Docker hosts/CPUs stay unverified. Epic 1 remains in-progress and Epic 2 is not started.


## Artifact and observed target

Baseline before implementation: `0e55e16b1b79afab334866f152f84472623ef34e` plus this story's uncommitted files. Native: macOS 26.6.2 (25G83), Apple arm64, Node 26.8.2, npm 11.19.1, CPython 3.14.7, uv 0.12.15. Chromium 159.0.8154.6, Playwright 1.65.1; reused cache `/private/tmp/ibe160-playwright` for passing browser runs.

Docker Desktop was explicitly approved and started locally. CLI/engine 29.8.0, Compose v5.5.1, Buildx v0.37.0, BuildKit v0.33.0; `desktop-linux` local Unix endpoint, `docker` builder driver, engine Linux aarch64, actual build/run platform `linux/arm64`. Manifest/platform evidence was recorded in `deployment/container-baseline.json` **before** the Dockerfile consumers.

| Official image | Immutable index digest | Selected linux/arm64 manifest |
| --- | --- | --- |
| `node:26.8.2-bookworm-slim` | `sha256:cd9f682fa2885cd1056e830424764158570061c59736a1da836bc3d73df095ae` | `sha256:44a4454ab04721cfcf435fd08c168494ef62a6806686b15bf87d3ab687535934` |
| `python:3.14.7-slim-bookworm` | `sha256:82bc3c539b8813ada9d68c63b40158fa002f7f33de9bf3312a3dfdc0620dff56` | `sha256:af1cafd27effb3b1c7c4ad8b459f118371b5d216d4659a3e68a7b5aae65b517f` |
| `ghcr.io/astral-sh/uv:0.12.15` | `sha256:62f8c047d0a0e9ece6b53fc63df902585a67a47a7f318ddec4a37db586edc8e3` | `sha256:0437fac418c701b4fbbfa3afce633fb439a97631bb74a912325682d2de59f082` |

Actual version probes observed `v26.8.2`, `11.19.1`, `Python 3.14.7`, and `uv 0.12.15 (aarch64-unknown-linux-musl)`. The build checks the exact version component, retaining uv's observed architecture suffix. No pin/lock was changed.

The guard-enabled local image built as `ai-study-buddy-demo:story-1.6`, manifest `sha256:ce70be135266653484a6e1daa9e03892089b2ecde90ecc0e99ed15ce5ac7f316`, config digest `sha256:c4486c722f1cac3e9d082fa7060d2d5eacd4cf17eb1a583f60b648d4665c4d35`. Rebuilding after the final `.dockerignore` descendant correction retained this exact manifest/image identity. Docker Desktop is 4.91.0 (239619), kernel `7.0.12-linuxkit`.

## Initial executed checks — historical

Passing native checks use locked dependencies and the existing source/fixture distinctions:

| Command/check | Observed result |
| --- | --- |
| `uv run --locked pytest backend/tests -q` | **198 passed in 2.52s** after container guard/context/bind additions, before the later wrapper-only startup correction. |
| `uv run --locked pytest backend/tests/test_container_context.py -q` after startup correction | **25 passed in 0.09s**, focused context/guard/startup-honesty cases. No additional app/image change. |
| `uv run --locked python scripts/check_contracts.py` | Backend schema and generated TypeScript agree. |
| `uv run --locked python scripts/verify_demo_data.py` | All four `nb|en` × `brief|detailed` variants valid structurally/by source location. No new factual review claim. |
| `npm --prefix frontend run lint` | PASS. |
| `npm --prefix frontend run build` | PASS; 28 modules; built filenames match the container Node build (`brand-B5kww7S8.svg`, `index-Dl3-y3K1.css`, `index-CkuiVPmz.js`). |
| `UV_CACHE_DIR=/private/tmp/ibe160-uv-cache UV_OFFLINE=1 uv run --locked python scripts/smoke_bootstrap.py` | PASS: no-key/dummy-key serving/private-route/port/shutdown/restart checks, runtime socket denial and unchanged costs. |
| Same prefix + `uv run --locked python scripts/smoke_sessions.py` | PASS: native isolation/capacity/heartbeat/ending/restart and newly shared exact four-variant/source-bundle assertions. |
| `PLAYWRIGHT_BROWSERS_PATH=/private/tmp/ibe160-playwright UV_CACHE_DIR=/private/tmp/ibe160-uv-cache UV_OFFLINE=1 npm --prefix frontend run test:e2e` | **58 passed in 35.1s**, including dev proxy and source-mutating HMR. |
| Same environment with `PLAYWRIGHT_EXTERNAL_SERVER=1`, wrapping the same npm command in `scripts.smoke_bootstrap.running(8000)` | **57 passed in 33.6s; 1 skipped**: only Vite/HMR. Playwright spawned no server in external mode; wrapper owned the native built server. |
| `uv run --locked python scripts/docker_demo.py build` | PASS: exact 42-file staged context, hashes, synthetic private exclusions and rejected allowlisted symlink before local context transfer; pinned multi-stage build completed. |
| `scripts.smoke_containers.inspect_stages_and_layers()` through locked Python | PASS: exported `ui`, `python-deps`, `uv` stage workspace file sets/hashes match expected approved inputs; final-image every layer streamed without extraction, no synthetic private sentinel/dummy credential/working marker bytes. No real private inputs imported. |
| Actual image on `--network none --read-only`, installing `container_entry.install_network_boundary()` before app import, then connect/DNS/sendto probes | PASS: operations denied with generic content-free message. Backend subprocess test also covers connect_ex, additional DNS APIs, sendmsg and permitted local bind/listen/socketpair. |
| Guard-enabled production CMD on unchanged internal-only network; inside-container health request | PASS: `{"status":"ok"}`; CMD is `python -m backend.app.container_entry --container-bind`. |
| `scripts.smoke_containers.negative_assets()` in that actual container | PASS: missing/malformed/bad-source owned copies in `/tmp` rejected; original image assets read-only. Bad-source fixture updates only its copied manifest digest to reach strict source validation. |
| Docker diff after negative copies removed | No app-owned layer changes. Observed engine-only entries: `C /usr`, `C /usr/sbin`, `A /usr/sbin/docker-init`. The smoke checker permits only these measured engine mountpoint entries, rather than falsely claiming a literally empty diff. |

Test screenshots/traces are ignored under `frontend/test-results/`; automated browser cases include real approved four-variant journeys and labelled owned route/clock fixtures. Fixture expiry/restart responses are not actual container shutdown proof.

## Context and runtime design

`deployment/context-files.json` owns exact source/config/lock/asset paths and hashes. The wrapper stages only those bytes, never the workspace root. Its synthetic sentinel fixture covers `.env`, private T1–T3 paths, private extracts, entire `.local` costs/sidecars, `.git`, logs/planning and frontend/backend caches. File/directory symlinks, escapes, missing/changed approved inputs and staged extras are rejected. `.dockerignore` defaults to deny and explicitly re-denies descendants of traversal directories before exact leaf exceptions; Dockerfile copies are narrow. Final completeness/hash tests fail when approved application files change without manifest review.

The final runtime uses one Python service, fixed non-root UID/GID, exec-form launcher/init, read-only root, bounded noexec/nosuid/nodev tmpfs, host-loopback publication and no study/cost mounts or persistent volumes. Actual inspection in the published production container passed: UID 10001; no runtime Node/uv/pytest/HTTPX2/parser/provider SDK; exact application/approved-asset/native-built-file hashes; one Python service under Docker init; no extra API/reload worker; actual read-only-root write rejection; no host binds/persistent mounts; `/proc/mounts` confirms noexec/nosuid/nodev tmpfs at 16 MiB; inspect confirms only 127.0.0.1:8000 publication. At that initial checkpoint the large-response failure still prevented acceptance; the corrected-artifact table below supersedes that limitation.

The small container-only launcher installs ordinary Python socket/DNS outbound denial before importing the same application. Native startup remains loopback-only and unchanged; the container option changes internal bind only and preserves exact browser origins. The process guard is not a namespace firewall or arbitrary-code/native-extension sandbox. No parser, model SDK, extra API worker or new UX was added.

## Blocker and non-passing attempts

An initial browser invocation used the default macOS cache without installed Chromium and failed before launching any case; it is not evidence of app behavior. Public Chromium download completed, then passing runs explicitly reused the prior `/private/tmp` pinned cache.

The first build stopped on an overstrict uv version-string equality because the actual official binary adds its architecture suffix. The exact version-component check was corrected; subsequent build passed without changing versions.

With Compose `internal: true`, the production process was running and inside-container health succeeded, but `docker port` printed nothing and inspect reported `NetworkSettings.Ports={"8000/tcp":[]}`. Host health was connection-refused. Recreating once while the separate native test server occupied 8000 also correctly failed the port bind; after native shutdown, internal-network host publication still failed. Internal-network operation therefore does **not** establish examiner browser delivery.

Automatic approval review rejected changing to ordinary bridge publication as weakening outbound isolation. The parent prepared a narrower bridge configuration after the permanent process guard and actual-image denial probes passed; the edit passed one automatic review, but the subsequent runtime test request was rejected again with: “Although the lifecycle tests are authorized, this action includes changing the Compose network to a normal bridge, a persistent weakening of outbound isolation that the user did not explicitly approve; prior automatic-review acceptance is not trusted user authorization.” The parent then requested precise explicit user permission for ordinary local bridge, host 127.0.0.1:8000 only and the tested permanent Python guard; Camilla answered “Ja godkjenn”. Authorized runtime checks proceeded. These historical automatic-review rejections are resolved by that explicit approval; they do not remain the current blocker.

## Actual published runtime checks after explicit approval

`uv run --locked python scripts/docker_demo.py down`, `build`, and
`uv run --locked python scripts/smoke_containers.py` used the approved bridge plus
permanent production guard. The final corrected context built successfully with
the same image identity. Actual shared four-variant/source-bundle, safe-serving,
no-key/dummy-key and owned negative-copy assertions passed before lifecycle work;
the guard-enabled default image command was used, with no alternate test service.

Actual runtime/configuration/process/filesystem inspections above passed. Measured
stop/kill observations from the subsequent run:

| Operation with active accepted Summary | Measured termination | Observed result |
| --- | --- | --- |
| `docker stop --timeout 10` | **0.340s**, exit 143 | Not running, PID 0, host port closed; no app-owned layer/export material; tmpfs marker absent after restart; old handle rejected. |
| `docker kill --signal KILL` | **0.132s**, exit 137 | Same PID/port/layer/export/tmpfs/old-handle assertions pass after restart. |

Uvicorn preserves the graceful SIGTERM status through init (143) after lifespan
shutdown. An earlier harness assertion assumed exit0 and stopped the run; it was
corrected to accept conventional 0/143 while retaining measured termination,
actual dead PID/port, safe logs and resource assertions. KILL must be 137. Init
alone is not used as cleanup evidence.

Force recreation created a different container ID, removed its tmpfs marker and
rejected the old handle. A following real nb/brief accepted-session response was
truncated at 46336 bytes, with 16829 more bytes declared. The complete smoke suite
therefore failed and is **not passed**; cleanup removed the owned container/network.
No retries or weakened material assertions were added.

A fresh `docker_demo.py up` followed by the external-built Chromium suite failed
because JavaScript could not load fully: **6 failed, 1 interrupted, 1 HMR skip, 50 not
run**, then this task's runner was intentionally stopped (exit 130) for diagnostics.
It is not a browser-parity pass. Trace/error evidence is under ignored
`frontend/test-results/`, including
`bootstrap-Home-is-honest-a-e2dea-nd-uses-local-requests-only-chromium/trace.zip`.

Focused reproduction distinguished server bytes from host forwarding:

- Container remains running, OOMKilled false, RestartCount 0, memory limit 268435456;
  logs contain only the startup line. TCP counters show RetransSegs 0, InErrs 0 and
  OutRsts 0 at observation. No app exception or app process restart was observed.
- Host Home returns 472 bytes; CSS returns 12,829 bytes/hash-equal. The 262,579-byte
  JavaScript response returns only 46,336 bytes, then EOF, consistently with urllib,
  http.client keep-alive, http.client Connection:close and curl. The latter exits 18
  reporting 216,243 bytes remaining. MIME is correct `text/javascript; charset=utf-8`.
- The same full JS HTTP request **inside the container** reads 262,579 bytes and
  matches the runtime file SHA-256. Runtime/native built file hashes also match.
  This excluded an app-byte/build mismatch, but did not establish a Desktop defect.
  The resumed investigation below identifies application guard behavior that depends
  on TCP backpressure; the initial Desktop attribution was premature.
- Parent completed one supported `docker desktop restart` after stopping only
  this owned service (both exit 0), with no settings edits, prune, or unrelated-container
  mutation. One unrelated two-month-old exited container remains untouched.
  After restart, a health-readiness gate succeeded, but the one-shot JS read again
  failed at 46,336/262,579 bytes. Restart therefore did **not** recover host transport.
  A preceding immediate post-up probe ran before readiness and received
  RemoteDisconnected; it was distinguished from the post-readiness truncation.

No application/middleware/library/pin change was made to hide the failure. At that stage the
root cause remained unresolved; the Desktop attribution was not proven. No full rerun was attempted after
the focused post-restart check failed; acceptance remained open at that checkpoint.
A narrow wrapper-only honesty correction followed the diagnosis: `up` now waits
for bounded health readiness, obtains size/hash metadata for the runtime image's
own built files (no native `frontend/dist` dependency), and performs **one** bounded
complete read of index and every named JS/CSS/SVG asset. It rejects non-200,
redirects, missing/oversized/wrong-type/truncated bodies, mismatched runtime bytes
and external index references; only complete local delivery prints the URL.
`http.client.IncompleteRead` is explicitly handled through the content-free
nonzero CLI boundary, with a stop instruction. Asset bodies are not retried.
Focused mocked context/startup tests now pass **25 in 0.09s**, covering successful
readiness, complete runtime bodies, truncated/missing/error/bounded cases, a health
deadline and safe failure without URL/private-data output. No extra Docker/image/
transport/browser run followed this wrapper/tests/docs-only correction. The image
itself is unchanged, and the failed observed target remains failed. Use native
delivery until actual corrected-container verification passes.

## Initial acceptance/matrix audit — superseded by corrected-artifact results

| Scope | Evidence/remaining work |
| --- | --- |
| Safe exact inputs | Unit/synthetic preflight, final corrected-context build, actual stage/layer inspection and retained artifact identity pass. |
| Build/start/native independence | Image build, guard, native independence, loopback published start/runtime inspection pass. Large host response transport fails; delivery acceptance remains open. |
| Four variants/source/UX/key parity | Native 58 dev/57 built cases pass; actual-container shared four-variant/no-key/dummy-key/source assertions passed initially. Container full smoke failed later and browser loading fails due truncation; no complete parity claim. |
| End/expiry/stop/kill/restart/recreate | Existing service-owned clocks/native lifecycle pass. Actual 0.340s stop/0.132s kill, PID/port death, no app layer/export material, tmpfs erasure, restart/recreate old-handle rejection pass. Full suite failed after recreate; no 30-minute production-container wait executed. |
| Inspection/logs/protected bytes | Stages/layers/negative copies and published production configuration/process/mounts/safe logs pass; full-suite final protected-byte comparison pending because run failed. |
| Evidence/manual/platform | Exact observed target recorded; Windows native/Docker/other CPUs, manual zoom/screen-reader/observed-use and full human factual/source-support review remain unverified. |

Full saved Quiz/Flashcards acceptance remains Epic 3. Actual PDF parser/child IPC/soft-RSS/parent-loss/live provider/cost proofs remain Epic 4. Container/VM memory limits and native mocks do not establish those results. The combined Epic 1 evidence review was completed after corrected-artifact verification; no Epic 2 work started.


## Resumed root-cause investigation — 4 December 2026

Camilla requested precise HTTP/native/container comparison before larger changes.
The parent reproduced the failure with the same production image and Compose
bridge, preserving the default guard, loopback publication, read-only/non-root
configuration and all source/asset bytes. No compression, middleware, static-file
chunk size, library, pin, Docker setting or network topology was changed.

| Property | Native built server | Original guarded Docker server |
| --- | --- | --- |
| Protocol/status | HTTP/1.1, 200 | HTTP/1.1, 200 |
| JS Content-Type | `text/javascript; charset=utf-8` | Identical |
| JS Content-Length | 262,579 | 262,579 |
| Content-Encoding / Transfer-Encoding | Both absent | Both absent |
| Cache/security headers | no-store, CSP, nosniff, no-referrer | Identical |
| Complete JS body | 262,579 bytes, SHA-256 `d7c97cd47aec002c5c334a03a5e3ae320232266d00b44b6d584afb8bcb3d97bd` | 46,336 bytes, IncompleteRead; equals the correct first 46,336 native bytes |
| Explicit Connection: close | Complete | Same truncation |
| Range 0–65,535 | 65,536 bytes, 206 | 46,336 bytes, incomplete 206 |
| Range 0–46,335 / 46,336–92,671 | Both complete, 46,336 bytes | Both complete, exact native range hashes |

Only expected file-metadata headers (Last-Modified/ETag, derived from packaging
mtime) differed. FileResponse stat size/Content-Length is correct and reads 64 KiB
chunks; Uvicorn h11 has no pathsend extension in this configuration. No compression
or chunked wire encoding causes the missing bytes. The previous JSON-response
failure also excludes a FileResponse-only problem.

**Causal probe:** an audit observer installed before the unchanged production guard
logged only event/socket metadata (no payload or addresses). On the actual Compose
bridge, both the real JS and a diagnostic-only 8,388,608-byte owned Response stopped
at 46,336 bytes. Each emitted `socket.sendmsg`, destination None, AF_INET,
SOCK_STREAM, connected true. A small-receive-buffer JS request failed identically.
No diagnostic endpoint was added to production code; the disposable diagnostic
container and own Compose network were removed afterward. An earlier diagnostic on
the default bridge completed without invoking sendmsg, showing why success on a
fast local path was not reliable proof against the buffering defect.

CPython 3.14.7's installed `asyncio/selector_events.py` explains the mechanism:
`_SelectorSocketTransport.write` (line 1053) first calls socket.send and buffers the
unsent remainder; `_write_sendmsg` (1095) then drains it with socket.sendmsg. The
blanket guard raises OSError there, so asyncio clears the buffer and force-closes
the connection. `_SelectorTransport._fatal_error` (880) logs that OSError only in
debug mode, explaining healthy processes/startup-only ordinary logs. Internal fast
loopback can finish the initial send without exercising the denied buffered path.

The targeted correction permits only destination-free sendmsg on already connected
INET/INET6 stream sockets. Connect/DNS/sendto and addressed/datagram/unconnected
sendmsg remain denied before app import. The saved process has no pre-import
provider connection; ordinary new outbound connections remain prohibited. This
restores response transmission rather than granting a new outgoing destination.
Real backpressure and negative-policy regressions plus rebuilt-image/native/container
verification must pass before the story advances to formal review.

## Pre-review corrected-artifact results — historical

The corrected local image has manifest/inspected image ID
`sha256:e9aeedb39002263ecfec49ff5cd07ba277c1a9f58520b971ae21d463aaf808cb`,
config digest `sha256:2d8f0f7fddbb826922f322807198d943cea1286910bf5556b883f353ace3ee2f`.
Base images/platform, application locks, native server, frontend build and seven
approved assets are unchanged. Only the container guard's application input hash
changed; no private context, extra service or production diagnostic route was added.

The affected 65-case run passed in 0.82s, with no skips. Running the new tests against
the old guard first failed both reply-policy cases and the forced-buffer regression
(IncompleteReadError after 4,012 bytes); the corrected guard passes the full real
8,388,608-byte response with a deliberately small send buffer, more than 65,536
queued bytes, observed asyncio sendmsg calls and exact final hash/EOF. Positive IPv4
and IPv6 replies pass. Explicitly addressed, datagram (including preconnected UDP),
unconnected and AF_UNIX sendmsg, DNS, connect and sendto are still rejected.

| Corrected-artifact check | Observed result |
| --- | --- |
| Full `uv run --locked --offline pytest backend/tests -q` | **211 passed in 2.96s**, no skipped/error cases. |
| Canonical contracts, four asset verifier statuses, lint and build | PASS; built JS unchanged at 262,579 bytes. |
| Safe-context image build | PASS, 42 exact hash-bound inputs before transfer; pinned stages/production defaults retained. |
| Documented `docker_demo.py up` | PASS: bounded health and one-shot full runtime asset length/type/hash gate completed before URL output. |
| Native versus actual Docker HTTP comparison after fix | Both return all 262,579 JS bytes with SHA-256 `d7c97cd47aec002c5c334a03a5e3ae320232266d00b44b6d584afb8bcb3d97bd`; normal/Connection: close and all three range responses complete/hash-equal. Headers/encoding unchanged except expected mtime-derived metadata. |
| Actual corrected-image negative network probes before app import | PASS: new connect, DNS, sendto, datagram and unconnected sendmsg remain denied with generic errors. No provider destination contacted. |
| External built-server browser suite against corrected Docker | **57 passed in 35.7s; 1 skipped** solely Vite/HMR. All applicable real/synthetic Summary/source/session/accessibility cases ran; Playwright spawned no app server. |
| Complete `uv run --locked --offline python scripts/smoke_containers.py` | **PASS**, exit 0. Exact native/container four-variant/source parity, absent/dummy key, owned missing/malformed/bad-source copies, stages/all layers, actual UID/process/mount/read-only/loopback, graceful/forced restart/recreation and final protected-asset/evidence/cost snapshots all pass. |
| Corrected-image actual stop / kill | **0.359s / 0.111s**, exits 143/137; actual PID 0 and port gone, stopped export/layer without app working material, tmpfs marker erased and old handles rejected. Recreation uses a new container ID and passes the complete parity checks afterward. |
| Final own-resource cleanup | Compose service/network removed; unrelated stopped container untouched. Approved local images/cache remain local; no prune/publication. |

The native development 58-case and native built 57-case results above remain valid:
no native/frontend source changed in this correction. Full actual-container
lifecycle/stage/layer/protected-byte smoke passed. Formal Build review subsequently completed with the final results at the top of this report.
Historical interrupted browser/native clock observations are not relabelled as
these new passing actual-container results. Human factual review, manual zoom and
assistive technology, native Windows/other Docker targets remain unverified.

## Final implementation handoff

Implemented files: `.dockerignore`, `Dockerfile`, `compose.yaml`,
`deployment/container-baseline.json`, `deployment/context-files.json`,
`backend/app/container_entry.py`, `backend/app/main.py`,
`backend/tests/test_container_context.py`, `backend/tests/test_container_network.py`,
`backend/tests/test_bootstrap.py`,
`scripts/docker_demo.py`, `scripts/smoke_containers.py`,
`scripts/smoke_bootstrap.py`, `scripts/smoke_sessions.py`,
`frontend/playwright.config.ts`, `frontend/tests/bootstrap.spec.ts`, `README.md`,
and this report. Child made no spec/frozen/sprint/session-log/commit/push changes;
parent owns those and the combined Epic 1 evidence review.

Own compose container/network were removed after preserving post-restart healthy
state/startup-only logs. The unrelated stopped container remains untouched; local
approved images/cache remain local. No provider/model/token/billing calls, public
image publication, remote build or study/cost mount was used. Final `git diff
--check` passed. The initial blocked handoff above is historical. Corrected-artifact implementation checks now pass; parent-owned mandatory code review is complete and sprint status is review; the single local Story commit records the controlled result. Epic 1 remains in progress for its disclosed human/platform acceptance gaps. No implementation-child commit or Epic 2 work occurred.

## Mandatory review — completed

All three context-free same-capability layers returned before triage. The spec
records every finding individually: ten blind findings, two edge cases and two
verification gaps. Thirteen medium rows route to ten narrow correction groups
(three duplicated root causes). One low/rare total-HTTP-deadline proposal is
rejected under the workflow complexity rule; the approved criteria specify no
absolute whole-startup HTTP deadline. No requirement is changed and no finding
is deferred.

Corrections cover controlled Docker client inputs (automatic proxy configuration
is described in [Docker's primary documentation](https://docs.docker.com/engine/cli/proxy/)),
explicit owned Compose project identity, cleanup independent of builder readiness,
native-build prerequisites for the comparison smoke, exception/partial-start
cleanup, explicit runtime-protection assertions, default-launcher before-import
network-denial verification, accepted Summary before recreation, and unsafe
engine/builder rejection tests. These are packaging/verification corrections;
the confirmed TCP reply fix and application/native/frontend architecture remain
unchanged. The focused patch run passed 71 cases in 0.39s; the parent inspected each patch and completed the full final verification above. All retained groups are resolved, no finding is deferred, and no frozen intent/architecture or acceptance criterion changed.
