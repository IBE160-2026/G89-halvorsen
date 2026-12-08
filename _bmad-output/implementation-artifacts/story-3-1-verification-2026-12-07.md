# Story 3.1 verification — 2026-12-07

Implementation handed to parent Build review, uncommitted. Baseline:
`ca1604007279eaa2e4a2122af5acffc6b8b323c4`. One Story commit including session log
follows Build review; no extra commit or push. Existing Summary/Quiz acceptance states
are preserved. No UI, endpoint, session/store, infrastructure or runtime PDF processing
was added. SourceResolver.resolve is reused unchanged.

## Six binding acceptance blocks

| Block | Evidence and result |
| --- | --- |
| 1: source/permission/evidence authority | Existing exact-edition approval retained; `demo/review/permissions.md` extends derived-card/evidence use, owner/access/review/deletion conditions. Pinned PDF/snapshot/exclusions unchanged. Preparation used no provider, token, key, billing or cost access. |
| 2: bilingual reviewed card content | Frozen `flashcard-coverage.md`, then ten distinct nb and ten en fronts/answers; `flashcard-quality.md` reviews all twenty against original PDF and all 22 locations. Same language set for either Summary detail. Nested accepted answer contains its source IDs; original sources stay Norwegian. |
| 3: canonical bounded contracts | Candidate/accepted/catalogue/outcome contracts in sole owner contracts.py, generated JSON Schema/TypeScript. Strict complete shape before filtering, app-owned IDs/counts, no Quiz keys/options or practice state. Markup remains literal text. |
| 4: transactional sources | Existing SourceResolver exact then NFC/whitespace-only original highlighting; whole-card rollback on any bad reference, nonempty subset/count/notices and zero failure. Tests cover exclusions, repeated excerpts, context budget and normalized-notice rollback. No repair/refill/fallback. |
| 5: standalone saved verification | Safe typed outcomes, language-only selection, every-load authentication/revalidation, same-buffer hashes/parse. Independent CLI needs no session/bootstrap/provider/PDF parser. Owned synthetic fixtures never act as final assets. |
| 6: matrix, review and reporting | 80 Flashcards tests plus full regression suite, source-original editorial evidence, immutable denominator ten each. All known test defects corrected/retested. Revisions below; human sign-off remains explicit and separate. |

## Verification results

- `uv run --locked pytest backend/tests`: **452 passed in 5.86s**.
- `uv run --locked python scripts/check_contracts.py`: PASS, canonical schema/types agree.
- `npm --prefix frontend run lint`: PASS.
- `npm --prefix frontend run build`: PASS, 29 modules; unchanged built JS/CSS filenames.
- `uv run --locked python scripts/verify_demo_data.py`: four Summary variants valid.
- `uv run --locked python scripts/verify_quiz_data.py`: two Quiz languages valid.
- `uv run --locked python scripts/verify_flashcard_data.py`: two Flashcards languages valid.
- `uv run --locked python scripts/docker_demo.py verify-context`: exact **53-file** context,
  hashes, exclusions and rejected symlinks PASS. Five new runtime files include three
  assets; total demo asset files now 13. Staged isolated import/loading checks both
  languages with denied network and excludes tests/reviews/logs.

The sandbox initially denied uv's default cache and local socket binds. Checks used
an isolated temporary UV_CACHE_DIR; the complete backend suite passed under approved
escalation allowing existing loopback tests. The first sandbox run's 446 passes,
five PermissionError failures and one IPv6 skip are environment evidence, superseded
by the complete 452-pass run, without changing tests to bypass those checks.

First Flashcards matrix run had two inherited “usable questions” assertion failures;
expectations were corrected to “usable cards”, retested with all 80 passing. Final
shape matrix explicitly tests real Flashcards field/count/text bounds. No production
answer/source defect was found or hidden by a threshold. No card was removed/refilled.

Fresh original PDF text reads used existing local pypdf 7.1.1; source location checks
and editorial judgments remain distinct. Per language correctness **10/10**, supporting
cards **10/10**, same-card joint **10/10**, original locations **11/11**. Each C9 retains
two separate contributing original passages. Full item-level judgments are outside
logs in `demo/review/flashcard-quality.md`.

## Limits and follow-up

Human original-PDF factual/support sign-off is unverified. Manual Epic 3 review follows
all three stories. Story 3.2 owns reveal/source-only-on-back/navigation/resume/restart;
Story 3.3 owns the complete journey. Earlier native Windows, actual accessibility/
zoom/device and human evidence gaps persist. Existing stat/open reader race remains
tracked; these changes reuse its established bounded reader without claiming to fix it.
No new Docker image build/layer/container-host run is claimed by staged context tests;
Docker COPY inputs/imports/loading were checked directly. No learning-gain claim.

## Exact revisions (SHA-256)

| File | SHA-256 |
| --- | --- |
| `demo/assets/source.pdf` | `5022ba76174adabef1b7dfceaa796f27ff78179231db12ec0e2e29faa0171084` |
| `demo/assets/pages.json` | `4183f358829cf667d9a3598cec01c96fcffac43409b5b4bdd1b320e90586f9aa` |
| `demo/assets/flashcards/nb.json` | `2fbbbda6d654bdf3ddc91a972923f4a6ae494e9168dd1e5f5b0fdd9f9ab90914` |
| `demo/assets/flashcards/en.json` | `a598cf2a81e44516ee4e87b6a8087b1cdf3a611a2f7369aa7147836799a50deb` |
| `demo/assets/flashcard-manifest.json` | `ccce91d0478570dcd214b512c8e71855fa21ec8c3d59225a54a35b8be9749a45` |
| `backend/app/contracts.py` | `d1f87b595ed1b24df858c64838f3269d9408181c2f8576f2354073719a87e674` |
| `backend/app/flashcard_validation.py` | `1e3a930e0ef998c745c620074aa9bca5e4685ab33c5c00bc430d8a277f645ed0` |
| `backend/app/summary_validation.py` | `ed91940713c93dfcad14514b492f7a850a319bceff9fd8e36abc631db05f80cb` |
| `backend/app/flashcard_assets.py` | `6d2054d3927cf33a5c4e8faa0ca9bdab1cb0366d09bcc0d508d90b6fe6e2b198` |
| `scripts/export_contracts.py` | `b242dac29fb80d5db77369b0c754a0d07adeb0eb5e04ae451cbb6fa9fb9cb963` |
| `frontend/src/api/schema.json` | `92261cf6ca1526a73f999ba997e2ea59d18ee70d9d24821aa4ac898b5d41b32f` |
| `frontend/src/api/types.ts` | `63b26b542316d85415574d91e2c73e3157ff269d3459990013fb1a4f3e6ec9f1` |
| `deployment/context-files.json` | `9fd75a45a6871b14ce6da778bdf623cdad4db531cc1b242fb9472099fc121058` |

## Build review corrections — 2026-12-07

Review found a missing test oracle: replacing retained answers with a constant could
pass the first matrix. Synthetic answers are now distinct; tests compare exact ordered
front/answer pairs both before and after removal of an earlier card. The unused
candidate-helper `document=` override was removed, so every helper call loads the
pinned document; a tampered snapshot and attempted override are regression-tested.
Flashcard front/answer contracts now export non-whitespace patterns matching backend
rejection, with candidate/accepted schema assertions. Schema/types and affected
packaging/revision hashes above were regenerated. These changes affect no final card,
source, inventory or editorial score. The stale planning issue was closed, current
manual follow-up retained, three README evidence links made usable and session-log
runtime counts corrected to five files total including three assets.

Targeted retest only: both Flashcards test modules plus the exact-context and staged
Flashcards-loading tests **84 passed in 1.06s**; generated-contract consistency and
`git diff --check` pass. The prior full-suite result above is historical; the parent
owns full post-review verification. No wider suite was rerun for these corrections.

## Final parent Build review and verification

All three mandatory layers completed. Eleven findings received individual verdicts in the spec; applicable fixes are complete, with no new deferred issue. Parent inspected the staged diff and follow-up fixes and audited every matrix row against executed tests. Final post-patch suite: **454/454 passed**, no errors/failures/skips; 82 Flashcards cases. Contract drift, lint/build, all eight saved variants and exact 53-file context pass. Sanitized durable per-case outcomes: `story-3-1-test-results.json`. Source assets and resolver remain unchanged. Existing reader/platform/human gaps remain as stated; sprint stays review for aggregate Epic 3 acceptance.

## Owner follow-up — 2026-12-08

Camilla reports completed manual Epic 3 functional review and accepts Flashcards/layout behavior. Sprint Story is done by [dated owner closure](epic-3-acceptance-2026-12-08.md). This supersedes pending aggregate functional acceptance only; unreported factual/platform/accessibility/observed checks remain unverified, and these original results retain their recorded revision scope.
