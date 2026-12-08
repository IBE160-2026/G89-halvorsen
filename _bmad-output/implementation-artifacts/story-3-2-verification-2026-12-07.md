# Story 3.2 verification — 2026-12-07

Baseline: `6caed173467b412d4af7cb81570d492aae21334c`. Implementation, mandatory three-layer review, session log and evidence form one local Story commit; no push. Full saved-demo acceptance stays with Story 3.3.

## Seven-block traceability

| Acceptance block | Implemented evidence |
|---|---|
| 1 — explicit saved operation | Text-free typed Flashcards POST, owned attempt, repeated-request deduplication, fixed language, strict Story 3.1 acceptance, actual count/notices and independent card recovery. Backend runtime, real four-choice/two-order browser journeys and no-key/dummy-key smoke checks. |
| 2 — recall before answer/source | Conditional answer/source rendering, native Reveal and separate source action, language attributes and inert JSX text. Real traversal asserts every exact front/answer and attached original passage; hostile/axe/keyboard fixtures. |
| 3 — count/navigation/end/restart | Actual bounds including one/reduced sets; Previous/Next show fronts; Finish leads to actual-count completion; same-set restart first front and back-to-last last front. Display identity invalidates captured controls. Quiz locks/results/review position survive repeated card completion/restart. |
| 4 — sources/function return | Existing SourcePanel retains original passages/highlights, multiple references, Escape/Close/back focus. Function return keeps position and hides answer; source close retains back. Concurrent Quiz/card completion retains source modal/focus and current state. |
| 5 — lifecycle/failures | Same session/attempt/set/display and server lease checks, synchronous ending, explicit retry, lost-ack reacquisition, uncertainty reconciliation and callback invalidation. Owned-clock expiry/source-click/wake/reload tests and backend cancelled/late/foreign publication tests. |
| 6 — selected UI/accessibility | Yellow canvas/white card, selected action/focus tokens, mobile centering, inert long text, 320px and enlarged text reflow, answer/card/end focus, source focus restoration, axe and reduced motion. Actual screen-reader/device/browser-zoom gaps remain below. |
| 7 — integrated verification | Both practice orders across nb/en and Brief/Detailed, all ten positions, one/reduced/malformed/zero/unavailable sets, stale/duplicate actions, preserved other-function progress, native/container parity and protected asset/cost boundaries. |

## Mandatory Build review

All three independent layers completed. Each of fifteen findings has an individual verdict in the specification. Fixed stale recovery messages, rejected-attempt policy after wake, missing recovered focus, callback revival across uncertainty, reveal focus, premature Home Continue and source clicks on elapsed leases. Added prompt/Previous oracles, both third-function capacity orders, Quiz locks/results/review retention and enlarged long-text checks. Function-specific status selection keeps the other function's feedback accessible through navigation; no new cross-function status UI was needed. No introduced finding is deferred. Existing shared-reader race remains separately tracked.

Parent read the staged implementation diff and follow-up fixes; matrix audit maps each row to executed tests: explicit/deduplicated real choices; recall/source/focus; bounds/back/end/restart; both orders/concurrent completion/Quiz retention; invalid/lost-ack/recovery; stale controls/cancel/end/wake/expiry/reload. Tests are labelled owned fixtures where synthetic; original semantic support is neither inferred nor rescored.

## First findings and corrections

Early backend checks found schema/inventory inconsistencies and sandbox-denied socket binds. Contracts/inventory were corrected; authorized loopback rerun passed. Visual inspection corrected mobile source-action centering. Parity checks caught stale native CSS and then a mismatched test host/app Origin; native assets were rebuilt and free-port smoke mapping corrected without changing default 8000 behavior. Final review corrections were retested with 20 backend/31 card-browser cases before parent full verification. No acceptance requirement was weakened.

## Environment and limits

macOS 26.6.2 arm64; Python 3.14.7, uv 0.12.15, Node 26.8.2, npm 11.19.1; Chromium from the locked Playwright environment. Controlled Docker uses local desktop-linux/linux/arm64, reviewed exact 54-file context, non-root/read-only container and matching free app/host port. Existing port 8000 service stays untouched. Owned servers/temporary containers are cleaned by the harnesses. Compose lifecycle was not rerun; controlled image/runtime parity is separately verified.

Observed screenshots: desktop front/back, 320px back and 200% enlarged text, with no horizontal overflow. Parent inspected mobile output. Automated keyboard/axe/focus/viewport and enlarged text are not actual screen-reader, physical-device or browser-zoom observations. These, native Windows, human original-PDF factual/support acceptance and observed human journey remain unverified project follow-ups. Story 3.1 approved PDF/cards/snapshot/exclusions and editorial records are unchanged. No learning-gain, mastery, live PDF/provider readiness or full FR-42 completion is claimed.

## Final verification

Parent post-patch full verification: **474 backend cases pass**, **137 built-native Chromium cases pass**, and **31 container card cases pass**. One native case is explicitly skipped because it tests Vite/HMR in external built mode. No failed case remains. Contracts, lint/build, all eight saved variants, native no-key/dummy-key lifecycle/parity smoke and exact 54-file context pass. Controlled container checks verify no-key/dummy-key eight-variant parity, launcher/config/serving boundaries and protected cost state; owned containers/servers are removed. Durable sanitized identities/outcomes are in `story-3-2-test-results.json`.

Final controlled image: `sha256:5bbb8dd98da21301a2b3c2de4b565afc9ca17efa874f0ad895e6c1a2df9d6280`, linux/arm64. Final native/container logs were inspected independently by the parent. Generic frontend schema validation required no handwritten card validator changes; regenerated canonical schema supplies the new contracts. Approved demo assets remain byte-identical to baseline.

## Final revision identities (SHA-256)

| File | SHA-256 |
|---|---|

| `backend/app/contracts.py` | `1bf5e779e438c8a1aefb5dcf48ef98ea0836f35764d07afbf13b899eb4c1216e` |
| `backend/app/sessions.py` | `49c35266ea52088deb4d4a1f5522f781d2b9764a8c5430a2452d862385ab209e` |
| `backend/app/main.py` | `a86b4930ad8e392d3fdcabd1291fd76069e0bca6280152da8019a13e561dbecc` |
| `frontend/src/study/useStudySession.ts` | `4d970fd5dbc72cc39a7c161eb9596cd207c760b067747e962edc780593a1e5fa` |
| `frontend/src/components/Flashcards.tsx` | `f93cbb9e76abf043f55eaafe84ce987a198e9fce7275140f8fa09ad32edb6c32` |
| `frontend/src/App.css` | `b2a620c9adca63f34d42b9b5d9f8a79e21d98107b10b95a8502a3ed9120c8334` |
| `frontend/src/api/schema.json` | `896993eb638ab237b2b09805f9a66d321855cd48466ab34d6de436e9af11d131` |
| `frontend/src/api/types.ts` | `f0c33c99699ef8ce3f5bee46f2baacfd96b813c7341b6775f7ffe920ce3023c9` |
| `deployment/context-files.json` | `35c7f6dc454d109fd07339b0b70a314d517b4167441f59651a832cd69f05f807` |
| `demo/assets/source.pdf` | `5022ba76174adabef1b7dfceaa796f27ff78179231db12ec0e2e29faa0171084` |
| `demo/assets/pages.json` | `4183f358829cf667d9a3598cec01c96fcffac43409b5b4bdd1b320e90586f9aa` |
| `demo/assets/flashcards/nb.json` | `2fbbbda6d654bdf3ddc91a972923f4a6ae494e9168dd1e5f5b0fdd9f9ab90914` |
| `demo/assets/flashcards/en.json` | `a598cf2a81e44516ee4e87b6a8087b1cdf3a611a2f7369aa7147836799a50deb` |

## Owner follow-up — 2026-12-08

Camilla reports completed manual Epic 3 functional review and accepts Flashcards/layout behavior. Sprint Story is done by [dated owner closure](epic-3-acceptance-2026-12-08.md). This supersedes pending aggregate functional acceptance only; unreported factual/platform/accessibility/observed checks remain unverified, and these original results retain their recorded revision scope.
