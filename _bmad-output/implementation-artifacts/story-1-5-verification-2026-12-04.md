# Story 1.5 verification — 4 December 2026

## Implemented scope

Every accepted Summary prose block and list item now has an English **View source**
control. Headings and omission notices remain unchanged. One native modal **Source
excerpts** reader renders the complete associated source set in accepted order,
with separate passage labels, canonical filename, 1-based physical page, original
language label and verbatim React text/mark segments with separate descriptive boundary cues. Empty surrounding context
stays empty. The UI performs no matching, offset conversion, translation, source
fetch, PDF processing or generation. Its note distinguishes location from factual
or semantic support; known Summary omissions remain available.

The sole per-tab controller owns transient source selection. Opening checks the
actual accepted Summary object and explanation membership; selection and closing
also use generation, handle, document instance, attempt, document and result
identity. IDs alone confer no authority. Equivalent validation retains the accepted
object; a changed result supersedes its pointers even if IDs repeat. Old open/close
callbacks cannot revive ended material, alter a newer inspection or steal focus.
A missing current pointer reports safe existing installation recovery while
preserving the active bundle and other valid explanations.

Close/Escape preserves Summary material/settings and the captured window scroll,
returning focus to the actual trigger through guarded animation-frame work.
Native modal semantics and explicit Tab handling contain focus. Only the source reader scrolls while open;
its Close header remains visible at deep scroll. Scroll locking is scoped to the
reader and restores prior root/body styles. Uncertainty immediately clears the
panel; local validation never automatically reopens it. Current-panel Close after
wall-clock lease expiry validates through the existing protocol even before wake
or scheduled expiry callbacks run. Confirmed end/invalid identity clears browser
working state and focuses empty Home. Nothing persists source history.

No backend code, canonical types, approved saved material, shared asset, lock,
provider integration, future practice flow or Docker file changed.

## Final post-review verification

The parent read the unified diff, audited five tasks and all six matrix rows,
inspected the patches, then ran the complete required verification once on the
combined final implementation. All commands exited **0**:

| Final command | Result |
| --- | --- |
| `UV_CACHE_DIR=/private/tmp/ibe160-uv-cache uv run --locked --offline pytest backend/tests/test_summary_validation.py backend/tests/test_demo_data.py` | **96 passed in 0.76s**. |
| `UV_CACHE_DIR=/private/tmp/ibe160-uv-cache uv run --locked --offline python scripts/check_contracts.py` | Backend schema and generated TypeScript agree. |
| `UV_CACHE_DIR=/private/tmp/ibe160-uv-cache uv run --locked --offline python scripts/verify_demo_data.py` | nb-brief, nb-detailed, en-brief and en-detailed: valid. |
| `npm --prefix frontend run lint` | Passed, no diagnostics. |
| `npm --prefix frontend run build` | TypeScript and Vite passed, 28 modules, 96ms Vite build. |
| `PLAYWRIGHT_BROWSERS_PATH=/private/tmp/ibe160-playwright UV_CACHE_DIR=/private/tmp/ibe160-uv-cache UV_OFFLINE=1 npm --prefix frontend run test:e2e` | **58 passed in 35.5s**, no skipped/disabled cases. |
| `git diff --check` | Passed, no output. |

This native browser run used the authorized loopback/Chromium permission and
installed cache. No provider/model/token/billing service, own PDF or paid resource
was used. The backend, approved source assets, canonical contracts, dependencies
and locks are unchanged from the Story 1.4 baseline; valid unchanged native
lifecycle/factual evidence was reused without inventing new manual/Windows PASS.
The 11-finding triage is recorded individually in the spec: ten patch rows are
resolved (one control-count defect was reported twice), one low-risk extra visible
context proposal was rejected, no intent changed and no finding was deferred.
The edge-case reviewer found no unhandled boundary.

The final tests assert a control for **every** accepted explanation, contextual
English accessible names with generated-ID descriptions in the study language,
and each real passage's full filename/page/original-language label, original text
and highlighted array. Separate original-segment wrappers exclude descriptive
boundary cues from exact text comparisons. Hidden English start/end cues are
non-selectable and do not alter stored original segments; marks retain the palette
with bold distinction. Filename language is explicit. Actual wheel and PageDown
advance the panel while the Summary scroll remains fixed. Missing-source errors
clear only when that source-specific status is superseded by a valid inspection.

The boundary cues supplement native markup; they do not establish actual assistive
technology results. The [MDN mark reference](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/mark)
documents its highlighting semantics and lists no corresponding implicit ARIA role.
VoiceOver/NVDA execution remains unverified. The selected panel layout and exact
original passages were retained; no generated explanation copy was added inside it.

The earlier runs below are historical development evidence. The final **58-case**
run above supersedes their counts for completion; the affected review-patch run
also passed **16 cases in 15.6s** before this parent final run.

## Initial executed commands and results

Repository root: `G89-halvorsen`. Native macOS arm64 with the existing pinned Node,
Python, npm and uv tools; installed headless Chromium from Story 1.4. No dependency
or browser download was needed.

| Command | Observed result |
| --- | --- |
| `UV_CACHE_DIR=/private/tmp/ibe160-uv-cache UV_OFFLINE=1 uv run --locked pytest backend/tests/test_summary_validation.py backend/tests/test_demo_data.py` | **96 passed in 0.88s**. Existing source/location/segmentation and demo acceptance retained. |
| `UV_CACHE_DIR=/private/tmp/ibe160-uv-cache UV_OFFLINE=1 uv run --locked python scripts/check_contracts.py` | Backend schema and generated TypeScript agree. |
| `UV_CACHE_DIR=/private/tmp/ibe160-uv-cache UV_OFFLINE=1 uv run --locked python scripts/verify_demo_data.py` | nb-brief, nb-detailed, en-brief, en-detailed: valid. |
| `npm --prefix frontend run lint` | Passed, no diagnostics. |
| `npm --prefix frontend run build` | TypeScript and Vite production build passed; 28 modules. |
| `PLAYWRIGHT_BROWSERS_PATH=/private/tmp/ibe160-playwright UV_CACHE_DIR=/private/tmp/ibe160-uv-cache UV_OFFLINE=1 npm --prefix frontend run test:e2e` | **58 passed in 33.6s**, no skips. Full source/session/shell/proxy/HMR suite. |
| Same browser command with `-- source-panel.spec.ts` | **11 passed in 6.1s** after final explicit close-membership/document guard; all affected source cases rechecked. |
| Same browser command with `-- --grep 'exact multi-page'` | **1 passed in 1.9s**. Strengthened assertion requires a nonzero Summary scroll before repeated source inspection. |
| `git diff --check` | Passed with no output. |

The full suite preceded the final equivalent membership-helper refactor; the
11-case affected run checks the resulting production build. The final single-case
run additionally tightens test evidence rather than changing production behavior.

Initial default-sandbox attempts failed to access uv's default cache/bind loopback
ports; a subsequent attempt without the installed temporary browser path could
start servers but not Chromium. These were infrastructure failures, not passing
browser evidence. Authorized local escalation and existing caches solved them.
The first actual source run rejected an overlong synthetic filename correctly;
the fixture was reduced to the canonical 240-character bound. A development full
run found the global stable gutter shifted unchanged Home centering by 7.5px;
source-only locking fixed it without weakening the original assertion. Visual
inspection also caught the Close header leaving view at very deep panel scroll;
an inner wrapper fixed its sticky boundary and a direct assertion now covers it.
The harmless terminal NO_COLOR/FORCE_COLOR warning remains unrelated to results.

## Canonical acceptance and matrix evidence

| Canonical acceptance block / matrix rows | Executed evidence |
| --- | --- |
| 1 — Current accepted original passages; Open | The four real nb/en × brief/detailed journeys now inspect **every** explanation. Each complete source set, exact concatenated original-segment text, exact highlighted segment array, filename, physical page and original language is compared to the real accepted response. No source/generation request occurs during inspection. |
| 2 — Separate contributions and human review; Contributions | Labelled `sourceSummary()` fixture has three separately inspectable contributions on physical pages 2/7/11, with original NB/EN labels, decomposed Unicode/tab/newline/space segments, a normalized-match label, an excerpt-only record and long hostile original text. The list item resolves only its own page-7 contribution. Exact text/highlight assertions prove no merging, inferred context or frontend normalization. Known omission notices and location-versus-support note remain. Backend tests remain the actual normalization/location authority. |
| 3 — Preserve reading and caller state; Close/repeat | Repeated button Close/Escape, contained Tab/Shift+Tab, actual invoking first/list trigger focus, panel scroll and wheel, unchanged Summary body/settings and captured window position, unchanged request history. Existing accepted-material/navigation/attempt regressions remain passing. Future Quiz answers/cards remain later-story verification. |
| 4 — Ownership, lease and lifecycle; Ownership/Validity/end | Offline, visibility wake, heartbeat transport failure, equivalent local validation, wall-time-only current-panel Close expiry, full hidden lease expiry, rejected backend-restart identity, ended/restarted sessions reusing IDs, changed accepted result reusing ID, obsolete close versus newer inspection and delayed validation after confirmed ending. All withhold old excerpts, preserve appropriate current material, and avoid extra saved attempts. Existing delayed-admission/read, generation/focus, reload/two-tab and ending regressions pass. |
| 5 — Accessibility and inert rendering; Rendering/access | Native named dialog/English controls, NB/EN blockquote language, visible controls and 44px minimum Close targets, 3px keyboard focus; automated axe checks at desktop/390/320. Long text/filenames reflow without page/panel horizontal overflow; actual font doubling, reduced motion and sticky Close at deepest scroll are asserted. Literal hostile HTML/Markdown/URLs/instructions create no image/link/script/style/iframe, alert, external request or study-text browser console output. |
| 6 — Integrated positive/negative verification; all matrix rows | The above source cases plus existing malformed/missing/wrong-document/variant/attempt/instance/invalid-reference candidate withholding, and unchanged backend wrong-page/nonmatching/normalization/atomic acceptance tests. Synthetic in-memory missing/nonmember pointers produce safe recovery without clearing another valid explanation. Existing cost-file/persistence/credential/session-isolation checks remain passing. Synthetic payloads are browser boundary tests, never final demo assets or human factual review. |

## Visual observations and limits

The implementer inspected generated Chromium screenshots from the actual source
suite at **1440×900**, **390×900** and **320×900**, plus deep-scroll and 320px doubled
text captures. `source-1440.png`, `source-390.png`, `source-320.png`,
`source-long-{width}.png` and `source-enlarged-320.png` are regenerated under
`frontend/test-results/source-panel-inert-hostile-1924b-contrast-and-reduced-motion-chromium/`
when that suite runs (ignored, replaceable test output).

Observed: a white, right-aligned 440px desktop panel overlays the same sage Summary;
390/320 readers fill the viewport; passages have separate labels/dividers and the
correct physical pages; original Unicode spacing/newlines and pale sage highlights
remain readable and left aligned. The second contribution contains just its
highlighted excerpt. The hostile long filename is visibly literal and wraps. At
long-text depth the sticky Close/title remain visible. The 320px font-doubled
capture reflows vertically, including a wrapped title, with Close still available
and no horizontal overflow. Automated Close/Escape and real trigger focus checks
accompany these screenshots; they are not observed human-device use.

WCAG relative-luminance calculation from the applied solid tokens gives normal
ink `#343a40`/white **11.51:1**, muted `#526173`/white **6.33:1**, original highlighted
ink `#343a40`/`#eef5ef` **10.38:1**, source-link `#286441`/white **7.02:1**, and keyboard
focus `#526173`/`#f2f3f5` **5.70:1**. Axe found no violations in the tested source
states. This supports the specific tested contrast states, not universal manual
accessibility certification.

**Still unverified manually:** screen-reader announcements/reading order with
VoiceOver/NVDA, physical keyboard/touch use on real narrow devices, actual browser
zoom (font doubling is an automated reflow probe), Windows and Windows restart,
and human semantic/factual support or whole-PDF coverage. Preserve earlier story
review statuses and valid platform/factual evidence for the later combined Epic 1
review; do not convert these synthetic checks into manual or Windows PASS.
The approved saved-asset permission/review conditions and original/shared files
remain unchanged. Parent audit, required review and final checks are complete;
sprint status is review. The single local story commit includes code/tests/docs/log,
without push. Combined user review of Stories 1.1–1.6 remains later work.
