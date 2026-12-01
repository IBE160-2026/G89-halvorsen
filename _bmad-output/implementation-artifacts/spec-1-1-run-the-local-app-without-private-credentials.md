---
title: '1.1 — Run the local app without private credentials'
type: 'feature'
created: '2026-12-01'
status: 'in-progress'
baseline_commit: 'd5bcaa9eb3b5a3c80883fe6ff9006d7ff19e060f'
route: 'dispatch'
story_key: '1-1-run-the-local-app-without-private-credentials'
review_loop_iteration: 0
context:
  - '{project-root}/_bmad-output/implementation-artifacts/epic-1-context.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Students and examiners have no runnable application.

**Approach:** Deliver story 1.1: official Vite React/TypeScript starter, one FastAPI process, health API and approved English Home shell, with reproducible native commands.

## Boundaries & Constraints

**Always:** Verify supported compatible versions and canonical pins/locks before consumers. Serve built UI/API on loopback/same origin without Node at demo runtime. Preserve approved Home identity; learning destinations stay unavailable. Ensure labelled controls, keyboard order, visible focus, reduced motion and 320px reflow. Missing native macOS/Windows evidence blocks full acceptance.

**Never:** Add working upload/settings/sessions/content, PDF/model SDKs, databases, caches, extra workers or Docker. Build/start/health/Home cannot contact provider/token/billing/budget endpoints or require/create cost files. Host keys cannot enable live behaviour or leak through assets/responses/errors/logs. Exclude private configuration/PDFs/study data/cost sidecars from Git and served files. First setup may download public dependencies.

## I/O & Edge-Case Matrix

| Scenario | Input/state | Expected behaviour | Failure handling |
|---|---|---|---|
| Native demo | Locked install and built frontend | One loopback FastAPI process; Home and assets load; `GET /api/health` returns only `{"status":"ok"}` | API errors remain JSON |
| Route boundaries | Unknown API/asset/private path; traversal | 404; never repository contents or Home as a missing asset | Safe content-free response |
| Client navigation | Reload `/` or `/home` | Home shell; no fabricated content | Other UI routes return 404 |
| Key boundary | No key, then unrelated synthetic provider key | Same build/start/health/Home; no external runtime requests, key exposure or cost initialization | Generic local diagnostics |
| Local failure | Missing prerequisites/build or occupied port | Actionable local installation/build/port explanation | No environment dump or provider retry advice |
| Development/lifecycle | Vite plus one API process; stop/restart | Explicit local proxy/origins, Vite HMR, manual backend restart; clean shutdown | No orphan or hidden service |

</frozen-after-approval>

## Code Map

- `README.md`: course context; no app exists. `.gitignore`: builds/secrets/private-data exclusions.
- `_bmad-output/planning-artifacts/epics.md`, Story 1.1: canonical six acceptance blocks.
- `epic-1-context.md`: AD-1/15/16 and final UX; source documents remain authoritative. `architecture/technology.md`: broader reference only.
- `_bmad-output/planning-artifacts/ux-designs/ux-G89-halvorsen-2026-11-14/mockups/selected-shell.html`: reuse logo geometry, never preview wrappers/scripts/CSP.

## Tasks & Acceptance

**Execution:**
- [x] `.node-version`, `.python-version`, `pyproject.toml`, `uv.lock`, `frontend/package{,-lock}.json` — verify/pin one compatible baseline and package manager; scaffold explicitly versioned official `react-ts`. Check installed Node 26.8.2/Python 3.14.7 first. Record starter provenance; include FastAPI/Uvicorn and required tooling only.
- [x] `backend/app/{__init__,contracts,main}.py` — pure `HealthResponse`, API precedence, narrow build serving and explicit Home routes. Development starts without a build; demo explains missing build.
- [x] `frontend/src/api/{types,client}.ts`, `scripts/check_contracts.py` — matching health type, response validation, drift check and relative requests.
- [x] `frontend/src/{main,App}.tsx`, `frontend/src/{index,App}.css`, `frontend/index.html`, `frontend/src/assets/brand.svg` — truthful saved-demo shell; grey `#edeef2`, ink `#343a40`, original green/gold/blue logo, Avenir/Segoe/system type. Wrapping Home/Summary/Flashcards/Quiz navigation; Home active, learning disabled; explain forthcoming functions and show honest local health. Use 44px targets, 3px focus and required contrast.
- [x] `frontend/vite.config.ts` — loopback/strict port and explicit local `/api` proxy; no broad CORS or environment injection/external assets.
- [x] `.gitignore`, `backend/tests/test_bootstrap.py`, `scripts/smoke_bootstrap.py`, `frontend/tests/bootstrap.spec.ts`, `frontend/playwright.config.ts` — test matrix edges, contract agreement, synthetic-key exposure, no cost initialization, real serving/proxy, shutdown/restart and browser accessibility/reflow.
- [x] `README.md` — retain course context; exact prerequisites and root-relative locked install/build/demo/two-terminal dev commands for macOS/PowerShell. Windows uses manual backend restart/Vite HMR. Document troubleshooting, shutdown, downloads and observed OS/CPU/runtime/browser results; unavailable platforms remain unverified.

**Acceptance Criteria:**
- Given documented prerequisites and a clean checkout, when native checks run, then all six canonical Story 1.1 acceptance blocks pass; missing platform evidence is blocked, never accepted.

## Implementation Notes

- Implemented the versioned official `create-vite@9.4.0` `react-ts` baseline with exact Node 26.8.2/npm 11.19.1/Python 3.14.7/uv 0.12.15 runtime records and committed-lock candidates; public package compatibility was checked before application consumers.
- The single FastAPI process exposes the pure health contract, explicit Home routes and narrow built assets; no provider configuration, live mode, study-data persistence or cost initialization exists. Development starts without a build, uses the explicit Vite loopback proxy and manual Python restart.
- Preserved the approved English Home identity and exact Lucide 1.17.0 layers geometry with attribution, truthful future-feature notices, disabled learning destinations and honest local health/retry.
- Execution tasks are implemented. Full acceptance remains blocked by unavailable native Windows evidence; manual browser zoom and VoiceOver/NVDA checks also remain unverified. The story status intentionally remains in progress.
- Parent independently inspected the staged unified diff, reran all 34 backend tests, contract check, lint/build, native process smoke and all five Chromium tests, and inspected desktop/320px screenshots. The approved frozen block is unchanged. No later story has started.
- Step 3 acceptance gate remains unsatisfied by unavailable native evidence, so formal Step 4 review has not started and no completion is claimed. Resume the acceptance audit after recording the missing evidence, then continue the workflow.

- User-directed Home refinement on 2026-12-01 restores “Make studying easier” and final heading tokens, approved illustration details/corner forms and a symmetric 760px center column. The full composition shares spare vertical space and flows naturally on smaller screens; mobile navigation preserves single-line labels and 44px targets. Existing preview copy and unavailable learning functions remain truthful.
- Verification after refinement: frontend lint/build, all six Chromium tests and visual desktop/390px/320px inspection pass; geometry/axe/focus checks span 1440/1280/900/640/390/320px, plus spare-height centering at 1440×1200. An observed Ctrl+C cancellation traceback was fixed; 34 backend tests, contract and native smoke including SIGINT/restart pass. Impeccable's engine was unavailable, so layout was assessed independently from source and rendered images; no detector PASS is claimed. Native Windows and manual acceptance remain outstanding.

- Final user-directed Home adjustment: information and health groups now stack in one centered column at every width, with centered headings/body copy and Check connection at the bottom. This supersedes the earlier two-column desktop arrangement. Existing heading, artwork, palette, typography and functionality are preserved. Six Chromium tests, lint/build and visual desktop/390px/320px inspection pass; checks cover group order, text/button centering, responsive bounds and health-error wrapping. Story remains in progress pending the previously recorded acceptance evidence.

## Spec Change Log

## Review Triage Log

## Design Notes

No intent gaps or irreversible actions. Footprint: frontend/backend, contract, tests/docs. Default Python: 3.9.6. Support checked 2026-12-01: [Vite](https://vite.dev/guide/), [Node](https://nodejs.org/en/about/previous-releases), [Python](https://devguide.python.org/versions/). Pin before consumers.

## Verification

- `uv sync --locked` and `npm --prefix frontend ci` — reproduce committed locks.
- `uv run --locked pytest backend/tests` and `uv run --locked python scripts/check_contracts.py` — boundary/contract checks pass.
- `npm --prefix frontend run lint` and `npm --prefix frontend run build` — lint/type/build pass.
- `uv run --locked python scripts/smoke_bootstrap.py` and `npm --prefix frontend run test:e2e` — actual serving, lifecycle and browser checks pass.
- Each native target: build/start/health/Home, keyboard/zoom/320px, proxy/HMR, stop/restart/no surviving process. Record unavailable evidence honestly.

### Observed implementation evidence — 2026-12-01

- macOS 26.6.2 (25G83), arm64; Node 26.8.2/npm 11.19.1; CPython 3.14.7/uv 0.12.15; Playwright Chromium 159.0.8154.6.
- Locked Python/npm installation, 34 backend tests, contract projection, frontend lint and TypeScript/production build passed. Synthetic provider and Vite-prefixed keys did not appear in built assets.
- Actual process smoke passed no-key/synthetic-key startup, minimal health, Home/assets/private/traversal routing, no outbound runtime connections or cost changes, missing-build diagnostics, build-free development startup, occupied-port diagnostics and clean same-port shutdown/restart.
- Five Chromium tests passed: Home reloads, local-only browser requests, axe checks, keyboard order/3px focus, reduced motion, 320px/enlarged-text reflow, malformed-health recovery and real development proxy/HMR. Desktop/320px screenshots visually inspected.
- Windows and manual browser zoom/screen-reader evidence are unverified; no cross-platform acceptance is claimed. Exact commands, provenance, prerequisite errors and evidence limits are recorded in README.

### Matrix audit

All six matrix rows have executed passing automated coverage on macOS: native demo and key boundary (`test_key_free_contract_and_no_network`, process smoke, Home browser tests); route boundaries (`test_narrow_routes_never_fall_back_to_home`, symlink test, process smoke); client navigation (both Home browser tests and unknown-route tests); local failure (missing-build and occupied-port process checks); development/lifecycle (build-free development smoke, clean same-port restart and real proxy/HMR browser test). No test was skipped. Prerequisite installation diagnostics are documented; native Windows execution and manual accessibility evidence remain outstanding rather than inferred from macOS automation.

### User feedback — 2026-12-01

Camilla accepted the revised Home appearance: “Dette ser bra ut nå”. Record this
as visual design approval, without inferring particular manual viewport, zoom,
screen-reader or Windows test results. Story remains in progress; later stories
remain unstarted until explicitly requested.
