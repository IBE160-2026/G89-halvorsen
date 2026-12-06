# Story 2.2 verification — 2026-12-06

Implementation and mandatory three-layer Build review are complete. Every finding has an individual verdict in the specification and all introduced findings are corrected; there are no new deferred findings. Human/aggregate Epic 2 acceptance is still pending as instructed. This delivers the saved question loop, not results/scoring/restart, Flashcards, live PDF/model processing or additional API/cost authority. All ten existing demo files are unchanged from the Story 2.1 baseline. Code, evidence and logs are recorded in one local Story commit; no push.

## Seven canonical acceptance blocks

| Block | Implementation and observed evidence | Boundary |
| --- | --- | --- |
| 1 — shared entry/resumption | Top Quiz, Summary Go to Quiz and Home Continue use the same controller/attempt. Navigation does not request data; explicit Load saved Quiz does. Home remembers last learning view, initially Summary. All four actual nb/en × Brief/Detailed journeys pass. | Fixed language chooses the set; level affects Summary only. No synthetic material replaces approved assets. |
| 2 — saved request/publication | Existing locked workspace owns independent Quiz attempt/result and bounded tasks. Repeated requests deduplicate; raw candidates undergo whole-shape/source revalidation under the lease lock. Safe typed failures separate installation from transient retry. Summary and practice remain intact. | No previously constructed accepted DTO bypass, automatic retry/refill/fallback or provider/cost operation. |
| 3 — explicit confirmation | Four native-radio alternatives, editable draft, neutral disabled Confirm until selection. Confirm locks once; English-labelled Correct/Incorrect, wrong-answer explanation/correct option in fixed study language; no feedback/source control before confirmation. | Text is inert; app owns associations. No attempt score/history. |
| 4 — retained navigation | Actual N, draft/locked answers/current position persist across Previous/Next/Summary/Home/Continue. Next requires feedback. Background publication does not navigate. Last feedback remains N/N without finish/results controls. | Results/review/restart remain Story 2.3. |
| 5 — original sources | Existing panel uses attached original segments and separately labelled contributions, including two references for real Q9. Close/Escape preserve locked question and actual-trigger focus/scroll without source fetching. | Location is not semantic verification; human content acceptance remains tracked against Story 2.1. |
| 6 — lifecycle/relevance | Session/function/result/practice membership and lease gates protect selection, confirmation, navigation and source use. Cancel preserves state; ending clears synchronously, stale responses cannot revive it. Wake requires validation; reload restores no progress. | Owned clocks/automated browser evidence do not assert actual unattended expiry or human assistive-technology use. |
| 7 — integration/design/delivery | Backend and browser matrix, real saved journeys, native/container parity/lifecycle, 48-file context and visual inspection pass. Blue tokens, balanced mobile option tracks, centred source action, 3px focus and measured contrast/reflow are verified. | Native Windows, actual device/zoom/screen-reader observations and aggregate human Epic 2 review remain unverified. |

## Frozen matrix audit

Every row has executed, passing cases in the four retained runs; no skipped/disabled case is counted as coverage. Backend names below are base test functions in `test_quiz_sessions.py`; browser cases are in `quiz.spec.ts`.

| Frozen row | Passing tests used in parent audit |
| --- | --- |
| First visit/request/repeated clicks | `test_navigation_read_never_loads_and_explicit_request_deduplicates`; four real saved Quiz journeys; delayed publication/single admission browser case. |
| Draft/Confirm/repeated Confirm | Draft/lock/previous/navigation/Cancel browser case; four real complete question loops and width-specific keyboard cases. |
| Next/Previous/Home/Summary/Continue | Draft/lock/resumption browser case and four real N/N journeys; no second request or result control. |
| Missing/malformed/bad sources/zero/reduced | `test_raw_runtime_validation_is_atomic_and_never_trusts_accepted_dto`, `test_explicit_retry_and_safe_failure_preserve_summary`; malformed/wrong-language/bad-membership/zero browser cases; actual-container negative smoke. |
| Multiple sources/Close/Escape | Four real original-source journeys plus four width-specific source/keyboard cases; existing source-panel Close/Escape/focus/scroll suite. |
| Cancel/end/expiry/wake/reload/stale | `test_late_wrong_session_duplicate_publication_cannot_revive`, `test_expiry_during_acceptance_never_publishes_or_renews`, `test_end_with_both_function_tasks_holds_capacity_until_both_release`; wake/end/reload, pending end, pending wake, five lost-ack states and known-attempt mismatch browser cases; existing session expiry/heartbeat suite. |
| Languages/details/native/container/long/hostile | Four actual language/detail journeys in each browser delivery run; synthetic long/inert text and four viewport/axe/keyboard/token cases; native/container parity/lifecycle smokes. |

## Executed verification

Locked host toolchain: macOS arm64, Python 3.14.7/pytest9.2.0; headless Chromium 159.0.8154.6. uv used the writable temporary cache; no dependency locks changed. Loopback/browser/Docker checks used authorized owned processes; no unrelated service was stopped.

| Check | Actual result |
| --- | --- |
| `uv run --locked pytest backend/tests` | **371 passed**, no skipped/error/failure cases; includes 24 Quiz session cases and 3 bootstrap cases. |
| Full `npm --prefix frontend run test:e2e` | **94 passed**, including real Vite HMR, existing Home/Summary/source regressions and introduced Quiz cases. |
| Built-native Quiz suite, external production server | **36 passed**, including four real language/detail journeys and negative/recovery/layout cases. |
| Actual rebuilt-container Quiz suite | **36 passed**, same Quiz cases against local production image. |
| Contract drift, frontend lint/build | Passed. |
| Summary/Quiz data verifiers | Four Summary variants and two Quiz variants valid. |
| `scripts/docker_demo.py verify-context` and local build | Exact 48-file context/hashes/private exclusions; approved pinned local linux/arm64 image built without publishing. |
| Native bootstrap/session smokes | No-key/synthetic-key boundaries, fixed Summary/Quiz parity, request dedup, two-workspace capacity, heartbeat/end/restart and unchanged protected bytes/costs pass. |
| Container parity/lifecycle smoke | Actual-image no-key/synthetic-key outbound denial, safe serving, missing/malformed/source negatives, stages/layers/mounts, graceful/forced stop/restart/recreation and unchanged protected bytes pass. |
| Asset identity | All 10 existing demo-file SHA-256 values match baseline; no question/source/manifest bytes changed. |

[Durable sanitized per-case outcomes](story-2-2-test-results.json) retain every case/status from the four JUnit runs. Backend parameters, machine identity, private paths, output and study content are excluded; browser titles are audited static labels from the source tests. Parent audit matches the exact hashed case identities to local JUnit. Screenshots/raw working reports remain local temporary evidence, not Git assets.

## Reconstructing per-case identities

Produce JUnit with `pytest --junitxml=<local-file>` or `PLAYWRIGHT_JUNIT_OUTPUT_FILE=<local-file> npm --prefix frontend run test:e2e -- --reporter=list,junit` (use the external-server flag and Quiz file for built delivery runs). For each XML testcase, in document order, read its `classname` and full `name` attributes. The exact identity is SHA-256 of the UTF-8 string `classname + "::" + name`. The durable backend testName is the name before its first `[`; browser testName is the fixed, audited source title. caseOrdinal counts repetitions within each `(testClass, testName)` pair, starting at one for each run. Status comes from failure/error/skipped child presence, otherwise passed; totals are counted from these rows. These rules reconstruct every retained row without exporting backend parameter values. Named browser titles now map directly to the source and matrix above.

## Visual and accessibility evidence

The parent inspected native request/question/selection/correct/incorrect/last-feedback states, long real Q9 and its two-source panel at 1440/390/320px. Screen captures preserve real approved content and unchanged original references; original-source views were captured as viewport images. All widths have no horizontal overflow; source prose stays left-aligned, narrow prompts/options/feedback/actions are centred. Native radio controls, labelled outcomes and actual-trigger focus restore passed scripted keyboard/axe checks. 27 local screenshots and safe measurements are under the owned temporary visual-evidence folder.

| Rendered measurement | Ratio / result |
| --- | --- |
| Quiz text on canvas | 10.49:1 |
| Normal option border on white | 4.13:1 |
| Border against selected tint | 3.51:1 |
| Keyboard focus against canvas | 6.14:1; 3px |
| Active Quiz action text | 7.06:1 |
| Disabled Confirm text | 6.05:1 |

Additional browser geometry assertions cover 1280/540/390/320px; long/hostile text, keyboard, axe, centred option/action geometry and exact active/disabled/focus tokens pass. These are Codex rendering/automation observations, not physical-device, actual browser-zoom, VoiceOver/NVDA or human correctness acceptance. No new factual review of unchanged source material is claimed.

## First defects and corrections

- Three initial failure-state cases exposed duplicate hidden status regions. Status rendering was restricted to the visible view; the failure-state tests subsequently pass.
- Parent visual QA found inherited green Quiz actions and unbalanced mobile option/source alignment. Existing selected blue tokens, equal radio/text/empty tracks and centred source action were applied; measured geometry/colours/keyboard-focus tests cover the correction. One focused style run initially served stale built CSS, then rebuilt dist; focus assertions use actual keyboard modality rather than mouse-origin programmatic focus.
- Parent boundary tracing reproduced lost Quiz admission acknowledgement plus offline state: a valid session could remain trapped by an unknown server attempt. The failing-before regression was retained locally. Recovery now validates session/lease/Summary while withholding unknown Quiz content, then requires explicit Try again to reacquire the deduplicated identity. Accepted/loading states can recover deliberately; installation failures offer no misleading retry; known-attempt mismatches still withhold material and preserve draft/locks. All five server-state cases and known-mismatch/pending-wake controls pass.
- Contract inspection exposed a duplicate required root member in generated JSON Schema. The exporter list was corrected and a required-members uniqueness/completeness regression was added. At that checkpoint contract generation/drift/build and all 365 backend tests passed; the final post-review count is recorded above. The generated metadata changes the built bundle; browser, native and rebuilt-container checks were rerun against the corrected revision. The runtime validator reads definitions only.
- A final expired-source-open guard withholds Quiz source material before a suspended/wake handler can act; normal source/lifecycle regressions pass. No criteria or expected product behaviour were weakened to fit failures.

## Mandatory review corrections

All three context-free layers returned before parent triage. The specification retains individual verdicts for ten blind findings, two edge findings and one verification gap; the duplicate recovery-focus findings were grouped only after each verdict. No frozen intent, criteria or test expectation was relaxed. All findings route to direct patches, with no new deferral or loopback.

- Confirmation focuses the existing feedback region; successful Quiz revalidation focuses its existing heading. Keyboard confirmation continues naturally into the source action. The first new keyboard case began before the pending entry-focus animation frame completed; its setup now awaits that observable entry focus before exercising the unchanged confirmation expectation. The focused regression and final full runs pass.
- The consumer rejects blank prompts/explanations/options and the shared aggregate source limit before creating practice. Matching loading/rejected validation cannot expose a retained accepted Quiz; subsequent authoritative acceptance preserves drafts/locks.
- Expected acceptance rejection stays saved-invalid; an unexpected operational exception reaches the existing operation-failed path. New backend cases distinguish both, cross expiry during both acceptance outcomes, and end both cancellation-resistant function tasks in either release order without early capacity release or late publication.
- Controlled-clock Quiz cases exhaust all twenty polls and the ten-second request timeout, preserve Summary and require explicit deduplicated recovery. Real incorrect-answer journeys now assert the exact accepted correct option.
- Browser outcomes retain safe, stable titles and the reconstruction method above. Final report/log/issues use the actual final counts. The implementation agent became unavailable during follow-up; the parent completed remaining patches/tests under the workflow fallback, without changing the approved scope.

## Exact implementation revisions

The Story commit binds these revisions to the tests and approved specification. The frozen block SHA-256 is independently checked against its approval fingerprint. Any later code change requires affected checks/review; catalogue consistency alone is not editorial certification.

| File | SHA-256 |
| --- | --- |
| `backend/tests/test_quiz_sessions.py` | `f5c5c9b63f29f1273ef4c450611462f985a8f17d3d96b81454b6ee52b1edca7d` |
| `frontend/tests/quiz.spec.ts` | `c320ffc703297cda41cf472c1a68f63727c9d370ccaf53f09d171d48f6793609` |
| `scripts/export_contracts.py` | `f9177d5cb1dddccd10f59c6e4a3e01cf2c70da7096f024a46ec78b6702a7e058` |
| `backend/app/contracts.py` | `2c30500183c86c514840c1016a6ba462f915d9429f6b6ac200fda87a439adfc1` |
| `backend/app/sessions.py` | `73750a38235100ea722dd5db6189dbbb39726ba97c167fff2321406163f5aa90` |
| `backend/app/main.py` | `ecd5acb0dbd2eb264864700bb52e6debabb5f46c0624c27253327b75e115c4e9` |
| `backend/app/quiz_assets.py` | `a049a3ddfb761927c011c95cae8e950cf99e15f28c520c10409beecc6a5421af` |
| `backend/app/quiz_validation.py` | `5644a9379fff0f24b59fe36caaa831f488529e61decd90fad7bad0d7ed0b8d4f` |
| `frontend/src/study/useStudySession.ts` | `20dd06fa0868023282dc36bcef0151dae95b27c6d1a6acf0c17e1280641b9069` |
| `frontend/src/components/Quiz.tsx` | `0f82d5f321545e0655f20428d81ba23dbc8a4b4c665a49b6a2edb494946b9135` |
| `frontend/src/App.tsx` | `426eae28ff6bdd6aa245da15a4f5ff22a3060f74c67bb5d02ab36b5096c168ca` |
| `frontend/src/App.css` | `e58e979a684dc41337734a0e266c73840096506a00eb3757e74581cd7242c8c1` |
| `frontend/src/api/client.ts` | `8e049fe801468233e656eb3257f9d7245396a914898fca0e40b4a27096b3e417` |
| `frontend/src/api/schema.json` | `c08f38cf4d7723de62f5fffec81659d65d20121c3f9ade3dc1ae68dc9b30ad43` |
| `frontend/src/api/types.ts` | `358d43b9d92483c064c6b550176734f292425721b05b49fdef4c8595bb8891f7` |
| `.dockerignore` | `68cb027833508549a20c62ea92b4b467d42bd54e530feeb8311851f9b91d753b` |
| `Dockerfile` | `f05fe4e136df123523ab349e29fe5f7ddb700e677893d4c26c68770f44c4a65e` |
| `deployment/context-files.json` | `34d4d53f610ad0ee87ed82658f0d9cb73cd222db443a6bb89500de50204b5cb5` |
| `scripts/smoke_sessions.py` | `dad83e75859908dde0ba185847f8d82abf47f832ed5bf7c6eb4866625dbc3a5b` |
| `scripts/smoke_containers.py` | `d519e266240e627077c106d03fc413198656e51d5b6f11a3f46729b73bd3c3d7` |

## Remaining acceptance

Aggregate manual Epic 2 review, native Windows and the existing human content/accessibility gaps remain open. The pre-existing file check/open race is already recorded in `deferred-work.md` and the owner's issues list; this Story does not claim to fix it. Formal Story 2.2 sprint status will remain review; spec done means implementation/review completion only. No Story 2.3, live model, billing or paid account work is started here.

## Owner closure — 2026-12-06

Owner-reported manual functional acceptance and requested Epic closure are recorded in [Epic 2 acceptance](epic-2-acceptance-2026-12-06.md). Sprint Epic 2/Stories 2.1–2.3 are done by that decision; earlier pending aggregate wording above is historical. Unreported platform/accessibility/human factual-review evidence remains unverified, not inferred from functional approval.
