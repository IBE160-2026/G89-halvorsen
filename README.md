# G89 — Camilla

Gruppeprosjekt i **IBE160 Programmering med KI** ved Høgskolen i Molde, høsten 2026 (15 studiepoeng).

Repoet inneholder gruppens applikasjon og dokumentasjon av utvikling, testing og kvalitetssikring med KI.

## Medlemmer

- Camilla Therese Halvorsen

## AI Study Buddy — saved Summary, Quiz and Flashcards demo

The default native and optional Docker entry provides the English **key-free saved-content demo** with the approved PDF, four Summary variants and Quiz/Flashcards in both study languages. No API key, paid account or cost file is needed; a host key cannot activate live generation.

Story 4.7 also implements an own-PDF browser journey through bounded local preparation and explicitly requested source-checked functions. Its observed integration uses owned fixtures and a mocked provider. Real live evaluation remains incomplete after the Story 4.8 Summary HTTP400 failure; fresh generation requires separate operator composition, verified transfer/context/accounting gates and concrete approval. Default startup remains saved playback.

Use the [local examiner handoff](delivery/README.md) for exact source/configuration identities, all 116 active requirement records, seven canonical acceptance blocks, reflection evidence and remaining owner/actions. Overall readiness remains **blocked-by-missing-evidence**, including native Windows, actual device/screen-reader/observed use, authoritative assignment/rubric/deadline and live quality/effort results. Historical dated records below retain their original scope.

### Examiner journey and acceptance

Follow the locked native setup below, then choose the approved PDF, **Bokmål** or
**English**, **Brief** or **Detailed**, and acknowledge the document. Load Summary
and inspect **View source**. Visit Quiz and Flashcards in either order; each requires
its explicit **Load saved** action. In Quiz select an answer, **Confirm answer**,
inspect feedback/sources, complete the set, then open results, review and
**Restart same Quiz**. For every card recall before **Reveal answer**, inspect its
sources, continue to **Finish cards**, then **Restart the same cards**. Return via
Home/**Continue studying**; cancel New session to keep progress, then confirm
**Start new session** to clear it. Changed language/detail requires a fresh session.

The [dated acceptance record](_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-07.md)
identifies exact delivered assets, revision-bound checks and blocked requirements.
Camilla completed manual Epic 3 functional review on 8 December 2026, including the
Flashcards layout correction; Epic 3 and Stories 3.1–3.3 are closed in BMAD delivery
tracking. Unreported human factual, native Windows, actual device/zoom/screen-reader
and observed UJ-1 checks remain unverified. Functional closure does not certify all
such controls. See the [dated closure and evidence limits](_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

### Reading and ending a temporary session

In the default saved composition, choose the demo PDF, study language and detail explicitly on Home, then acknowledge
the current document selection. **Generate Summary** loads pre-saved material; it
does not extract a PDF or generate new AI text. **Use my own PDF** only explains
the saved-demo limitation and never opens, uploads or reads a device file in this composition. The separately composed [implemented own-PDF journey](#own-pdf-browser-journey-story-47) does read the selected file for bounded local preparation. Fresh processing
requires separately configured live operation, which sends extracted text externally;
sensitive, confidential and non-permitted material must not be used.

Settings lock after admission. Home → **Continue studying** returns to the last visited
learning view, initially Summary, with its reading/question position and saved progress.
It does not request new content. **New session** on Home, Summary, Quiz or Flashcards opens one
confirmation: Cancel/Escape preserves material and restores focus;
**Start new session** immediately clears the tab before requesting local service
cleanup. A fresh start requires fresh choices and acknowledgement even for the same PDF.

Each supported Summary paragraph/list item has **View source**. It opens one white
**Source excerpts** reader with each contributing passage separately labelled by
filename, physical page counted from 1, and original language. Highlights and
surrounding text come exactly from accepted backend segments, including when a
match needed Unicode/whitespace normalization or has no surrounding context.
The Summary language does not translate these original passages. A located excerpt
is material for your review; location does not prove factual or semantic support,
and Summary omission notices remain available.

The desktop sidepanel scrolls independently and becomes a full-width reader on
narrow screens. **Close** or Escape returns focus to the invoking source control
and preserves Summary position/settings/material. Repeated inspection makes no
source-content or generation request. Uncertain connection/wake or lease expiry
withholds the reader; local validation can make Summary available again but never
automatically reopens excerpts. Confirmed ending/restart discards old source pointers.

Study state and the attached original source records exist only in React/process
memory. Tabs own separate handles; reloading or closing restores nothing. Quiet reading
sends a text-free local heartbeat every 60 seconds. The service remains the authority
for the 30-minute lease; uncertain wake/disconnection hides cached material until a
local **Check session** succeeds. An expired/ended session returns to empty Home.
Suspended JavaScript has no guaranteed in-browser erasure deadline; existing server
cleanup is the backstop. Failures never substitute another variant or switch to live
processing. Retry is manual where applicable; unavailable/invalid assets require
checking the local installation.

### Prerequisites and canonical baseline

Run every command below from this repository root (`G89-halvorsen`), not its parent.
Use a native terminal: macOS zsh or Windows PowerShell. Install these public tools
before the first setup:

| Tool | Exact baseline | Canonical record |
| --- | --- | --- |
| Node.js | 26.8.2 | `.node-version`, `frontend/package.json` engines |
| npm | 11.19.1 | `frontend/package.json` packageManager/engines |
| Python | CPython 3.14.7 | `.python-version`, `pyproject.toml` |
| uv | 0.12.15 | `pyproject.toml` required-version |

Check `node --version`, `npm --version`, `uv --version`, and
`uv python find 3.14.7`. If Python is missing, `uv python install 3.14.7` installs
it. macOS's system Python 3.9.6 is **not** this app's interpreter. Obtain Node
from [Node.js](https://nodejs.org/en/download) and uv from its
[official installation guide](https://docs.astral.sh/uv/getting-started/installation/).
The exact npm version can be installed with `npm install --global npm@11.19.1`.
Do not substitute unrelated latest versions or regenerate locks to solve setup errors.

Baseline verified on 1 December 2026 before application consumers were added:
[Node 26 is LTS](https://nodejs.org/en/about/previous-releases),
[Python 3.14 is supported](https://devguide.python.org/versions/), and
[Vite's Node requirement](https://vite.dev/guide/) includes Node 26.
Starter provenance: the official
[`create-vite@9.4.0`](https://www.npmjs.com/package/create-vite/v/9.4.0)
`react-ts` template, scaffolded with:

```text
npm exec --yes --package=create-vite@9.4.0 -- create-vite frontend --template react-ts --no-interactive
```

This is provenance, not a setup command; do not scaffold over the existing frontend.
Its coordinated baseline is React/React DOM 19.3.1, TypeScript 7.0.2,
Vite 8.4.0, React plugin 6.3.0 and Oxlint 1.94.0. Backend runtime pins are
[FastAPI 0.165.0](https://pypi.org/project/fastapi/0.165.0/) and
[Uvicorn 0.55.0](https://pypi.org/project/uvicorn/0.55.0/), both supporting Python
3.14. HTTPX2 2.17.0 is an exact backend runtime pin for the bounded generation
adapter. Test-only tooling is pytest 9.2.0, Playwright 1.65.1 and
axe-core/Playwright 4.14.1. `uv.lock` and `frontend/package-lock.json` are the
canonical resolved dependency records; direct versions are exact pins. npm is
the only frontend package manager. Optional npm install-script notices for
`fsevents` do not require enabling scripts for this baseline; Vite HMR was verified
with the default install policy.

First installation may download public runtimes, dependencies and test browsers.
The initial setup is not promised to work offline. Once installed and built, the
demonstration requires only the single Python process and local browser assets;
it makes no provider, token, billing or budget requests.

### Locked setup and native demonstration

The commands are identical in macOS zsh and Windows PowerShell:

```text
uv sync --locked
npm --prefix frontend ci
npm --prefix frontend run build
uv run --locked python -m backend.app.main
```

Open **http://127.0.0.1:8000** (or `/home`). One FastAPI process serves the built
frontend, assets and `GET /api/health`, which returns only `{"status":"ok"}`.
Node is needed for setup/build/development; it is not a demo runtime service.
Only `/`, `/home` and named built `/assets/` files are served. Missing assets,
unknown UI/API routes and repository/private paths return JSON errors, never a
Home fallback or repository files. API documentation routes are disabled.

Press **Ctrl+C** in the server terminal to shut down. Repeat the final command to
restart; no hidden service or persisted session is needed. The server listens on
IPv4 loopback only and starts no reload supervisor or extra API worker.

### Optional Docker demonstration

Native startup above remains independent of Docker. The optional image packages the
same eight approved variants (four Summaries, two Quizzes and two Flashcards sets),
original-source reader, practice functions and temporary sessions. It needs no key or paid account.

The observed container target is **Docker Desktop on macOS Apple arm64**, local
`desktop-linux` Unix socket, building/running **linux/arm64**. Other Docker hosts,
CPUs, Windows Docker and emulated targets remain unverified. Install/start Docker
Desktop and retain the native Python/uv prerequisites for the stdlib build wrapper.
Public base-image/dependency downloads may occur during first setup; this is not an
offline first-install promise. Exact official image manifest digests, platform
records and observed tool versions are in
[`deployment/container-baseline.json`](deployment/container-baseline.json).

From a clean checkout at the repository root:

```text
uv run --locked python scripts/docker_demo.py verify-context
uv run --locked python scripts/docker_demo.py build
uv run --locked python scripts/docker_demo.py up
```

Open **http://127.0.0.1:8000**. Stop/remove the optional service with:

```text
uv run --locked python scripts/docker_demo.py down
```

After `down`, repeat `up` for a fresh process/session. `up` waits for bounded
health readiness, then reads each index/asset body once and checks its declared
length, media type and exact built bytes against the running image. It needs no
native `frontend/dist`. Only complete local delivery prints the URL; a truncated,
missing or unexpected response returns a generic nonzero result with a stop
instruction. Asset bodies are never retried. This startup preflight is separate
from the full browser journey. `logs` shows the content-free local startup diagnostic. Stop a native server before `up`; both deliveries intentionally use
host loopback port 8000. The wrapper uses a disposable credential/proxy-free Docker client configuration
and minimal environment, retaining only the verified local context endpoint and
installed Buildx/Compose plugins. It pins the owned Compose project explicitly.
Host registry authentication, proxy configuration and secret variables are never
forwarded; global Docker settings are unchanged. Owned cleanup checks the local
endpoint without requiring Buildx. The wrapper refuses Docker/builder environment overrides,
remote endpoints, alternate builders and an unavailable/unsupported local engine.
No image push, registry publication or remote build is performed.

`deployment/context-files.json` owns exact file paths and SHA-256 hashes. Every
build first stages those reviewed bytes into a disposable directory, rejects
missing/changed inputs and symlink paths, proves exact staged hashes/file set, and
runs synthetic private-file/symlink exclusion checks. Only that directory reaches
the local builder. `.dockerignore` independently defaults to deny, and the
Dockerfile uses narrow copies. Do not use `docker build .` or a workspace-root build
context. After intentional source changes, review the exact manifest paths and
refresh affected SHA-256 records before rebuilding; never add private inputs or
recursive directory/glob entries to the manifest.

The pinned Node/npm stage builds the UI; the pinned Python/uv stage installs only
locked production dependencies. The final image contains Python, the built UI,
backend application and exactly thirteen approved asset files (PDF, page snapshot, three manifests and eight variants). Node, uv, parsers,
provider SDKs, tests, planning/logs, private PDFs/extracts, `.env`, `.git`, caches and
the entire `.local` cost directory/sidecars are excluded from application delivery.
Base operating-system files and Python standard tooling remain in the official
Python image.

One process runs as fixed UID/GID `10001:10001`, under Docker init with exec-form
startup, a read-only root, dropped capabilities, no new privileges and bounded
16 MiB `/tmp` tmpfs. There are no host study/cost mounts or persistent volumes.
Sessions and accepted working material stay in process memory; the app currently
creates no scratch study copies. Ending/expiry invalidates the existing authority;
stop/kill/restart/recreation restores no session. Shared approved demo assets and
device originals are preserved. Cost files are never initialized, mounted or reset.
Future separately authorized live operation must preserve a project cost-directory
mount and a single live API owner; that later path is not implemented here.

The container-only launcher denies new ordinary Python outbound socket/DNS
operations before importing the app, permits buffered replies on connected TCP
sockets and then calls the same server. This process-level
boundary protects the trusted saved application; it is not an arbitrary-code or
native-extension sandbox. The internal service bind is `0.0.0.0:8000`; the browser
Origin allowlist remains exactly `http://127.0.0.1:8000`, and host publication is
explicitly loopback-only. Never expose the demo on a public interface.

Native/container comparison checks require the native installation and built UI
on the host, because the suite launches both deliveries. From a clean checkout,
prepare that comparison first (stop any manual demo):

```text
uv sync --locked
npm --prefix frontend ci
npm --prefix frontend run build
uv run --locked python scripts/smoke_containers.py
```

If port 8000 belongs to another session, preserve it and run
`uv run --locked python scripts/smoke_containers.py --isolated-port` for owned-free-port
native/container parity, safety and asset checks. This mode explicitly omits fixed-port
Compose stop/kill/recreation; it does not establish new lifecycle evidence.

The comparison fails early with setup instructions if the host build is missing,
before any Docker action. Docker `build` and `up` themselves still require no host
`frontend/dist`; the image builds and verifies its own UI.

This builds/inspects local stage artifacts, checks the actual runtime filesystem,
process/configuration/mounts/layers, compares all four fixed choices in both Quiz/Flashcards request orders and their sources
through shared native/container assertions, tests no-key/dummy-key behavior and
owned negative asset copies in tmpfs, and measures graceful/forced stop/restart and
recreation. Temporary inspection images stay local. It never imports private inputs.

For the same applicable browser suite against an already running **built** native
or container server, macOS zsh:

```sh
PLAYWRIGHT_EXTERNAL_SERVER=1 npm --prefix frontend run test:e2e
```

PowerShell equivalent for an available native built server:

```powershell
$env:PLAYWRIGHT_EXTERNAL_SERVER = '1'
try { npm --prefix frontend run test:e2e }
finally { Remove-Item Env:PLAYWRIGHT_EXTERNAL_SERVER -ErrorAction SilentlyContinue }
```

For an owned alternate native port, start the built server with `--port 8001` and
set `PLAYWRIGHT_BASE_URL=http://127.0.0.1:8001` together with
`PLAYWRIGHT_EXTERNAL_SERVER=1` for the browser command. On PowerShell set/remove both
environment variables using the same try/finally pattern above. Preserve any existing
service owned by another session. To repeat just the complete eight-cell journey,
append `-- --grep "real cards"` to `npm --prefix frontend run test:e2e`.

This mode starts no Vite/API process and skips only the source-mutating Vite/HMR
case. The default browser command below retains full development/proxy/HMR coverage.
Browser tests include owned route/clock fixtures; they are distinct from actual
container lifecycle and server lease evidence. Native Windows, manual accessibility,
human source-support review and later parser/live-cost proofs remain unverified
until executed. Exact observed delivery results and limitations are recorded in
[`story-1-6-verification-2026-12-04.md`](_bmad-output/implementation-artifacts/story-1-6-verification-2026-12-04.md).

Historical Story 1.6 evidence (4 December 2026): a large-response regression was fixed in the container-only guard:
CPython 3.14 uses `sendmsg` to drain buffered TCP replies. The guard now permits
that operation only without a destination on an already connected INET stream;
new connects, DNS, sendto and addressed/datagram/unconnected sendmsg remain denied.
That native and rebuilt-container revision agreed completely (262,579 bytes and
SHA-256), including Connection: close and range checks. Regression tests force
real buffered delivery of 8 MiB; no compression, static-file chunk size, serving
middleware, dependencies or Docker security settings were changed to hide it.
The verification report preserves the initial failures and their confirmed cause.

If Docker setup fails, start the local Desktop engine, unset Docker/builder overrides,
check its linux/arm64 target and public download access, and ensure port 8000 is free.
For a manifest mismatch, review changed approved source/lock bytes before updating
hashes. Do not substitute tags/versions, transfer private context, switch to a remote
builder or add provider credentials as a repair.

### Development in two terminals

From the repository root, terminal 1 (macOS or PowerShell):

```text
uv run --locked python -m backend.app.main --dev
```

Terminal 2:

```text
npm --prefix frontend run dev
```

Open **http://127.0.0.1:5173**. Vite binds only `127.0.0.1:5173`, refuses an
occupied port, and proxies relative `/api` requests to `http://127.0.0.1:8000`.
The backend accepts the explicit Vite origin in development; no broad CORS rule
is installed. Keep these hosts/ports together. The backend starts without a
frontend build in this mode; opening its own `/` without a build returns a local
build instruction. The browser app imports no `.env` files or host environment
values, and uses no external assets/fonts.

Vite applies frontend HMR. After editing Python, use **Ctrl+C** and rerun terminal
1 manually, including on Windows. Never add `--reload` or `--workers` to this
baseline. Stop **both terminals** with Ctrl+C before restarting or switching to
the demonstration command.

### Checks

Run from the repository root on either platform after locked setup and build:

```text
uv run --locked pytest backend/tests
uv run --locked python scripts/check_contracts.py
npm --prefix frontend run lint
npm --prefix frontend run build
uv run --locked python scripts/smoke_bootstrap.py
uv run --locked python scripts/verify_demo_data.py
uv run --locked python scripts/smoke_sessions.py
npm --prefix frontend exec -- playwright install chromium
npm --prefix frontend run test:e2e
```

The browser command owns temporary API/Vite processes on 8000 and 5173; stop
manual servers first. Tests exercise real serving/proxy/HMR, key-free and synthetic
key boundaries, contract rejection/recovery, private/traversal routes, safe JSON
errors, no outbound API connections or cost changes, occupied ports, shutdown and
same-port restart. Browser tests check keyboard order/focus, 320px reflow, enlarged
text, reduced motion and axe accessibility. HMR tests temporarily change and then
restore one heading in `frontend/src/App.tsx`; run them in an otherwise idle checkout.
Screenshots/traces are written under ignored `frontend/test-results/`.

To repeat a synthetic-key **build** check in macOS zsh:

```sh
OPENAI_API_KEY=synthetic-unrelated-provider-key-bootstrap-only VITE_SYNTHETIC_KEY=synthetic-unrelated-provider-key-bootstrap-only npm --prefix frontend run build
uv run --locked python scripts/smoke_bootstrap.py
```

PowerShell equivalent (cleans up the two synthetic variables afterwards):

```powershell
$env:OPENAI_API_KEY = 'synthetic-unrelated-provider-key-bootstrap-only'
$env:VITE_SYNTHETIC_KEY = 'synthetic-unrelated-provider-key-bootstrap-only'
try {
    npm --prefix frontend run build
    uv run --locked python scripts/smoke_bootstrap.py
} finally {
    Remove-Item Env:OPENAI_API_KEY -ErrorAction SilentlyContinue
    Remove-Item Env:VITE_SYNTHETIC_KEY -ErrorAction SilentlyContinue
}
```

Use a fresh terminal for this synthetic exercise; do not overwrite real credential
variables. The application itself never reads provider credentials. Private `.env`
configuration, PDFs, extracted study material, `.local/` runtime data and cost
sidecars are ignored by Git and are outside the server's narrow build routes.
Keep private files out of frontend source; the built browser bundle is public.

### Saved Summary data — Story 1.2 foundation

The Home/settings and Summary journey uses `demo/assets/`, which contains the
exact approved 26-page PDF, an immutable native-text snapshot with explicit source
eligibility/exclusions, a hash-bound manifest and exactly four saved candidates:
`nb|en` × `brief|detailed`. Story 1.2 prepared these assets without a session,
Summary view, source panel, content endpoint or runtime PDF parser. Story 1.3's
service below protects their temporary use; Story 1.4 now connects that service
to Home/settings and the Summary reader. Story 1.5 adds inspection of its accepted
original supporting passages in the source panel.
The PDF is not included in frontend source or the browser build.

Run the independent local verifier after locked setup:

```text
uv run --locked python scripts/verify_demo_data.py
```

It prints exactly four `valid`, `rejected` or `missing` statuses and returns nonzero
if any variant fails. It checks the approved PDF identity, snapshot/variant hashes,
strict complete shape/settings and every contributing physical-page excerpt through
the same reusable pure validator called by the saved adapter. It never substitutes,
repairs or generates content. `valid` means structure/source location; it does not
prove factual correctness. Permissions, the source-first frozen coverage baseline,
and every claim's separate original-PDF review are recorded in
[`demo/review/`](demo/review/quality.md). Those records distinguish Camilla's PDF approval
from the local editorial summary review. Re-review claims/coverage when assets change.

Verification requires no server, provider key, network, paid account or cost file.
Tests repeat it with network denied, no key and an unrelated synthetic key, and check
unchanged cost/assets. A missing/rejected variant never falls back to another setting.
The owned negative/Unicode/hostile fixtures under `backend/tests/fixtures/summary/`
are tests only and cannot certify final demo factual correctness. Broad PDF/private
evidence exclusions remain in place with one exact approved-file exception. The
approval does not authorize public upload, GitHub push or external model processing.

Backend contracts are canonical. JSON Schema and TypeScript are generated from them,
using Pydantic 2.14.4 and pinned `json-schema-to-typescript` 16.0.0 with local references
only. To intentionally update contracts, run these in order, then review the diff:

```text
uv run --locked python scripts/export_contracts.py
npm --prefix frontend run generate:contracts
uv run --locked python scripts/check_contracts.py
```

The check detects schema and generated-type drift without rewriting files. The
Summary reader renders typed content inertly, including literal markup/instructions;
the source reader likewise renders original source segments inertly.
App-owned IDs, filename, choices and source records are created outside candidate text. Original source segments avoid cross-language offsets.

### Temporary saved-Summary session service — Story 1.3

One FastAPI lifespan owns one lock-protected RAM store. It admits at most two
workspaces, including tasks awaiting actual cleanup; it never evicts or queues a
third admission. Each successful admission gets fresh random session and document
instance identities, fixed choices and acknowledgement for that instance. A fresh
request must supply every choice and `acknowledged: true` again. The only accepted
document is the approved `strategisk-ledelse-v2`; filenames and candidate text
cannot establish ownership. The Story 1.4 per-tab browser controller and shared
confirmation UI now call this service through the stateless typed client.

| Operation | Request | Typed outcome |
| --- | --- | --- |
| `POST /api/study/sessions` | `{"documentId":"strategisk-ledelse-v2","language":"en","detail":"brief","acknowledged":true}` | `created`, with caller-held `sessionHandle` and session view; or `rejected` |
| `GET /api/study/session` | `X-Study-Session` header | `active`, with accepted Summary/source/notice bundle and current attempt; or `rejected` |
| `POST /api/study/heartbeat` | Header and `{}` | `renewed` lease; or `rejected` |
| `POST /api/study/summary` | Header and `{}` | `loading` with fresh `attemptId`; or `rejected` |
| `POST /api/study/end` | Header and `{}` | Idempotent `ended` (including unknown/already ended handles) |

Existing-session operations use the explicit `X-Study-Session` capability, never a
cookie, shared browser identity, URL or client-supplied completion payload. There
is no publication endpoint. The backend selects only the fixed saved variant,
authenticates the exact bounded asset bytes and calls `accept_summary` before an
atomic content/source/notice replacement. Invalid material marks that attempt
rejected and preserves earlier accepted material. Older, duplicate, wrong-session,
ended or expired work cannot publish; navigation is absent from relevance rules.
A retry requires a new explicit Summary request. There is no automatic repair,
fallback, repeat, PDF parsing or provider call.

The lease expires **at** 30 minutes after the last server-accepted create/read/
heartbeat/new-attempt contact. Expiry is checked before renewal and publication;
server work never renews it. `lease.remainingMs` is a duration in milliseconds
from the server's monotonic clock at response construction, not an epoch timestamp
or client authority. `heartbeatIntervalMs` is always `60000`. There is no absolute
lifetime cutoff. A 30-second maintenance sweep invalidates expired state; task
completion also wakes cleanup. Owned saved tasks release immediately on cancellation
in normal operation, within the five-second release target and 31-minute orphan
deletion bound. A slot stays occupied until its tasks actually finish. Shutdown
invalidates all sessions, cancels and joins tasks/sweep, and restores nothing on
restart. Ending never deletes shared assets, device originals or cost state.

The stateless typed client in `frontend/src/api/client.ts` has no storage, timer or
controller state. `frontend/src/study/useStudySession.ts` holds each tab's handle
only in memory, sends a text-free heartbeat every 60 seconds and validates an
uncertain wake with a read before reusing content. Confirmed New session clears
identity/content/progress **synchronously before awaiting** the end request, even
if its response is delayed or unreachable. Cancelling confirmation sends nothing;
blur alone does not end a session. Suspended browser JavaScript has no guaranteed
erasure deadline.

All outcomes have bounded canonical schemas. `rejected` uses only safe codes:
`invalid-request`, `unavailable`, `capacity` or `saved-unavailable`. Malformed
body/header validation returns a content-free 422 response; ordinary errors never
echo study content, identities, credentials, validator input or private paths.
Session responses are `Cache-Control: no-store`. Tests deny networking before app
import, compare no-key/dummy-key behavior for accepted/source-rejected/shape-rejected
loads, and verify protected asset/review/cost bytes remain unchanged. Owned clocks
and delayed adapters cover expiry/cancellation without a real 30-minute wait;
`scripts/smoke_sessions.py` checks the actual loopback processes and restart.

Executed evidence and matrix coverage are recorded in
[`story-1-3-verification-2026-12-03.md`](_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md).
Those service checks alone do not establish browser behavior. The current browser
settings/Summary journey and its limits are recorded in
[`story-1-4-verification-2026-12-04.md`](_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md).
Source inspection, its integrated checks and remaining manual accessibility limits
are recorded in
[`story-1-5-verification-2026-12-04.md`](_bmad-output/implementation-artifacts/story-1-5-verification-2026-12-04.md).
Earlier review statuses and outstanding manual/platform/factual criteria remain for
the combined Epic 1 review. Story 1.1 Windows verification, Story 1.2's complete human factual review and final
demo acceptance remain outstanding.

### Local troubleshooting

- **Command not found / wrong version:** install the exact prerequisite above and
  open a new terminal. Use `uv` rather than the macOS system `python3`. npm's strict
  engine check explains a mismatched Node/npm baseline.
- **Locked install fails:** check internet access for public package downloads,
  the recorded runtime versions and that the terminal is at the repository root.
  Run `uv sync --locked` / `npm --prefix frontend ci` again. Do not add provider keys.
- **Frontend build missing:** run `npm --prefix frontend run build`, then restart
  the demonstration. `--dev` intentionally needs no build for API development.
- **Port unavailable:** stop the previous local process with Ctrl+C. For a demo
  only, choose another port with `uv run --locked python -m backend.app.main --port 8001`
  and open its matching loopback URL. Development keeps 8000/5173 for the proxy.
- **Local API unavailable:** inspect the backend terminal, verify the command and
  local URL, and use **Check connection**. Provider setup or retry cannot fix a
  stopped local backend. Diagnostics do not dump environment variables.

### Manual Home review on macOS — pending

After starting the native demo, open `http://127.0.0.1:8000/` in a local browser.
Keep the server terminal running; Ctrl+C stops it. This review remains pending
until a person performs it and records the observed results.

1. At 100% zoom, inspect a desktop window around 1280–1440 pixels wide. Check
   the original logo, grey Home canvas, typography, white card and saved-demo label.
   Home must initially be active; Summary is unavailable until accepted material
   exists; Quiz and Flashcards then offer explicit saved-material requests. Check the labelled demo PDF,
   language/detail choices, acknowledgement and saved/live-use explanation.
2. Use Chrome's responsive device toolbar, or equivalent browser tools, at
   390px and 320px CSS viewport widths, still at 100% zoom. Check wrapping
   navigation, readable text, visible controls and no horizontal page scrolling.
   Viewport emulation checks layout size; it is not evidence from a physical phone.
3. Reload and use Tab/Shift+Tab: Skip to main content, Home, the startup choices,
   acknowledgement, Generate Summary and Check connection should have a natural
   order and visible focus. Choose a variant and read Summary, return through
   Home/Continue, then check New session: Cancel/Escape preserve material and
   restore focus, while confirmation returns to empty Home. Flashcards and Quiz should open their explicit saved requests. Check that local status reports a running API.
4. Return to a desktop window and test actual browser zoom at 200%. Inspect
   readability, reflow and all active controls. Separately check labels, reading
   order and live health announcements with VoiceOver. Automated axe and enlarged
   text checks do not establish these manual results.
5. Record date, browser/version, viewport/zoom, observations and any screenshots
   or defects. Visual approval alone does not establish Windows or full story acceptance.

### Windows verification plan — not yet executed

Use a real Windows installation on a machine or Windows VM, with the exact
prerequisites above. WSL/Linux and macOS runs do not establish Windows evidence.
Use this implementation's source and both lock files, recording the tested
revision (and any uncommitted differences or a source archive hash). The current
implementation must be transferred before testing; a checkout of an older shared
revision is not this increment. Do not copy `.venv`, `node_modules`, private
configuration, PDFs or `.local` data between hosts.

1. In PowerShell at the project root, record Windows edition/build/architecture,
   `node --version`, `npm --version`, `uv --version` and
   `uv run --locked python --version`. Run the locked setup/build/demo commands
   above without provider credentials or a cost file.
2. In another PowerShell terminal, run
   `(Invoke-WebRequest http://127.0.0.1:8000/api/health).Content` and verify
   `{"status":"ok"}`. Open Home in a Windows browser and check desktop/320px,
   navigation, keyboard/focus and actual zoom; record browser version and results.
3. Stop the server with Ctrl+C, confirm health is no longer reachable, restart
   with the same command/port and check health/Home again. Confirm there is no
   surviving app-owned process after shutdown.
4. Stop the demo, then follow the two-terminal development instructions with
   manual backend restart and Vite HMR. Verify the local proxy. Stop both manual
   processes before running the documented backend, contract, lint/build, process
   smoke and Chromium checks.
5. Save exact commands, outputs, screenshots and any failures. Until execution,
   report **unverified**; after a failure, report that failure and its environment;
   mark only successfully executed checks as passed. Windows VM evidence applies
   to its recorded Windows/CPU combination. Do not change story 1.1 to done while
   required evidence or review remains outstanding. Bootstrap checks do not verify later study behavior.

### Historical Story 1.1 native evidence and acceptance limits

The following records the 1 December shell increment. It is preserved as historical
evidence; the current settings/reader journey replaces its placeholder card and is
verified separately in the Story 1.4 and Story 1.5 reports linked above.

| Native target | Observed environment | Result |
| --- | --- | --- |
| macOS | 26.6.2 (25G83), Apple arm64; Node 26.8.2, npm 11.19.1, CPython 3.14.7, uv 0.12.15; Playwright Chromium 159.0.8154.6 | PASS: locked installs, lint, TypeScript/build (also with synthetic keys), 34 backend tests, contract check, process/lifecycle smoke and 6 Chromium tests. Desktop, 390px and 320px screenshots visually inspected. |
| Windows | No native Windows host available in this implementation session | **Unverified / blocked.** PowerShell commands and native lifecycle/browser checks must be executed on Windows. |

Home was refined against final DESIGN.md/EXPERIENCE.md and the selected shell on
1 December: **Make studying easier**, approved 56/48/35px heading scale, original
layered illustration details/colours, symmetric center column and vertical centering
when space permits. Six Chromium tests pass, with layout/axe/focus checks at
1440/1280/900/640/390/320px; the complete composition is also tested for vertical
balance at 1440×1200. Small screens use natural vertical scrolling. The white preview card uses one
centered column on every viewport: No document needed today, then Local app status,
then the centered Check connection button. Fresh browser checks verify this order,
text/button centering and no horizontal overflow, including health-error text at
390/320px. The heading, artwork, palette and type remain unchanged. The macOS
process smoke additionally verifies Ctrl+C/SIGINT exits without a cancellation
traceback and the same port can be reused. These checks do not establish Windows,
physical-phone or manual screen-reader evidence.

Camilla approved the revised Home appearance on 1 December 2026 (“Dette ser bra
ut nå”). This records visual design acceptance; it does not establish completion
of the outstanding platform or manual accessibility checks.

Platform verification is limited to the stated automated native checks. Manual
browser zoom and VoiceOver/NVDA checks remain unverified. Story 1.1 is **not accepted
as verified on both native targets** until the required Windows evidence and
remaining manual accessibility checks are recorded. That Story 1.1 shell evidence
does not establish acceptance of saved study content, source checking or later study features.

### Saved Quiz preparation (Story 2.1)

Run the independent local verifier from the repository root:

```sh
uv run --locked python scripts/verify_quiz_data.py
```

Expected output is `nb: valid` and `en: valid`; any unavailable or invalid variant
returns a nonzero exit code. Verification rereads the exact JSON buffers and checks
their consistency with the mutable adjacent Quiz catalogue hashes. This consistency
check does not independently certify editorial review: coordinated candidate/catalogue
changes still require the separate semantic review recorded in `demo/review/`.
The loader separately enforces the independently pinned approved edition 2 PDF and
page snapshot, and revalidates structure and every original physical-page reference
on every load.
No private key, provider/model request, PDF parsing worker, network call, session,
account or cost-file initialization is involved. A key in the environment changes
nothing. The four-status Summary verifier remains separate and unchanged:
`uv run --locked python scripts/verify_demo_data.py`.

`demo/assets/quizzes/nb.json` and `en.json` contain ten ordered reviewed questions
each. Both Summary detail choices reuse the identical matching-language Quiz set.
Quiz v1 freezes option order and zero-based `correctOptionIndex` (0–3); application
code assigns accepted result/question/source identities, filename, settings and real
`actualCount`. It contains no attempt score or history. Backend-owned contracts in
`backend/app/contracts.py` also define the candidate, accepted set, catalogue and
safe typed `accepted`/`unavailable`/`invalid` load outcomes; regenerate frontend
schema/types with the existing documented contract-generation commands.

The complete candidate shape is checked before reference matching: required fields,
strict types, one to ten questions, four nonblank options distinct after NFC and
collapsed-whitespace comparison (serialized text is preserved), key 0–3, prompt
1–1,200 characters, option 1–600, explanation 1–2,400, total study text at most
24,000, one to eight references per question and excerpt at most 4,000. Duplicate
JSON keys reject the reply. Missing/nonstring/oversized excerpt fields are malformed;
an empty or whitespace-only string is an invalid source that removes its entire
question. Any wrong/excluded/nonmatching reference also removes the entire question,
even alongside valid references. Resolution is transactional: discarded questions
leave no sources or normalization notices. A nonempty accepted subset preserves
question/option order and original keys, reports its real count and a truthful
reduced-set notice whenever below the normal ten. Zero usable questions fails.
There is no automatic repair, refill, retry or other-language fallback.

Accepted references retain exact original Norwegian highlight segments using the
same exact-then-NFC/collapsed-whitespace matching as Summary. No fuzzy/case/number/
punctuation changes are allowed. References stay separately inspectable; deduplicated
source records are bounded by 80 and 240,000 total context characters. A reference
batch exceeding the context bound drops its question atomically. Source matching
establishes location only. Text is inert data for later consumers, with no markup
interpretation or content-directed actions. Story 2.2 now consumes this material for
the question/confirmation/feedback loop below. Story 2.3 extends the loop with completed results, immutable review and same-set restart.

The frozen review inventory and full per-question bilingual editorial judgments,
exact candidate/source/schema/validator revisions and correction/retest history are
in [Quiz coverage](demo/review/quiz-coverage.md) and
[Quiz quality](demo/review/quiz-quality.md); use/evidence ownership conditions remain
in [permissions](demo/review/permissions.md). Automated location checks and two Codex
editorial passes are separate from pending human acceptance and the aggregate manual
Epic 2 review. Existing Epic 1 manual/platform evidence gaps remain unchanged.

The optional Docker artifact now includes the Quiz runtime modules, both Quiz assets
and the Quiz component through the same explicit context allowlist. No wider
source/private folder is added. Native startup still requires no Docker.

### Answering saved Quiz questions (Story 2.2)

After Summary is accepted, open **Quiz** in the study menu or **Go to Quiz** below
Summary. Opening the view requests nothing. Select **Load saved Quiz** once to load
the reviewed questions in your fixed study language; Brief/Detailed affects Summary
only. The status says **Loading saved Quiz…**, without claiming live generation.

Choose one of four answer boxes, then select **Confirm answer**. You can edit a draft
choice before confirmation. Correctness, explanation and source controls are withheld
until confirmation; afterward the answer stays locked for this attempt. Feedback is
labelled **Correct** or **Incorrect** in English. An incorrect answer shows the correct
option and the reviewed explanation in the study language. **View source** opens the
existing reader with every contributing original-language passage separately. Close
or Escape returns to the same locked question and restores the source button's focus.

**Next question** becomes available only after confirmation. **Previous question**
reviews earlier questions without changing their locked answers. Progress uses the
actual accepted count, including a smaller valid set with its notice. Visiting
Summary/Home and returning preserves the current question, draft and locked answers;
Home **Continue studying** opens the last learning view. A pending load can finish in
the background without moving you away from the selected view or resetting progress.
At the last confirmed question, feedback remains at N of N with working previous
navigation and an explicit transition to results once every question is confirmed.

Transient failures offer an explicit **Try again** where appropriate. Missing/invalid
installed assets require checking the local installation; repeated loading cannot
repair them. No automatic retry, replacement language, question refill or live fallback
runs. Cancelled New session preserves Quiz/Summary/progress; confirmed ending clears
all of them before backend cleanup. Uncertain wake/connection withholds cached material
until validation, while reload/closing restores no questions or answer history.

The selected pale-blue Quiz canvas, separate rounded native-radio answer boxes,
neutral disabled Confirm, labelled outcomes and visible focus follow the approved
design. At widths through 540px, prompts/options/progress/feedback/actions are centred;
original source prose remains left aligned. Actual keyboard, zoom, assistive-technology
and device observations remain part of the aggregate manual Epic 2 review. Automated
checks and viewport emulation do not supply those human results.


### Quiz results, review and restart (Story 2.3)

Final feedback remains available before you explicitly open results. Results show
correct answers out of the actual accepted total and the percentage rounded to the
nearest whole percent (`Math.round(100 * correct / total)`). Exact counts and answer
comparisons remain unchanged. Only confirmed answers count; incomplete or empty
sets produce no score. The wrong-question list contains only actual mistakes.

Review shows your locked selection, the correct option, explanation and original
source passages. Reviewing, opening sources or visiting Summary/Home never edits
the result. Continue studying restores the active result/review position.

Explicit restart clears this Quiz attempt's answers/result and begins at question
one with a fresh practice identity. It reuses the same ordered questions and sources
without content requests, reordering or refill, preserving Summary, fixed settings
and PDF session. Old attempts are not retained as history. New session still clears
the entire study session; Cancel preserves it. Existing uncertainty/expiry/reload
rules apply to results and restarted practice too.

Scores measure agreement with the accepted answer keys; they do not certify factual
support or learning gain. Camilla has completed her manual functional review and requested
Epic 2 closure; see the [dated acceptance and evidence limits](_bmad-output/implementation-artifacts/epic-2-acceptance-2026-12-06.md). Unreported platform, accessibility and human factual-review checks remain unverified.

Saved Flashcards data can be checked independently of a running app or study session:

```sh
uv run --locked python scripts/verify_flashcard_data.py
```

Expected output is `nb: valid` and `en: valid` (nonzero exit for missing/invalid
material). The two reviewed ten-card sets use the approved edition 2 PDF and original
Norwegian sources. Language selects the set; Summary Brief/Detailed has no effect.
The verifier checks whole structure and original source locations on every load,
with safe status-only output and no provider/key/cost access or automatic fallback.
Source location matching does not certify answer correctness. Frozen coverage,
per-card editorial judgments, permissions and remaining human review limits are in
[frozen coverage](demo/review/flashcard-coverage.md),
[per-card quality review](demo/review/flashcard-quality.md) and
[permissions](demo/review/permissions.md).
Flashcard reveal/navigation/resumption/restart is available as described below.

### Practising saved Flashcards (Story 3.2)

Open **Flashcards** during an active session and select **Load saved Flashcards**.
Navigation requests no material. The fixed study language chooses the reviewed set;
Summary detail does not change it, and Quiz is not required. Loading reports only
saved material. No PDF parsing, provider/model operation or cost-file initialization runs.

Read one front, think of your answer, then use **Reveal answer**. The answer and
**View source** exist only on the back. Each source panel shows the original
contributing passages. **Close** or Escape keeps the back and returns focus to its
source button. **Previous card** and **Next card** use the actual count and show a
front. Leaving for Summary, Quiz or Home and returning keeps your card position
and shows the front. Home **Continue studying** returns to the last learning function.

After the final card, **Finish cards** opens the end surface with the actual total.
**Restart the same cards** returns to the first front of the identical ordered set;
**Back to last card** returns to the final front. These actions request no content
and preserve Summary, Quiz drafts/confirmations/results and session settings.
There is no grading, mastery tracking or learning-gain claim for cards.

Failed work offers appropriate explicit recovery without automatic retry/refill or
language fallback. Cancelled **New session** preserves practice; confirmed ending
clears the session synchronously. Wake checks, the renewable server lease and
reload/close rules apply to cards too. Native and optional container checks use
the same eight saved variants (four Summaries, two Quizzes, two card sets).
Story 3.1 factual/source review remains separate from runtime/browser checks;
full observed journey and platform acceptance remains Story 3.3 work.

### Internal bounded PDF extraction (Story 4.1)

Run the fixed synthetic mechanical check with `uv run --locked python scripts/verify_pdf_extraction.py`.
It registers an internal preparation with the existing session authority, creates its own test PDF,
and verifies plain text/Unicode/whitespace plus an empty physical page through a fresh isolated
Python child. It accepts no private path arguments, exposes no uploader or new student action,
and performs no provider/model request or SourceReady/retained-source acceptance.

Application pins are [pypdf 7.3.1](https://pypi.org/project/pypdf/7.3.1/) and
[psutil 7.2.2](https://pypi.org/project/psutil/7.2.2/), verified with the unchanged Python 3.14.7 baseline.
The independent inclusive limits are 10 MiB input, 50 physical pages (including empty slots),
1,000,000 original Unicode code points (including whitespace), 2 MiB received UTF-8 JSON,
and 30 seconds from worker launch through result receipt. Live identity-aware RSS is sampled
every 250 ms and stops at an observed 256 MiB; this is a soft watchdog and can overshoot.
Malformed/incomplete/oversized results are discarded whole. Parser diagnostics are discarded,
and failures expose allowlisted codes. The child has a minimal environment and its own outbound
operation denial, independently of the saved-container parent boundary.

Registration reserves the same authority-owned heavy slot through copy, child/pipe release and
owned scratch deletion; future upload/live-generation integration must consume this reservation.
Unused registration expires after its separate 30-second admission clock. At most two workspaces,
including pending cleanup, remain admitted. Session controls stay outside that reservation.
Saved playback retains its existing behavior; new saved attempts reject while extraction owns the slot.
Cleanup failure retains capacity and retries on maintenance. Startup scavenging only removes app-owned
job directories with a verified dead/replaced owner identity; payload deletion precedes marker deletion,
and transient orphan deletion failures retry. Originals, demo and cost files are preserved.

The server explicitly uses Uvicorn's asyncio loop, one worker and no reload. Native macOS checks
include the real 30-second worker lifetime and maintenance scheduling, parent loss, forced stop,
reaping, live RSS, scratch release and responsive controls. Focused rebuilt linux/arm64 container checks pass for non-root extraction, signal forwarding/reaping,
and forced-restart tmpfs deletion. Reproduce them after the allowlisted local build with
`uv run --locked python scripts/verify_pdf_container.py` (local image tag `ai-study-buddy-demo:story-4.1`).
Native Windows Proactor execution remains unverified. Existing container limits establish neither
a hard child RSS ceiling nor native parity. Story acceptance remains open;
see [dated extraction evidence](_bmad-output/implementation-artifacts/story-4-1-verification-2026-12-09.md).

### Internal own-PDF transport (Story 4.2)

The saved demonstration stays unchanged. The local internal protocol is available
for owned synthetic fixtures without browser integration or provider access:

1. `POST /api/study/preparations` with bounded JSON
   `{ "sourceSha256": "<64 lowercase hex>", "language": "nb", "detail": "brief", "acknowledged": true }`.
   Use `en`/`detailed` when needed. Omit `X-Study-Session` for a new workspace;
   provide the returned handle only for an explicit same-source/settings retry.
2. `PUT /api/study/preparations/{attemptId}/pdf` with the raw PDF body and
   `X-Study-Session`. No multipart, filename or client path is accepted.
3. `GET /api/study/preparations/{attemptId}` reads safe phase/byte/page metadata.
   `POST /api/study/preparations/{attemptId}/cancel` with `{}` cancels this attempt;
   the existing `POST /api/study/end` with `{}` ends the workspace.

Registration reserves the shared slot before receipt. Its 30-second upload clock
includes the gap before the body; actual bytes have an inclusive 10 MiB bound,
with a separate 8192-byte/64-header metadata bound. The SHA-256 binds the complete
body to the frozen source; it grants no permission. A complete body immediately
passes the same owned scratch copy and reservation to the parent extraction task,
whose extraction and source assessment share a separate 30-second clock. Completed request teardown leaves
that parent task running. The private bounded candidate is cleared by cancellation,
ending or expiry. Story 4.3 extends this to an atomic internal SourceReady snapshot; polling exposes no text or AI continuation.
Another source/settings or a successfully completed document requires New session.

Run the fixed synthetic real-HTTP probe with:

```sh
uv run --locked python scripts/verify_pdf_upload.py
```

It uses an ephemeral loopback port, chunked receipt, short generated text, direct images and empty physical slots;
local sandbox socket permission may be needed. It proves transport/extraction
mechanics, not document suitability or learning quality. Native Windows behavior
and owner manual Epic review remain separate evidence requirements.

After a controlled local build tagged `ai-study-buddy-demo:story-4.3`, run
`uv run --locked python scripts/verify_pdf_upload_container.py` for the focused
linux/arm64 HTTP/non-root/tmpfs/shutdown/parent-loss/restart check. It mounts no
project files and uses no provider. The server limits graceful drain to one second
before invalidating and releasing owned work. Verified pending startup orphans
retain workspace/heavy capacity until deletion; they cannot admit another upload.

### Bounded retained source policy (Story 4.3)

Own-PDF preparation now reaches `assessing`, then `source-ready` or a typed stop.
All physical original pages and offsets remain immutable. Only the exact eligible
spans feed citation validation; references cannot cross an excluded gap. NFC and
collapsed whitespace are the only matching relaxations. Saved playback retains its
existing snapshot and exclusion rules. Own sources use an undetermined original
language until evidence establishes one.

The version-2 worker result carries bounded diagnostics from the same plain-text
extraction pass. Direct observed image operators produce a graphical-material
notice on their physical pages. Nested Form image operators are deliberately not
classified: their resource names cannot be resolved against outer page resources.
Non-whitespace C0 controls exclude their exact
line; excessive such diagnostics exclude the whole page. Unlocated evidence of
unsafe text stops preparation. No OCR, alternate extraction, text repair, universal
table/order detector, or claim of complete visual coverage is provided. The absence
of a notice does not prove that a PDF contains no graphics or layout problems.

A source needs useful retained text, with no minimum length. Labels, empty pages
and symbol noise alone are insufficient; short ordinary text and simple meaningful
arithmetic can qualify. The inclusive retained bound is 100,000 Unicode code points,
including whitespace, independently of the original-text and IPC limits. Text is
never truncated to fit. A stop offers concise English recovery on existing surfaces.

Assessment is cooperative within the remaining preparation deadline. The shared
admission remains held until policy, raw-copy cleanup and task release finish.
SourceReady and its safe notices are published together only for the current live
session/attempt/settings. Cancellation, ending and expiry clear them. Neither
receipt, polling nor readiness starts AI work, transfers data or grants spending.

Run `uv run --locked python scripts/verify_source_policy.py` for fixed synthetic
native HTTP evidence. `--approved-demo` checks only the exact already-authorized
demo derivative, without changing demo selection/assets or printing source text.
It establishes a bounded policy outcome, not visual, semantic or learning quality.
Native Windows, wider representative documents and collective owner acceptance
remain open; see the [dated Story 4.3 verification record](_bmad-output/implementation-artifacts/story-4-3-verification-2026-12-09.md).

### Durable accounting for later authorised integration (Story 4.4)

`backend.app.budget` is a separate parent-only numeric service; saved startup,
health, Summary, Quiz and Flashcards do not import it or access accounting storage.
This implementation does not configure a real ledger, account, key, provider limit,
financial interface or paid call. Numeric tests are isolated temporary fixtures.

The canonical future directory is `.local/ai-study-buddy-costs/`, with `budget.json`
containing only version `1`, integer `known` nanodollars and an ordered integer
`held` list. One USD is 1,000,000,000 nanodollars. `usd()` accepts exact decimal
strings/Decimals or integers and rounds any positive fraction upward, independently
of decimal context; binary floats, negatives, nonfinite and unsupported values are
rejected. Integer amounts support at most 332 bits (0 through 2^332−1); held
amounts must be positive, with at most 1,000 entries. Decimal inputs support at most
100 coefficient digits and an exponent from −100 through 100, and their rounded
nanodollar result must fit the same 332-bit limit. Inputs/sidecars must contain no content, filenames, study/session/user/
provider identities, timestamps, fingerprints or credentials. The directory and
all `budget.lock`, `budget.owner` and `budget.next` sidecars stay Git-ignored and
excluded from the exact staged Docker context before transfer.

An operator must independently verify whole-project monetary state before explicit
setup in an owned directory. The Python service accepts
`Budget(directory, initial_known=verified_known, initial_held=verified_holds, verified=True)`
only if no ledger exists; `verified_known` and `verified_holds` are integer amounts,
not account reports or identifiers. Normal `Budget(directory)` never creates a blank
replacement for missing, invalid, unreadable, unwritable or unsupported state.
Do not run setup to recover an existing project or infer zero from missing files.

Keep one live owner of the same persistent **directory**, outside images and the
container writable layer. Future native/container operation must mount that entire
directory, including sidecars; mounting only `budget.json` breaks replacement and
ownership. `Budget` serializes updates, writes/flushes/fsyncs a numeric next file,
atomically replaces the ledger, then fsyncs its directory before returning a
reservation capability. Any uncertainty poisons that owner and prevents permission.
The empty atomic `budget.owner` directory excludes simultaneous host/container
owners even where Docker Desktop advisory locks do not interoperate. Clean close
removes it; a crash intentionally leaves ownership blocked. Neither file age nor an
unlocked native advisory lock proves another kernel's owner stopped.

For recovery, first independently verify **all native and container owners are
stopped**, then call `recover_ownership(directory, verified=True)` if the empty
ownership claim remains. This never edits charges or holds. Reopen and reconcile
whole-project amounts outside the learning UI with
`owner.reconcile(verified_known, verified_holds, verified=True)`; known spending
cannot decrease. Reopening unresolved holds pauses admission. No equal-amount match
restores callback authority. A complete leftover `budget.next` also requires
verified reconciliation covering at least its known spending; corrupt/partial or
unsafe sidecars remain blocked for operator investigation, never automatic deletion
or reset. Preserve the files and verify the project's monetary evidence before any
manual repair. Reconciliation requires stopped/reconciled operations and invalidates
all old callback capabilities.

Later backend integration supplies a verified complete monetary upper bound to
`reserve(full_bound)` before any transfer. Bounds up to US$0.35 reserve that fixed
conditional seed; larger, absent or unsupported bounds stop for review. Known plus
all held plus the seed must fit the unchanged US$5 project allowance. Only owning
backend operations retain transient opaque capabilities; none survive a restart.
`settle(capability, actual, verified=True)` records numeric actual charges regardless
of study success, failure, timeout, stale output or ended session. Unknown `actual=None`
keeps the hold. Matching duplicates are idempotent; mismatched/old capabilities fail.
Verified unused hold is released; an above-reserve charge is recorded truthfully,
retains an unresolved hold and blocks admission pending reconciliation. Spending
above US$5 remains recorded and cannot grant further admission.

This service does not verify full request/context fit, exact usage, trustworthy
account charge metadata, every billed dimension, endpoint availability, or authority
for spending/material transfer. Later integration must independently verify the
8192 output ceiling (including reasoning billing), adopted maximum US$0.30 input /
US$2.50 output per million token bounds, complete charge bounds, and provider-side
US$5 lifetime/no-reset usage cap. No automatic allowance/seed increases or account
counter resets are supported. Fees/taxes are outside the local model/API allowance.
POSIX macOS and mounted Linux container evidence must be measured separately;
Windows ownership/filesystem behavior remains unverified and the service blocks it.
See the [dated Story 4.4 verification record](_bmad-output/implementation-artifacts/story-4-4-verification-2026-12-09.md)
for actual evidence and remaining gates.

### Local complete-request checks (Story 4.5)

`backend.app.preflight` builds immutable request bytes from the current accepted
original-page scope and the existing candidate schemas. Its internal session owner
returns a content-free ticket and a safe local outcome. This creates no reservation,
transfer permission, generated material or browser continuation. Saved study flows
never import the module or initialise accounting. The default server configuration
is disabled and unverified; an environment key cannot change this.

Before any later live integration, the operator must supply separately authorised,
current evidence for the exact service, `google/gemini-3.5-flash-lite`, explicit
`google-vertex/global` endpoint and account/policy/parameter revisions:

- Confirm permitted material use, retention, training/sharing, deletion,
  region/access and payment conditions for that configuration. Keep unsupported
  claims unknown/blocked; local deletion proves no provider deletion.
- Confirm required parameters, fixed routing, no fallback, tools, retries or
  repair/refill, and the actual meaning of `max_tokens=8192` for visible output,
  reasoning, context and billing. Endpoint availability and learning quality
  remain separate verification/evaluation gates.
- Supply a documented verified exact count or conservative complete-protocol
  bound for the exact serialized body and schema hashes, including instructions,
  physical-page/span boundaries, schema/protocol overhead and every reasoning
  dimension. Check separate input/output and combined limits. The independent
  100,000 retained-code-point bound, character ratios and unverified tokenizers
  establish no context fit. Never cut content or call an external token checker.
- Verify all charge semantics and maximum rates (at most US$0.30 input and
  US$2.50 output per million tokens), any reasoning/additional charges and the
  conditional US$0.35 seed. Supply current provider lifetime/no-reset US$5 limit,
  usage/held allowance, settlement-delay facts and local accounting availability.
  Expired observations block; observations never replace atomic admission.

Every numeric rate, additional-charge bound, provider lifetime limit and
provider/local known-and-held observation is mandatory; none defaults to zero or
the adopted ceilings. Evidence records contain immutable confirmed/unknown/blocked
facts and references, revision bindings and an explicit validity deadline. Matching
confirmed operator attestations are trusted inputs to this pure module; it does
not independently verify their truth or consult the service, account or ledger.
Evidence records contain no credentials or private material. Any relevant configuration change first discards owned plans via
`invalidate_study_requests`; the later owner must recheck the exact ticket, accepted
scope/current-upload acknowledgement, body, settings and evidence immediately before
its atomic numeric Story 4.4 reservation and single transfer. Local construction and
checks consume that owner's original single 120-second deadline. No such transfer
or reservation is implemented by preflight. Ending, cancellation, replacement and
expiry release owner-held content; local failure preserves current accepted work.

The `test_preflight*` fixtures are synthetic owned text, arbitrary protocol counts,
policy/account facts and rates. `Outcome.synthetic` identifies their local eligibility.
They establish no real service availability, terms/account verification, context or
cost proof, authority to spend/transfer, or learning-quality result. Real verification,
real transport/account validation, one-shot browser integration, native platform
evidence and the grouped manual Epic 4 review remain required. The offline
backend dispatch/validation/settlement/publication chain is described below.


### One bounded generation attempt (Story 4.6)

`backend.app.generation.Service` connects the session owner, complete-request
preflight, durable numeric budget, one HTTPX2 dispatch and the existing shape/source
validators. Default `SessionStore()` leaves this service absent: saved startup,
health and study remain independent of generation, keys, preflight and cost storage.
No environment key enables live operation. No browser continuation or new UI is
introduced in this increment.

The server-owned SourceReady session read exposes three `generationIntents`.
An explicit existing function POST can supply `{sourceAttemptId, intentId}`;
empty `{}` keeps the saved behavior. Admission binds the current source,
acknowledgement, language/detail and function to a fresh attempt and the existing
shared heavy reservation. The server rotates the next intent. Replaying the last
admitted intent returns its existing attempt identity without another transfer;
a manual retry uses the new intent. Busy does not queue or discard ready/accepted
material. Reading status, heartbeats, source inspection and practice cannot send.

One monotonic 120-second deadline covers admission through atomic publication.
The service rechecks the exact retained body/configuration/evidence after durable
reservation, then dispatches the same bytes once to the fixed verified route.
HTTPX follows no redirects and enables no retries, model/provider fallback, tools,
repair or refill. Raw response JSON has its own inclusive 1 MiB cap; only identity
content encoding is accepted, so compressed response expansion is unavailable.
Only complete strict envelopes and canonical candidates proceed to source checks.
Summary rejects any bad reference; structurally valid cards/Quiz remove whole bad
items and require a nonempty set with actual counts. Observed omission notices and
original-language source segments are attached without factual/quality claims.

Numeric fsync and validation work run outside the session lock and are joined
before local ownership is released. Ending/expiry/configuration invalidation
removes relevance before cancellation and immediately clears pending study results;
cleanup keeps the heavy reservation until local request/task resources close.
Potential billing continues to be uncertain after a local cancellation: this code
promises no provider cancellation, deletion or stopped billing. Documented numeric
`usage.cost` settles even rejected/stale/ended attempts. Unknown usage keeps its
hold; verified unsent work releases zero actual charge. Accounting failures and
above-reservation charges remain held/blocked for safe reconciliation. Numeric
accounting receives no prompt, source, model response or study object.

Offline tests use owned text, isolated numeric directories and exact HTTPX
`MockTransport`, with outbound sockets/DNS denied. Synthetic configuration can
only use this in-process transport. The real adapter path additionally requires
explicit non-synthetic server authority, an injected backend credential and all
current real preflight/account/budget proofs; this work supplies none and performs
no real request or ledger setup. Fixtures establish no actual rates, costs, terms,
context/quality proof or T1–T3 evaluation. Native Windows, separately authorised
provider/account verification, the one-shot browser journey and grouped owner
manual review remain separate evidence obligations.

```text
.venv/bin/python -m pytest backend/tests/test_generation*.py -q
```

### Own-PDF browser journey (Story 4.7)

The existing browser controller now supports registration → one bounded upload →
read-only preparation status → one guarded initial Summary request. Quiz and
Flashcards require their explicit request buttons and reuse the same accepted
snapshot. Source inspection, practice, navigation and same-set restart never
request generation. New session clears browser state before contacting the API;
changing/reselecting a PDF requires fresh acknowledgement. File objects are
released after accepted extraction, terminal failure or ending.

`GET /api/study/capability` is an advisory startup-form contract derived only from
explicit server composition. It grants no transfer permission. The ordinary CLI
and optional Docker remain the saved demo; a host key changes neither capability
nor the mandatory provider/context/policy/cost gates. This work supplies no real
credential, provider/account proofs or spending authority.

The test-only `backend.tests.own_pdf_server` uses owned PDF bytes, real local
preparation, synthetic preflight records, isolated temporary numeric storage and
exact HTTPX MockTransport. Its CLI denies outbound sockets before app import.
It is excluded from delivery inputs. `scripts/verify_own_pdf_container.py` runs
selected built Playwright cases against the reviewed local image, without mounts
or shipping fixture code in a layer. These are local integration/UX checks, not
provider, cost, quality or observed-user proof. See the dated Story 4.7 evidence;
manual Epic review and unavailable platform/device evidence remain open.


Own-PDF browser cases are explicitly selected for the test-only fixture server;
ordinary `npm --prefix frontend run test:e2e` excludes them. With an owned fixture
server already running, use:

```sh
PLAYWRIGHT_EXTERNAL_SERVER=1 PLAYWRIGHT_OWN_PDF_FIXTURE=1 PLAYWRIGHT_BASE_URL=http://127.0.0.1:8017 npm --prefix frontend run test:e2e -- tests/own-pdf.spec.ts
```

The container fixture harness sets this test-selection variable itself. Before
browser cases, it verifies the current exact delivery manifest, compares the
image's runtime sources and frontend bytes with the current native build, and
captures and launches the immutable image ID. A stale tag or mismatched native
build fails visibly; rebuild the reviewed image and native frontend before retry.

### Pilot and original-source review handoff (Story 4.8)

Backend-only credential configuration can be checked locally, without any API
request or server startup:

```sh
.venv/bin/python -m backend.app.main --check-provider-config
```

This explicit command reads `OPENROUTER_API_KEY` from the project-root private
`.env` (mode0600); plain or single/double quoted single-line values are supported.
It prints only a fixed status, never the value. It verifies local configuration,
not provider authentication. `--check-provider-config /path/to/private.env` selects
an explicit file. No shell evaluation, interpolation or environment fallback is
used. Ordinary saved startup does not read `.env`. The backend factory
`provider_config.service_from_env_file()` injects the credential into a disabled
generation Service: it grants no live authority, creates no budget and bypasses
none of the existing proof/permission/cost gates. Agent tests use synthetic files
only. Real account checks and the T1 pilot remain separately gated below.

The [pilot plan](evaluation/epic-4/pilot-plan.md),
[draft original-source protocol](evaluation/epic-4/protocol.md),
[24-case manifest](evaluation/epic-4/cases.json) and
[readiness/evidence register](evaluation/epic-4/readiness.md) prepare the bounded
T1 Bokmål/Brief pilot and later 12 Summary + six Flashcards + six Quiz cases.
The authorised six-page pilot was **attempted and stopped**: Google rejected its
first Summary request with HTTP400 INVALID_ARGUMENT and supplied no charge data.
Quiz/Flashcards were not sent; US$0.35 remains held pending verification. Two of
four provider calls are used, including the earlier account check. See the current
readiness record for the exact failure, unknown cost and further-call constraints.
The protocol remains **blocked/not frozen**. The separately reviewed operator
runner defaults offline; ordinary startup remains the key-free saved demo.

The rationale is to calibrate one bounded session before fixing original-PDF
expectations, item/reference counting and equivalent manual/app timing tasks,
then freeze them before viewing full outputs. Draft five/ten point slots carry no
invented source content. Brief five/Detailed five-plus-three coverage, per-case
9/10-or-all correctness/support/joint, every displayed location and original-PDF
factual review remain binding. Story 4.7 offline evidence is reused without reruns;
fixtures are no substitute for actual UX, source quality, rates or costs.

Documentation completion establishes neither Story completion nor full-evaluation
readiness/final candidate adoption. Actual pilot/calibration/freeze, full matrix
and timing comparison, affected regressions, real platform/accessibility/UJ-1
evidence, grouped owner Epic 4 review and final delivery/coverage review remain.
No preparation savings, learning gains, assignment/deadline verification or final
delivery are claimed. Saved demo permissions and the personal final-PDF approval
requirement remain unchanged.

### Full evaluation preparation (Story 4.9)

The [24-cell local handoff](evaluation/epic-4/full-evaluation.md) and
[versioned result record](evaluation/epic-4/full-evaluation-results.json) prepare
reporting only. All 24 cases remain blocked with null observations/scores/evidence;
36 initial attempts include fresh prerequisite Summaries and have no execution
authority. All seven canonical acceptance blocks remain pending with owners/actions.
Story 4.8 is incomplete after Summary HTTP400 INVALID_ARGUMENT; offline schema
repair has no new provider acceptance. Last reported pilot usage is 2/4 calls,
two remaining, US$0.35 held; actual cost/current allowance are unverified. Pilot
permission never authorizes full evaluation. Original-source permissions/maps,
per-transfer bindings, verified maximum costs and completed pilot/calibration/freeze
remain prerequisites. Static integrity and synthetic regressions prove preparation
only; no live quality, platform, UX, speedup or learning claim is added.
