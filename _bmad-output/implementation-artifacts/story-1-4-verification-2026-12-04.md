# Story 1.4 verification — 4 December 2026

## Implemented scope

The saved-Summary browser journey now uses the Story 1.3 typed service through one
per-tab React controller. Empty Home requires the canonical app-owned demo PDF,
explicit language/detail and fresh document acknowledgement. Active Home locks
settings; Summary renders the accepted blocks, emphasis and notices as literal
React text while keeping the attached source records in RAM for Story 1.5.
Continue preserves reading position; the shared confirmation supports Cancel,
Escape, contained focus and immediate browser clearing before asynchronous end.

Admission is explicit, guarded synchronously and independent of mount effects.
The controller tracks generation, opaque handle, document instance and attempt,
disposes late admissions, and performs at most 20 serialized reads per saved
attempt. Initial Summary navigation is a one-time intent: an explicit Home
navigation during the first read wins over acceptance. Queued focus callbacks
check the current generation, latest focus intent and visible valid destination. Local requests have a 10-second bound; admission has a UI bound but its
late response remains observable so an admitted handle can be ended. Failures
never trigger a new attempt, another variant or live fallback automatically.

The generated backend JSON schema validates successful wire structures before
consumer use; controller checks also require matching identities/settings and
complete source-reference bundles. The backend remains the source/location
acceptance authority. No new backend schema, service, dependency or source-fetch
endpoint was added.

Lease tracking uses the maximum elapsed wall/monotonic duration and anchors the
reported remaining duration to request send time, conservatively excluding the
round trip. A text-free 60-second heartbeat is independent of reading activity.
A local deadline and wake/disconnect checks hide uncertain material until explicit
local validation; confirmed invalidity returns empty Home. Reload restores no
study state. No browser persistence, provider/key/cost request, own-file reading,
source panel, Flashcards, Quiz or Docker work was introduced.

## Final post-review verification

The parent read the complete unified diff, audited all tasks and every matrix row,
inspected the review patches and reused valid initial visual evidence. After those
patches, one complete final verification ran on the actual combined implementation.
Every command below exited **0**:

| Final command | Observed result |
| --- | --- |
| `UV_CACHE_DIR=/private/tmp/ibe160-uv-cache uv run --locked --offline pytest backend/tests` | **180 passed in 2.60s**. |
| `UV_CACHE_DIR=/private/tmp/ibe160-uv-cache uv run --locked --offline python scripts/check_contracts.py` | Backend schema and generated TypeScript agree. |
| `UV_CACHE_DIR=/private/tmp/ibe160-uv-cache uv run --locked --offline python scripts/verify_demo_data.py` | nb-brief, nb-detailed, en-brief and en-detailed: valid. |
| `npm --prefix frontend run lint` | oxlint passed, no warnings. |
| `npm --prefix frontend run build` | TypeScript and Vite passed, 27 modules, 67ms Vite build. |
| `PLAYWRIGHT_BROWSERS_PATH=/private/tmp/ibe160-playwright UV_CACHE_DIR=/private/tmp/ibe160-uv-cache UV_OFFLINE=1 npm --prefix frontend run test:e2e` | **47 passed in 26.3s**, no skipped/disabled cases. Real local API and Vite processes, headless Chromium. |
| `git diff --check` | Passed, no output. |

Browser execution used the approved native loopback/Chromium permission; it did
not call a model/provider/token/billing service. The harmless terminal NO_COLOR /
FORCE_COLOR warning does not affect the test result. Backend code, canonical demo
assets, dependencies and locks are unchanged from the Story 1.3 baseline. Their
existing lifecycle/source evidence was retained, not relabelled as human review.

Three required review layers filed 15 individually triaged findings. Thirteen
patch rows are resolved (the pending-attempt defect was reported twice); the
44px navigation claim was disproved by the existing minimum, and the future-schema
keyword proposal was rejected as low risk for current supported contracts. No
requirement changed, no loopback was necessary and no finding was deferred.

New executed cases prove pending-start attempt retention after disconnect or
visibility wake, pending-read withholding, pre-admission hide/show followed by
quiet heartbeat, automatic invalidity returning focus/scroll to empty Home,
confirmation lifecycle across acceptance/expiry, own constructor/__proto__/
toString/hasOwnProperty JSON rejection, distinct-handle timeout/late-admission
cleanup, unreachable end and heartbeat-transport failure without an offline event.
Reader assertions now directly verify list/notice text and the English label /
selected notice language. The reflow probe asserts actual doubled fixed reading
and heading sizes before checking overflow; actual browser zoom remains unverified.

The earlier 31/3/7 and affected review-patch runs below are historical development
evidence. The final **47-case** run supersedes their counts for completion.

## Initial commands and outcomes

Repository root: `G89-halvorsen`. Installed tools: Node 26.8.2, npm 11.19.1,
Python 3.14.7; macOS 26.6.2 (Darwin 25.6.0, arm64). No dependencies were added.

| Command | Observed result |
| --- | --- |
| `UV_CACHE_DIR=/private/tmp/ibe160-uv-cache uv run --locked pytest backend/tests` | 180 passed in 3.04s. Existing backend/service behavior unchanged. |
| `UV_CACHE_DIR=/private/tmp/ibe160-uv-cache uv run --locked python scripts/check_contracts.py` | Backend schema and generated TypeScript agree. |
| `UV_CACHE_DIR=/private/tmp/ibe160-uv-cache uv run --locked python scripts/verify_demo_data.py` | All nb/en × brief/detailed saved variants valid. |
| `npm --prefix frontend run lint` | Passed with no warnings. |
| `npm --prefix frontend run build` | TypeScript and Vite production build passed. |
| `PLAYWRIGHT_BROWSERS_PATH=/private/tmp/ibe160-playwright UV_CACHE_DIR=/private/tmp/ibe160-uv-cache npm --prefix frontend run test:e2e` | Previous full run: 31 passed in 20.6s after correcting observed scroll-test and dialog focus issues; the subsequent navigation/focus audit patch was checked with the affected-case command below. |
| Same browser command with `-- --grep 'capacity and unavailable\|network retry is manual\|failed validation preserves'` | 3 passed in 4.1s after adding loading/error screenshots, mobile status alignment/axe checks and an explicit failed-validation assertion. |
| Same browser command with `-- --grep 'explicit Home during\|queued focus callbacks\|real approved\|failed validation preserves'` | Post-audit patch: 7 passed in 6.5s, covering delayed first-read Home intent, queued RAF delivery after superseded navigation and ended/new generation, all four real journeys and retained-material revalidation. No unchanged backend rerun. |
| `git diff --check` | Passed. |

The filesystem sandbox cannot bind the local test-server ports, so browser tests
ran with the authorized local execution escalation. The default Playwright cache
was absent; the already installed temporary Chromium cache above was used. The
initial cache/port/browser-launch attempts were infrastructure failures, not
passing browser evidence. No new browser download was needed.

## Acceptance and matrix evidence

| Canonical block / matrix case | Evidence in `frontend/tests` |
| --- | --- |
| Empty startup; document selection and acknowledgement | Incomplete choices keep Generate disabled; changing the document resets acknowledgement; own-file action only explains its limitation and creates no file input or file-content request. |
| Admission/loading | StrictMode/repeated activation yields one create and one attempt. Retry reuses the admitted session; bounded polling stops at 20 reads. Delayed admission after confirmed ending is explicitly disposed. Loading announces only saved loading. |
| Matching accepted reading | Four real local-service journeys exercise nb/brief, nb/detailed, en/brief and en/detailed, fixed document/settings, accepted headings/notices, initial destination focus, Home/Continue without new requests and reading-position restoration. |
| Failure/races | Labelled synthetic missing/rejected, malformed, invalid reference, wrong document/variant/attempt/instance, capacity and network controls withhold complete invalid bundles. Manual retry never substitutes or creates another session. Delayed read/end cannot restore ended material. |
| Retained material/navigation | Failed local validation hides uncertain material, then restores the exact accepted bundle and reading position without a new saved attempt. A genuinely delayed revalidation accepted after Home navigation leaves Home visible; Continue opens the retained Summary. Explicit Home during the first delayed read also wins over initial destination intent. Held actual RAF callbacks delivered after superseding navigation and after ending/starting a new generation cannot change focus or scroll. Null-attempt admission can be validated and manually retried without accepting untracked results. |
| Home and confirmed ending | Locked settings; shared New session from Home/Summary; Cancel and Escape preserve content and restore the actual trigger; explicit Tab wrap contains focus; confirmed end synchronously returns unchecked empty startup even while end is delayed. |
| Lease, reload and isolation | Text-free heartbeat body `{}` after 60 seconds without input; blur alone preserves reading; disconnect/failed validation hides content; confirmed expiry clears; suspended-clock wake validates; a genuinely delayed heartbeat with less remaining duration than the round trip cannot extend local validity. Two real tabs use separate variants and ending one preserves the other; reload restores no settings/material. |
| Safety/layout | Literal hostile HTML/Markdown/URLs/instructions and unbroken long text do not create images/scripts/links or external requests. Real journeys and hostile controls record only loopback traffic. localStorage/sessionStorage/IndexedDB/service workers remain empty; the actual `.local/ai-study-buddy-costs/costs.json` is unchanged/absent. Existing health/proxy/HMR and shell identity checks remain. |

Synthetic boundary fixtures are labelled in
`frontend/tests/fixtures/study/synthetic.ts`; they are not offered as approved
study material. Missing/rejected/configuration controls require checking the
installation and do not offer a misleading repeated-generation recovery button.

## Observed browser, visual and accessibility evidence

Browser automation: Playwright 1.65.1, headless Chromium build 1255 (Google Chrome
for Testing 159.0.8154.6), Desktop Chrome configuration on macOS arm64. Keyboard
input was Playwright-driven Tab, Shift+Tab and Escape; focus destination,
3px visible focus, action focus wrapping and trigger restoration were asserted.
No human keyboard session or screen reader was run.

Automated axe-core/Playwright 4.14.1 checks reported no violations on startup,
real accepted Summary, hostile/long Summary, dialog and loading/capacity states.
The tests check 320px reflow, additional 390px and desktop widths, doubled root
text plus explicitly doubled reading/heading sizes, reduced motion, centered short mobile statuses and left-aligned
17px/1.8 Summary prose/notices. Axe contrast checks cover rendered text/control
states; the 3px focus indicator and control boundaries use the existing dark
slate on the light surfaces. This is targeted implementation evidence, not a
full accessibility certification.

Generated screenshots live under ignored `frontend/test-results/` and can be
regenerated by the full browser command. The implementation agent directly
inspected the rendered PNGs for:

- 390px empty Home: logo/cloud, stacked labelled native choices, readable form,
  temporary/live-use information and centered health treatment.
- 320px active Home: wrapped canonical filename, locked settings, full-width
  green Continue and neutral New session actions; no horizontal overflow.
- Real English Brief desktop Summary: green canvas, white reading card,
  left-aligned headings/list/controlled emphasis and attached notices.
- 390px confirmation over hostile/long Summary: contained readable dialog,
  stacked actions and inert literal markup behind it.
- 390px saved-loading and 320px capacity status: honest centered short status
  treatment, usable recovery action and no clipping of the page/card.

The automated screenshot set also includes startup 1440/1280/900/640/390/320px,
active Home and long Summary/dialog at 1440/390/320px, all four real variants,
and saved-loading/capacity at 1440/390/320px. A full-page dialog screenshot shows
the backdrop only over the current viewport; that is native dialog viewport
behavior, not an unblocked in-viewport background.

## Remaining limits

Human Windows/native startup and manual accessibility evidence from Story 1.1
remain unverified. VoiceOver/NVDA/other assistive-technology use, actual browser
zoom UI, touch devices, additional browsers, an observed user study and a full
product accessibility audit were not performed. Doubled root text is an
automated reflow check, not a claim of actual browser zoom testing.

Story 1.2's full human factual/source-support review remains unverified; structural
asset/source-location checks and the four real browser journeys do not replace
it. Story 1.3 remains in review. This checkpoint intentionally preserves source
records for Story 1.5 without presenting a nonworking source button. The
unchanged native server lifecycle evidence was reused; no serving behavior was
changed. Parent audit and final verification are complete; sprint status is review. The single
local story commit includes code/tests/docs/log. No push or Story 1.5 work is part
of this delivery.

The runtime schema helper supports the constraints currently emitted by the
canonical generator; it is not a general-purpose JSON Schema implementation.
A future contract introducing new validation keywords requires coordinated
validator review. This is not a failed current-contract check or deferred defect.
