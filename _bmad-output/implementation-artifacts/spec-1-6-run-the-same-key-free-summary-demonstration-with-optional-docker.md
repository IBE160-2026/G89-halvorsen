---
title: '1.6 — Run the same key-free Summary demonstration with optional Docker'
type: 'feature'
created: '2026-12-04'
status: 'done'
route: 'dispatch'
story_key: '1-6-run-the-same-key-free-summary-demonstration-with-optional-do'
review_loop_iteration: 0
baseline_commit: '0e55e16b1b79afab334866f152f84472623ef34e'
context:
  - '{project-root}/_bmad-output/implementation-artifacts/epic-1-context.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The working native Summary/source/session demo lacks its approved optional container delivery.

**Approach:** Package the same locked code/assets into one local non-root service, with verified safe inputs, parity and lifecycle evidence.

## Boundaries & Constraints

**Always:** Preserve all six canonical Story 1.6 blocks in `../planning-artifacts/epics.md`, approved PRD/UX/architecture. Verify exact compatible image digests/platforms before packaging consumers; retain Node 26.8.2/npm 11.19.1/Python 3.14.7/uv 0.12.15 and locks. One local story commit; no push. Parent performs the requested combined Epic 1 review afterward; unverified criteria stay open before Epic closure.

**Never:** Private data/context/credentials to builders or registries, remote builders/publication, broad root COPY, provider/model/token/billing calls/costs, cost mounts/reset, study volumes/history, runtime Node/parser/extra API workers, new UX/modes, Quiz/cards/live features or unsupported platform/factual PASS. Public first-setup downloads are allowed; no offline-first-install claim.

## I/O & Edge-Case Matrix

| Scenario | Input/state | Expected behavior |
| --- | --- | --- |
| Context | Owned manifest and private sentinels/symlinks | Stage only exact approved inputs, default-deny dockerignore and narrow COPY. Verify hashes/exclusions before any build/context transfer; reject unsafe/missing inputs. |
| Build/start | Verified pins, local engine, approved assets | Node build stage; Python-only non-root runtime; one same-origin process. Native binds loopback; container internally 0.0.0.0 with host 127.0.0.1:8000 only. Init/exec, read-only root and bounded writable tmpfs; no host study/cost mounts. |
| Parity | No key/dummy key; four variants and failures | Same Home/Summary/original sources/focus/choices/validation and honest errors; no external runtime traffic, live fallback or cost initialization. Native requires no Docker. |
| Lifecycle | Active sessions, end/expiry, stop/kill/restart/recreate | Immediate invalidation and existing lease limits; measured bounded termination. No retained working copies/layer study data; tmpfs marker disappears. Old handles/material never return; shared assets/device originals/costs unchanged. |
| Inspection | Context/stages/final image/process/mounts/logs | Approved resources only; private sentinels absent, non-root/loopback verified, safe logs/errors and actual scratch/process behavior. Do not equate init, native tests or mocks with container proof. |
| Evidence | Clean-checkout commands, host/CPU/image and review | Exact observed configuration/results, native/container distinctions and reusable valid evidence. Windows/manual accessibility/human support remain unverified until executed; full saved practice/live/parser proofs remain later epics. |

</frozen-after-approval>

## Code Map

- `backend/app/main.py:main/create_app`: preserve native loopback, exact origins, safe_file/static precedence and lifespan; add container bind selection.
- `backend/app/{sessions,demo_assets,summary_validation}.py`: reuse RAM authority/cleanup and seven approved asset files; currently no scratch.
- `scripts/smoke_{bootstrap,sessions}.py`: reuse safe process/control/assertion helpers and protected-byte checks through launch adapters.
- `frontend/playwright.config.ts`, `tests/*.spec.ts`: reuse 58 cases/four real variants against external built servers; isolate Vite/HMR source mutation as dev-only.

## Tasks & Acceptance

- [x] `deployment/container-baseline.json` — after approval start installed Docker Desktop, verify local-only engine/builder and local linux/arm64 support; resolve official Node/Python/uv manifests for exact existing pins, record immutable digests/platform/tool evidence before Dockerfile consumers. Stop on unavailable/mismatched prerequisites; no guessed pins.
- [x] `deployment/context-files.json`, `scripts/docker_demo.py`, `.dockerignore`, `backend/tests/test_container_context.py` — exact-path staging/build/start/stop wrapper; reject symlinks/escapes/missing inputs. Use disposable owned context, never workspace root. Prove complete manifest and exclusion of .env, T1–T3/private PDFs/extracts, entire .local costs/sidecars, .git/logs/planning/caches with synthetic sentinels before first build.
- [x] `Dockerfile`, `compose.yaml` — digest-pinned locked multi-stage build, production Python environment/built UI/seven approved assets only; fixed non-root user, exec launch/init, read-only root/bounded tmpfs, explicit loopback publication and no persistent mounts. Inspect stages/final filesystem and configuration; never import real private inputs.
- [x] `backend/app/main.py`, `backend/tests/test_bootstrap.py` — explicit container-only internal bind option; retain native loopback and current safe serving/origin contract. Test both paths without broadening browser origins.
- [x] `scripts/smoke_containers.py` and existing smoke helpers — shared service checks through native/container adapters, real no-key/dummy-key parity, safe negative asset copies, image/runtime/context inspection, active-session graceful/forced stop/restart/recreate and scratch/layer/process evidence with measured deadlines. Preserve existing authority; no speculative service redesign.
- [x] `frontend/playwright.config.ts`, `frontend/tests/bootstrap.spec.ts` — external-built-server mode with no spawned Vite/API; isolate dev-only HMR. Run the same applicable reader/source/session/accessibility suite against native build and container; retain native dev coverage.
- [x] `README.md`, `_bmad-output/implementation-artifacts/story-1-6-verification-2026-12-04.md`, sprint/log — exact native/optional Docker commands, tested host/CPU/digests, rationale/troubleshooting, initial-download scope and explicit evidence limits. Then conduct combined Epic 1 review; do not close unverified criteria or start Epic 2.

**Acceptance Criteria:**
- Given verified safe inputs and the existing native demo, when documented container/native journeys and lifecycle/negative checks run, then all six canonical blocks and matrix rows have recorded passing evidence on observed targets; unavailable required evidence is explicitly blocked/unverified, never inferred.

## Implementation Notes

- Camilla approved this exact specification and starting installed Docker Desktop
  as needed on 4 December 2026. No push/provider calls/costs; combined Epic 1 review
  follows implementation, before any Epic 2 work.
- Workflow parent owns final task/matrix audit, review, sprint/log updates and the
  single local story commit. Implementation child implements/verifies/reports,
  without committing, pushing, changing frozen intent or running another workflow.
- Planning preflight found Docker CLI 29.8.0, Compose v5.5.1, Docker.app installed,
  selected desktop-linux local Unix endpoint and no Docker/builder overrides.
  Engine was stopped; no builds/pulls/containers were started during planning.

- The initial internal-network experiment suppressed host port publication on the observed Docker engine. After two automatic-review rejections, Camilla explicitly approved ordinary local Docker bridge with host publication only on `127.0.0.1:8000` and the tested pre-import Python outbound-network denial permanently active (4 December 2026, reply “Ja godkjenn”). This is a process-level boundary for the trusted saved app, not namespace egress isolation. No provider traffic, public binding or publication is authorized.

- Resumed at existing Build Step 3 on Camilla's 4 December direction to diagnose actual HTTP truncation, preserve architecture/native/security and finish the approved story. No workflow resolver rerun or new intent approval is needed. Native/container headers and ranges agree (correct Content-Length, no compression or chunked encoding); diagnostic audit hooks confirmed the production guard denies destination-free `socket.sendmsg` on connected TCP responses exactly when host bytes truncate. CPython 3.14 asyncio uses this operation to drain buffered writes; its OSError path silently clears the buffer/closes the connection. Correct the overbroad guard only: permit destination-free sendmsg on connected AF_INET/AF_INET6 SOCK_STREAM sockets; keep connect/DNS/sendto and addressed/datagram/unconnected sendmsg denied before app import. Add real backpressure/complete-body regression plus focused denial tests, update the exact context hash, rebuild and prove actual parity/lifecycle/browser results before formal review. No chunk-size/compression/middleware/library/topology/security-requirement change is authorized by this diagnosis.

## Spec Change Log

## Review Triage Log

All three mandatory layers returned before classification. Each finding is recorded individually before shared-root-cause grouping; the blind layer's arithmetic line is not a defect finding.

| ID / layer | Verdict | Verified evidence / decision | Route / group |
| --- | --- | --- | --- |
| B1 blind — inherited client credentials/proxies | medium | docker() inherits the host client config/environment. [Docker's primary proxy documentation](https://docs.docker.com/engine/cli/proxy/) confirms client proxies are automatically supplied as build args/container environment, including possible credentials; exact file staging cannot prevent this. Use a controlled credential/proxy-free client config and environment while preserving the verified local context/engine. | patch P1 |
| B2 blind — inherited Compose project name | medium | compose(), runtime_assets() and compose_id() omit -p/--project-name. COMPOSE_PROJECT_NAME has precedence over Compose name and can change the resources controlled by up/down/ps. Explicitly pin the owned project consistently. | patch P2 |
| B3 blind — cleanup depends on Buildx | medium | compose down calls local_engine(), which unconditionally executes Buildx inspect. Removing/breaking that build-only plugin prevents cleanup of an existing running service even when Compose/engine still work. Endpoint safety must remain; builder requirements belong to builds. | patch P3 |
| B4 blind — undocumented host build for smoke | medium | frontend/dist is ignored and Docker builds UI inside a stage. smoke main launches native running() before checking that the host build exists, so documented Docker-only clean checkout cannot run the advertised comparison suite. Document the native install/build prerequisite and fail early/actionably before Docker actions. | patch P4 |
| B5 blind — cleanup skipped on stop/log error | medium | guarded_container finally runs stop, then check_logs, then rm sequentially. Either earlier exception bypasses removal; fixed owned name then blocks rerun. Removal belongs in independent finally after successful owned creation. | patch P5 |
| B6 blind — Compose startup outside cleanup scope | medium | initial compose up precedes try/finally. A real partial start/port error can leave owned resources without any down attempt. Enter cleanup scope before up. | patch P6 |
| B7 blind — runtime protections not asserted | medium | check_configuration inspects user/root/init/mount/ports but omits CapDrop, SecurityOpt, PidsLimit and Memory. Current Compose sets them, but deleting them is invisible to the promised runtime-invariant checker. Assert their actual configured values. | patch P7 |
| B8 blind — actual launcher denial untested | medium | Journeys never intentionally invoke a denied operation; default CMD inspection and direct install helper probes cannot detect removal of install_network_boundary from main. Verify launcher activation in a safe owned application-import probe, including the actual image. | patch P8 |
| B9 blind — recreation lacks accepted material | medium | recreate setup creates a session and tmpfs marker without starting/accepting Summary; stop/kill do have accepted material. Accept/verify Summary before forced recreation to cover the requested working-state boundary. | patch P9 |
| B10 blind — total HTTP startup deadline | low | local_response uses socket inactivity timeouts; an artificially trickling local transport can exceed a nominal probe duration. No absolute whole-startup HTTP deadline is specified in approved acceptance; ordinary fixed local assets do not produce such a stream. A robust total-deadline/cancellation mechanism adds complexity for an unlikely local fault, so reject under the workflow low/rare rule. Existing finite-body/inactivity checks remain unchanged; no criterion is waived. | rejected — rare added complexity |
| E1 edge — stop/log exception cleanup | medium | Same verified stop/log-before-rm sequence as B5; no independent removal attempt exists on those failures. Preserve original failure while always attempting owned removal. | patch P5, duplicate root cause |
| E2 edge — partial up cleanup | medium | Same initial compose-up-before-try defect as B6; move the attempt inside the existing cleanup boundary. | patch P6, duplicate root cause |
| G1 gap — main before-import activation | medium | Pre-verified regression gap: helper tests call install themselves, so deleting main's installation can stay green. An isolated owned import probe through main must observe real local-connect denial before app import; no external DNS/provider attempt needed. | patch P8, duplicate root cause |
| G2 gap — unsafe builder rejection | medium | Pre-verified regression gap: current tests cover approved engine and staging, not remote endpoint/alternate builder/unsupported engine refusal before transfer. Add synthetic response/override cases through actual build CLI and assert no build/context transfer is invoked. | patch P10 |

Survivors are grouped only by identical defects (B5/E1, B6/E2, B8/G1). All ten groups are narrow implementation/test/documentation corrections with no new public capability, no frozen-intent change and no speculative application redesign. No intent_gap/bad_spec loopback or deferred pre-existing defect is identified.

**Resolution:** P1–P10 are implemented and parent-inspected. All 13 retained finding rows are resolved; B10 remains rejected as recorded. The focused patch run passed 71 cases. Final required verification passed 254 backend cases, contracts/assets/lint/build, native process smoke, native dev58/built57 browsers, Docker57 browsers and the complete actual image/parity/lifecycle/cleanup suite. No finding is deferred and frozen intent is unchanged.

## Parent acceptance audit — implementation checks passed, 4 December 2026

The parent read the full 2,497-line unified baseline diff, including all untracked code/tests/evidence files, then reconciled tasks, matrix coverage and documentary status. The initial host-response failure was traced to the saved-container Python guard's blanket sendmsg denial. The minimal correction allows buffered replies on existing connected INET streams while retaining new-connect/DNS/datagram denial. All implementation tasks have executed evidence; inherited Windows/human factual/manual-accessibility criteria remain explicitly unverified and are not waived. Formal three-layer review and post-patch verification are complete; this implementation is ready for its single local Story commit. Sprint review still awaits owner acceptance of inherited human/platform items.

| Frozen matrix row | Executed coverage and decision |
| --- | --- |
| Context | `test_owned_manifest_complete_and_current`, missing/changed/symlink/path/extra-input rejection and synthetic preflight passed before actual builds. Final exact staged inputs, hash binding, default-deny exclusion and stage/layer inspection pass. |
| Build/start | Native/container bind-origin tests, documented up with complete asset length/type/hash check, actual non-root/init/read-only/tmpfs/loopback/process inspection pass. HTTP headers/ranges and complete JS hash match native. |
| Parity | Shared actual four-variant/source-bundle assertions with absent/dummy key, negative asset copies and safe-serving checks pass. Docker external browser suite: 57 pass, only dev-only HMR excluded; valid unchanged native dev58/built57 evidence is retained. Actual corrected-image new-outbound denial probes pass. |
| Lifecycle | Full actual smoke passes stop 0.227s/kill 0.116s, PID/port death, stopped export/layer absence, tmpfs loss, restart/recreate old-handle rejection and final protected bytes. Backend lease/sweep/cancellation cases passed in the 254-test final run; no real-time30-minute production wait is claimed. |
| Inspection | Actual stages/all final layers/runtime/process/mount/log checks pass; native built files and seven approved resources match. No private inputs, host study/cost mount, provider call or public transfer. |
| Evidence | Exact observed host/platform/image and historical failures/confirmed fix recorded. Combined Epic1 evidence review distinguishes actual bugs from unverified human/platform requirements. Native Windows, other Docker targets, manual accessibility and full human factual acceptance stay open. |

Regression coverage includes a real 8MiB asyncio reply with forced backpressure, queued bytes and observed sendmsg calls, plus positive IPv4/IPv6 and rejected addressed/datagram/unconnected/local-socket operations. Old guard failed before correction; corrected affected 65/final 254 cases and actual image delivery pass without changing middleware, chunk size, compression, dependencies, topology or frozen intent.

## Verification

- `uv run --locked pytest backend/tests`; `uv run --locked python scripts/check_contracts.py`; `uv run --locked python scripts/verify_demo_data.py` — native/context/bind regressions, canonical contracts and assets pass.
- `npm --prefix frontend run lint`; `npm --prefix frontend run build`; documented native-dev/external-built Playwright modes — introduced delivery/parity and retained development behavior pass.
- Context/sentinel preflight **before** `python scripts/docker_demo.py build`; wrapper up/down and `uv run --locked python scripts/smoke_containers.py` — actual local image/context/non-root/network/layer/mount/lifecycle proof; same applicable browser suite against container. Reuse unchanged content/manual evidence honestly.
