> Owner update — 2026-12-08: Camilla completed functional review, accepted the Flashcards/layout behavior and requested BMAD closure. Epic 3/Stories 3.1–3.3 are done in delivery tracking. [Dated closure and unverified evidence](epic-3-acceptance-2026-12-08.md) supersede only pending aggregate functional-review wording below; no unreported test is promoted to PASS. The rest is the original revision-bound automated record.

# Epic 3 saved-demo acceptance and examiner handoff — 2026-12-07

**Status: review pending; complete-demo readiness is blocked.** Story 3.3 provides
an automated saved-demo handoff; Epic 3 stays open for manual review. This record
covers the six canonical Story 3.3 blocks in [the canonical epic](../planning-artifacts/epics.md#story-33-run-the-complete-key-free-study-demo-from-readme-with-verified-evidence).
Planning approval is separate from performed acceptance. Mandatory Build review is complete; implementation/evidence/logs form one local Story commit, without push. Required manual acceptance remains pending.

## 1. Approved catalogue and version association

Camilla's exact-edition decision and permitted uses remain in
[approval](demo-document-approval-2026-12-03.md) and
[permissions](../../demo/review/permissions.md). Document ID is
`strategisk-ledelse-v2`; display filename is `Strategisk ledelse - demoutgave 2.pdf`.
The 104,514-byte original has 26 physical pages. Native Norwegian text on pages
2–22 is eligible subject to the frozen fragment exclusions; metadata pages 1 and
23–26, headers/footers, excluded examples and absent graphics are not study sources.
No prototype/private T1–T3 material or owned test fixture is a final asset.

Exactly thirteen files are delivered: one PDF, its immutable page snapshot, three
catalogue manifests, four Summaries, two Quizzes and two Flashcards sets. Language
selects all three functions; Brief/Detailed selects Summary only. Each fixed choice
gets a fresh temporary session; both detail choices reuse the identical matching
Quiz/card assets. Every load uses the canonical strict shape and original-source
validators; native and container consume the same manifest-bound runtime bytes.

| Catalogue path | SHA-256 |
| --- | --- |
| `demo/assets/flashcard-manifest.json` | `ccce91d0478570dcd214b512c8e71855fa21ec8c3d59225a54a35b8be9749a45` |
| `demo/assets/flashcards/en.json` | `a598cf2a81e44516ee4e87b6a8087b1cdf3a611a2f7369aa7147836799a50deb` |
| `demo/assets/flashcards/nb.json` | `2fbbbda6d654bdf3ddc91a972923f4a6ae494e9168dd1e5f5b0fdd9f9ab90914` |
| `demo/assets/manifest.json` | `a18333910ab9dd054e0eeb92ae4b46fc50d025a2bc030c4401aaf641caed91c0` |
| `demo/assets/pages.json` | `4183f358829cf667d9a3598cec01c96fcffac43409b5b4bdd1b320e90586f9aa` |
| `demo/assets/quiz-manifest.json` | `2f720382a3416ecc49926d7d315c7a46f8427f77af463631929c4db1f195437b` |
| `demo/assets/quizzes/en.json` | `98302f1ece31eb9348d0228aa92df54aafe2cc7cb2a9b3e6c2e1727c00062f1d` |
| `demo/assets/quizzes/nb.json` | `7664c9fc0e8be13b87913447210471910f7b9c77f548092cc2b3e2068554defb` |
| `demo/assets/source.pdf` | `5022ba76174adabef1b7dfceaa796f27ff78179231db12ec0e2e29faa0171084` |
| `demo/assets/summaries/en-brief.json` | `8e05fc89ccba54a2cbe86060381a54f737e1e349fa738cc258771629ffa38d64` |
| `demo/assets/summaries/en-detailed.json` | `ff895725ddfaff925eb6f5aef318800e2e0cc0ef22af6ab158977d423ebd9048` |
| `demo/assets/summaries/nb-brief.json` | `b5a1dcd692e6e739f59f4eb5d765272147b1785d100ff95e6a49a49b4ebc2fd1` |
| `demo/assets/summaries/nb-detailed.json` | `4fb12d3b9964ef922c68d576e0d2d8910f4ad13b386865bddcfcd477aacf614b` |

These bytes are permitted for local checks, saved demo, associated repository
handoff, packaging and examiner delivery under the exact approval conditions.
Story 3.1 extends derived-card use; Story 3.3 grants no new publication, licence,
provider processing or cost authority. The dated Epic 2 publication instruction
applied to that reviewed delivery; this Story is local-only, with no push.
Unavailable permission/PDF/variant blocks its affected required scope.

## 2. Clean-source setup and delivery

Follow [README](../../README.md) from repository root. Native setup uses
`uv sync --locked`, `npm --prefix frontend ci`, `npm --prefix frontend run build`,
then `uv run --locked python -m backend.app.main`; open `http://127.0.0.1:8000`.
Ctrl+C stops it; repeat startup for a fresh process. Native requires no Docker.
The exact Node/npm/Python/uv baseline is 26.8.2/11.19.1/3.14.7/0.12.15.
Initial public runtime/dependency/base-image downloads are permitted and may be
required. No ignored build or installed dependency directory is assumed.

A clean tracked-source copy, initially without dist/.venv/node_modules, completed
locked sync, npm ci, build and existing bootstrap checks. Bootstrap runs no-key and
synthetic-key startup, local serving/private-route/occupied-port checks, stop and
same-port restart, plus development startup. New browser/native smoke runs use
owned free ports; the owner's pre-existing port-8000 service was preserved.

Optional Docker uses the exact 54-file context, immutable base digests and the
same contracts/assets; verify-context rejects changed/missing/symlink inputs.
README documents build/up/down/restart. Runtime is one non-root process, loopback
publication, read-only filesystem, bounded tmpfs, dropped capabilities and no
study/cost mounts. Images stay local. The isolated-port smoke mode preserves an
occupied 8000 and explicitly omits fixed-port Compose lifecycle checks.

Observed native target: macOS 26.6.2 (25G83), Apple arm64, CPython 3.14.7, Node 26.8.2, npm
11.19.1, uv 0.12.15, Playwright 1.65.1 Chromium 159.0.8154.6. Browser emulation's
Windows user-agent does not constitute a Windows execution. Docker target:
macOS Apple arm64 Docker Desktop desktop-linux, linux/arm64; base manifest/tool
records are [container baseline](../../deployment/container-baseline.json).
Delivered image is `sha256:5bbb8dd98da21301a2b3c2de4b565afc9ca17efa874f0ad895e6c1a2df9d6280`.
Other host/CPU/native Windows combinations remain unverified.

## 3. Complete combined journey and performed cases

The updated `frontend/tests/flashcards.spec.ts` preserves eight fresh real-asset
cases: nb|en × brief|detailed × Quiz-first|cards-first. Each reads Summary/source,
explicitly loads practice, forces an incorrect Quiz answer using the accepted key,
checks Confirm/locks/wrong explanation/original sources, finishes all questions,
checks actual score/wrong list/review/Home Continue and restarts the same Quiz.
Every card checks its accepted front/answer, sources, count, front-before-reveal,
source-close back/focus, position/front on function return, end and same-set restart.
Quiz draft survives cards; accepted Summary survives both. Cancel preserves state;
confirmed New session returns empty Home, unchecked acknowledgement and disabled
practice. Exactly one Summary/Quiz/card content request occurs; no source fetch or
restart generation occurs. Per-case finally ends the owned backend handle.

The shared `scripts/smoke_sessions.py` compares exact accepted Summary/Quiz/card
DTOs and original segments for both request orders in all four fixed choices.
Native no-key and dummy-key runs test independent handles, two-session capacity,
duplicate attempts, text-free heartbeat, repeated end/no revival and process restart;
shared approved/review/cost bytes remain unchanged. Container uses these same
assertions for no-key/dummy-key safety/parity and owned negative assets.

Final executed browser results: **137 native cases pass, one Vite/HMR case is
explicitly skipped in external built mode; 31 container Flashcards cases pass.**
All eight combined cases pass on both built native and the exact container image.
The final backend suite has **475 passes**, no failures/skips. Contracts, lint,
build, all data CLIs, native session smoke, context verification and isolated-port
container safety/parity pass. The clean-source locked setup/bootstrap passes.

Durable executed statuses, case IDs, exact code/schema/configuration/review hashes,
image identity and source-review reuse are in
[story-3-3-test-results.json](story-3-3-test-results.json). Raw temporary runner files
are not a handoff dependency. Browser traces/screenshots stay ignored/local.

## 4. Failure, relevance and privacy boundaries

Existing regression cases exercise strict whole-reply malformed rejection, Summary
whole-candidate source rejection, Quiz/card whole-item source rejection, rollback,
actual reduced counts/notices, zero rejection and manual recovery. Exact then NFC
plus collapsed whitespace matching remains page-local; no fuzzy/case/number/
punctuation edits, repair/refill/retry/fallback/live mode is introduced.

Inherited and rerun owned boundary cases cover duplicate/stale/cross-session and
attempt/set/round callbacks, pending results without navigation/focus theft, pending
ending without revival, uncertainty/wake/expiry/reload and protected asset/cost
bytes. Hostile text renders inertly without executable markup or content-directed
fetch/action. Local app/control traffic is distinguished from outbound provider,
model, token, billing and budget traffic; network-denied native/actual-container
runs exercise the saved path. No runtime parser/extraction or provider call runs.
Lease clocks in tests are owned fixtures, not a new measured 30-minute production
expiry observation. Do not infer real-PDF cleanup deadlines from saved playback.

## 5. Source-quality, accessibility and observed use

The original-PDF reviews remain separate from runtime matching and rendering:
[Summary coverage](../../demo/review/coverage.md),
[Summary claims](../../demo/review/quality.md),
[Quiz coverage](../../demo/review/quiz-coverage.md),
[Quiz quality](../../demo/review/quiz-quality.md),
[card coverage](../../demo/review/flashcard-coverage.md),
[card quality](../../demo/review/flashcard-quality.md).
Current candidates/PDF/snapshot/review files are revision-checked; unchanged
source reviews are explicitly reused, not described as newly performed human work.
All 54 delivered runtime inputs match the baseline byte-for-byte, including candidate/source/schema/product-validator code. Story 3.3 changes only handoff/test helpers and evidence.

Summary retains frozen original-PDF readable-text scope, five Brief core points
and five additional Detailed points (minimum three); all 66 contributing locations
were independently checked. Quiz/card correctness, each-reference support and
same-item joint thresholds remain at least 9/10 per language (all if smaller),
without pooling or changing denominators. Existing reviews report 10/10 separate
and joint for each full Quiz/card language set and all displayed locations (cards
11/11 each). Known findings must be corrected/retested regardless of thresholds.
Original separate passages and combined support remain inspectable; location is
never factual support, coverage is never silently reduced and full-PDF/graphics
coverage is never claimed.

Prior Quiz wording corrections, card fixture/schema review corrections and the
container buffered-sendmsg defect/retest history remain in their original dated
reports. New test-only findings/retests are retained in the results artifact and
below. No unresolved source defect is reclassified as a numeric pass.

Automated 320px/reflow, ≤540px alignment, enlarged text, reduced motion, axe,
keyboard/focus and literal long-text checks are distinct from real manual work.
Human review must cover original-language sources, dialog containment/restoration,
3px focus, 44×44 targets, 4.5:1 normal-text and 3:1 large-text/control/focus contrast,
actual 200% zoom, devices and full screen-reader/keyboard journey. Those missing
observations remain blocked. No observed UJ-1 participant session occurred here.

## 6. Requirement mapping and remaining acceptance

| Requirement scope | Implemented/tested evidence | Remaining status |
| --- | --- | --- |
| FR-42 complete saved demo | README, approved 13-file catalogue, eight UI journeys, native/container exact parity and key-free boundaries | Manual/platform/observed gaps block complete readiness |
| FR-3 retained cross-function content/progress | Full order matrix, Quiz draft/lock/result/review retention and cards front-return/restart; no extra content calls | Automated scope tested; human walkthrough blocked |
| FR-4–15 excluding retired IDs; 17–19, 21, 24–37 | Summary language/detail, recall, Confirm/feedback/results/restart, actual counts and original sources through existing canonical contracts/tests | Source/editorial reuse is not human factual sign-off |
| Applicable FR-44–46 fixed-session information/acknowledgement | Explicit selected document/settings, saved/live explanation, cancel/end/wake/lease/isolation privacy behavior | Actual upload/live-transfer obligations remain Epic 4 |
| NFR-1–5; SR-1–4; applicable AR/UX/EV | Existing bounds, accessibility automation, memory-only ownership, loopback/safe packaging and precise revision evidence | Actual device/zoom/screen-reader, Windows and permitted UJ-1 blocked |
| AR-1–4,7,13–14,19–21,24–28,31; EV-3–4,6–9; UX-DR1–14,16–25 | Consolidated only for delivered saved surfaces; per-story records retain detailed evidence/limits | UX-DR15, live-specific evidence and unperformed manual checks remain separate |
| FR-1/2/38–41/43 and live FR-45/46; SM-6 | Saved operation makes no support/learning/time-saving/live-quality claim | Epic 4 real upload/extraction/model/provider/context/cost/process/platform and full live T1–T3 matrix outstanding |

| Blocked check | Owner / next check and evidence conditions |
| --- | --- |
| Human factual/source acceptance | Camilla or authorized independent reviewer reads exact original PDF and every candidate under frozen coverage/support/joint rubric; record separate counts, defects and retests. |
| Native Windows | Owner with real Windows host/VM runs README locked setup/build/start/stop/restart, all matrix paths and checks; record exact source hash, Windows/CPU/browser/runtime. macOS/WSL/container success is insufficient. |
| Actual device/zoom/full keyboard/screen reader | Owner/authorized tester records device/browser/viewport/actual zoom and assistive technology across all functions/source/dialog/end paths, all specified visual/accessibility thresholds and defects. |
| Observed UJ-1 | Obtain participant permission before observation; record actual implemented use, source-checking difficulties/corrections without claiming synthetic usability. |
| Assignment/rubric/deadline reconciliation | Camilla supplies/verifies authoritative original assignment; compare setup/test/reflection/stack rationale and deadline only after reading it. No deadline/rubric/support guarantee invented. |
| New fixed-port Compose lifecycle run | Preserve existing owner service; when owner frees 8000, run default smoke_containers. Reuse dated unchanged revision-bound lifecycle evidence only for its recorded scope. |
| Aggregate manual review | Camilla reviews the three implemented Stories together; Story statuses stay review and Epic 3 stays open until that decision and required evidence are recorded. Mandatory Build review is complete. |

Camilla owns all deliberately saved evidence. Shared content-safe records stay in
`demo/review/` and this implementation directory; raw extracts/renderings/participant
notes/screenshots stay in ignored private/output or local temporary storage, outside
ordinary logs, accessible only to Camilla/authorized reviewers. Before observed use,
record participant allowed uses/access and review/deletion conditions there. Recheck
on candidate/source/schema/validator/scope changes; delete redundant disposable
copies only after acceptance verification or owner request, preserving originals and
approval/defect history. No private evidence/original document was deleted here.

## New findings and retests

Initial sandbox default uv cache/socket access was restricted; isolated UV cache and
approved loopback execution allowed checks without modifying runtime boundaries.
Default browser/Compose attempts refused occupied 8000; no owner process was stopped.
New assertions initially used a wrong Summary source accessible name, expected a
correct-feedback explanation that is intentionally only shown for wrong answers,
and compared innerText against textContent. Selectors/expectations/DOM comparison
were corrected while retaining forced-wrong-answer explanation/source assertions.
Navigation keyboard tests now wait for their defined focus before Reveal activation;
initial load has no invented card-heading focus requirement. A CLI parse initially
inherited pytest arguments; explicit argv fixed it and backend regression was rerun.
Timeouts in the first full attempt left owned test sessions and caused later real
cases to hit capacity; final runs start fresh owned processes and keep per-case
finally ending. Executed counts and affected retests are recorded in the JSON.


## Reproducing the changed automated scope

Use README's locked setup/build and data/check commands. For built-native browser
checks, run `uv run --locked python -m backend.app.main --port 8001` in one terminal;
in another use `PLAYWRIGHT_EXTERNAL_SERVER=1 PLAYWRIGHT_BASE_URL=http://127.0.0.1:8001 npm --prefix frontend run test:e2e`
(macOS), then Ctrl+C the owned server. Append `-- --grep "real cards"` to run
only the eight complete combined cases. README gives PowerShell environment setup
and cleanup. Preserve other sessions' services; choose an actually free port.

For Docker, README's wrapper builds the approved staged context and starts/stops
the image without needing native dist. Against its running built service use the
same external browser command; append `-- flashcards.spec.ts` for the 31-case
container scope. The current execution used existing `guarded_container`,
`available_port`, `launcher_probe` and `check_configuration` helpers with a matching
free app/host port, the same image ID above and finally cleanup. No temporary-only
script or synthetic final asset is needed to reproduce the documented default path.
The durable `smoke_containers.py --isolated-port` runs exact native/container
DTO/parity/safety on an owned free port; default smoke additionally requires 8000
free for actual Compose lifecycle. Shared `smoke_sessions.py` covers both request
orders without any script override.

## Case identity derivation and collection

Case IDs use SHA-256 of UTF-8 bytes with no trimming, Unicode normalization,
case folding, separator rewriting or other normalization. Backend input is the
JUnit testcase `classname` attribute (empty string if absent), literal `::`, then
the testcase `name` attribute including its exact parameter suffix. Browser input
is the Playwright JSON spec `file` field exactly as emitted (relative filename),
literal `::`, then that spec's exact `title`; project, suite path, retry and status
are not part of the hash. These rules apply to Story 3.3 IDs; reused historical
reports retain their own original policies.

Collect the complete backend report with
`uv run --locked pytest backend/tests --junitxml=<local-report>.xml`; collect the
browser report by appending `-- --reporter=json` to the documented external-server
npm command and redirect stdout to `<local-report>.json`. npm prints its command
preamble before JSON: parse the substring beginning at the first newline followed
by `{` (excluding that newline), or the entire file if it starts with `{`.
Walk `suites` recursively, then each suite's `specs` and each spec's `tests`.
Playwright expected/unexpected/skipped/flaky map to passed/failed/skipped/flaky;
JUnit failure/skipped children map to failed/skipped, otherwise passed. No raw
study payload, environment, private path, assertion error or session handle is
copied into the durable status record.

The skipped browser case is directly traceable: `bootstrap.spec.ts`, title
`real development proxy and Vite HMR use the single local API`. External built
mode deliberately skips this development-only case. Its exact file/title/hash
are included in the JSON; a Windows user-agent is not platform evidence.

## Executable isolated container browser reproduction

After README locked setup/build and `docker_demo.py build`, run this exact command
from repository root in macOS zsh. It preserves occupied 8000, binds matching owned
free app/host ports, checks the actual runtime configuration, runs the 31-case
browser scope and cleans up through the existing context manager even on failure.
The raw report remains in ignored owner-local `output/`, not ordinary app logs.

```sh
uv run --locked python - <<'PY'
import os
from pathlib import Path
import subprocess
from scripts import smoke_containers as checks
from scripts.smoke_bootstrap import available_port

checks.PORT = available_port()
checks.CONTAINER = 'study-buddy-owned-story-3-3-browser'
report = Path('output/story-3-3-container-browser.json')
report.parent.mkdir(parents=True, exist_ok=True)
with checks.guarded_container(key=False) as name:
    checks.launcher_probe(name)
    checks.check_configuration(name)
    env = {**os.environ, 'PLAYWRIGHT_EXTERNAL_SERVER': '1',
           'PLAYWRIGHT_BASE_URL': f'http://127.0.0.1:{checks.PORT}'}
    with report.open('w') as output:
        result = subprocess.run(
            ['npm', '--prefix', 'frontend', 'run', 'test:e2e', '--',
             'flashcards.spec.ts', '--reporter=json'], env=env, stdout=output)
    result.check_returncode()
PY
```

## Build review corrections and focused retest

The isolated main path now invokes the existing actual-container configuration
inspection for both no-key/dummy-key containers and resets PORT on every invocation.
Targeted main-path cases verify both isolated omission of Compose and default-port
reset. Matrix assertions compare all accepted bundles to the existing canonical
loaders, verify fixed language/detail and immutable-snapshot original source
segments/highlights/filename/page metadata, observe every interaction request and
reject source/non-control fetches. Final card return asserts its exact first prompt,
Front status and absent answer/source controls. UI ending must return a successful
`ended` response and make the original handle unavailable before either cleanup.
The original idempotent finally remains; a separate-deadline fixture teardown also
ends each owned handle after body timeout so later cases cannot inherit capacity.
Focused retests pass: **17 container smoke-helper tests** and **all eight built-native combined matrix cases**, with no failures/skips. Refreshed test/helper identities and exact collection commands are in the JSON.
Earlier full results describe their original revisions; parent owns full post-review
verification and final log/spec/status reconciliation. No manual/platform/observed
check is promoted to passed by these corrections.

## Final parent audit and post-review verification

All three mandatory review layers completed; fourteen individual findings/verdicts are retained in the specification. Applicable fixes are complete, with no new introduced issue deferred. Parent read the staged diff and patches, checked every matrix row against executed backend/browser/smoke cases and explicit blocked-evidence assertions, and independently audited recorded hashes/current baseline runtime bytes.

Final post-review results: **475/475 backend**, **137 native browser passes plus one intentional built-mode HMR skip**, **31/31 container browser passes**, and **8/8 complete choice/order journeys on each entry**. Contracts/lint/build, three saved-data verifiers, native both-order no-key/dummy-key smoke, exact 54-file context and isolated actual-container configuration/layers/serving/negative/parity checks pass. Owned servers/containers are cleaned; the owner's port 8000 was untouched. Clean-source setup/bootstrap and unchanged source-review evidence retain their recorded valid scope.

The first parent lint check flagged the Playwright fixture callback named use as a React hook in try/finally. Renaming the callback preserved cleanup behavior; lint and the subsequent full frontend/runtime checks pass. Current identities and per-case outcomes are regenerated from final reports. No app/runtime/asset change or human/observed PASS is inferred. The completed Story implementation stays in sprint review for aggregate Epic 3/manual follow-up.
