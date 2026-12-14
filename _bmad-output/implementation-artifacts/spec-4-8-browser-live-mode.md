---
title: 'Explicit local browser live mode'
type: 'feature'
created: '2026-12-14'
status: 'done'
route: 'oneshot'
review_loop_iteration: 0
context: []
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The normal browser starts the saved demonstration, and the existing controlled live runners are tied to one evaluation PDF. The owner wants to upload her own PDF and use Summary, Quiz and Flashcards through the existing UI, using the existing provider integration and durable cost register.

**Approach:** Add explicit native `--live` startup, composed from the existing SessionStore, preflight, transport and Budget. Ordinary startup remains saved and independent of credentials, live authority and accounting. The existing browser capability selects the already implemented own-PDF flow, including permission acknowledgement and explicit Generate actions. No new UI or HTTP contract is needed.

Reuse the reviewed provider facts through hash-bound private references, the same credential identity through metadata only, and exactly the existing ledger. User-initiated browser generations form a new authority scope separate from the eight historical evaluation claims. Preserve USD 0.35/request, USD 1.50 cumulative testing and USD 5 project ceilings; previous charges count, unknown holds block, startup never initializes or resets accounting. The explicit startup may load the credential inside the backend only. No key content is read by implementation tools and no provider call is made in this work.

Fail closed on missing/stale authority, changed evidence/key identity, missing/duplicate ledger, held charges or another owner. Close budget ownership only after session shutdown joins generation work. A safe offline readiness command checks metadata/evidence/accounting without loading a credential or contacting the provider. The saved-only container remains saved-only. Describe the private local setup and short start/use steps in README; do not present local mock tests as live verification or complete Story 4.8.

</frozen-after-approval>

## Implementation Notes

- Routed oneshot: bounded composition of existing backend components, with no new HTTP/UI contract, irreversible migration or live requests. Existing Story 4.8 remains in review; this spec tracks only browser wiring.
- Native live module is lazy-loaded; excluded from the saved-only Docker context. Existing default source identities must be refreshed for main.py changes.

- Implemented native-only `backend/app/live.py` with private hash-bound evidence, credential metadata continuity, sole existing-ledger inventory, macOS guard and an authority validity of at most seven days. Runtime key loading is confined to the backend factory after authority/accounting checks; the agent did not invoke it for the real credential.
- `main.py` adds mutually exclusive `--live` / `--check-live`. Default `SessionStore` stays saved; native live reuses existing UI capability and HTTP routes. Failed startup returns nonzero. Container live combinations are rejected before importing the native-only module.
- Same numeric register and floors are reused, with USD 0.35 reserved per request, USD 1.50 cumulative test ceiling and USD 5 project cap. No ledger initialization/reconciliation/recovery/reset was performed. Historical eight evaluation claims are unchanged; browser generations have separate user-click authority rather than reusing evaluation slots.
- Evidence is checked per generation and again after reservation, immediately before bounded transport. Expiry is reflected in monotonic evidence validity. Cancellation joins shutdown before closing Budget ownership. Duplicate/unreadable accounting inventory, changed evidence/key metadata, unknown holds and another owner fail closed.
- Thirty-six owned offline cases include eight function/language/detail chains, HTTP PDF upload and three explicit generations, idempotent replay, source validation, actual cost settlement/persisted restart, unknown-cost hold, revoked authority during reservation, cancellation and real production loader/adapter availability using only a fake fixture credential.
- README describes default demo and optional owner-machine live startup/use, private prerequisites, caps and verification limits. Saved Docker manifest membership remains 64; only changed main.py/source-manifest identities were refreshed. No frontend source or build changed.

## Review Triage Log

- medium / patch: shutdown cancellation could release accounting early. Reproduced the dependency with delayed owned cleanup; `finish_cleanup` now shields and joins it before closing Budget, with repeated-cancellation regression coverage.
- high / patch: revocation during reservation could pass stale evidence into transport. `CurrentAuthorityAdapter` now checks the same authority and exact owned hold after reserve. Regression changes a referenced fact during reserve and verifies zero sends and full unsent release.
- medium / patch: `os.walk` traversal errors were ignored. Inventory now raises through `onerror`; owned PermissionError coverage blocks admission.
- medium / patch: Uvicorn lifespan failure could return CLI success. `main` now checks `server.started`; an owned failed-server test verifies exit 1 and live factory selection, while saved CLI fixtures model successful startup.
- low / patch: README promised macOS-only live mode but code accepted all POSIX. Explicit platform guard now matches scope; Linux identity is rejected in a local regression.
- medium / patch: successful chains bypassed production adapter availability via a test adapter. Added real backend loader + HTTPXAdapter composition using an owned fake .env, with networking denied and no dispatch.
- The context-free reviewer rechecked all six corrections and reported no remaining concrete issues or regressions. No new deferred findings. Only the prescribed blind review layer applied to this oneshot; broader story acceptance is outside this spec.

## Verification

- `--check-live` passed on the prepared private metadata without opening the real credential or making a provider request. Authentication and current remote service availability are not verified.
- `verified_inputs()` passed for the saved delivery's 64 input identities. Full `delivery/check_integrity.py` still fails on the previously documented heading-only HTML-anchor parser; no complete integrity PASS is claimed or new unrelated fix attempted.
- Initial full backend run was affected by socket sandbox restrictions and source hashes being refreshed while it ran. It is superseded by the final run recorded below.
- Final full backend run with loopback permission: 1580 passed, 1 failed, 57 subtests passed (102.16 s). The sole failure is an unchanged helper in `test_preparation_transport.py`: `terminal_http_status` omits `assessing` from its nonterminal phases and can return before `source-ready`. The exact failed test passed alone (0.69 s); no full-suite green result is claimed. This pre-existing helper defect is recorded separately for follow-up.
- Final focused suite (`test_live`, `test_bootstrap`, `test_generation`, `test_preflight`, `test_budget`, `test_delivery_records`): 343 passed, 57 subtests passed (2.04 s). Includes all 36 new live-mode cases. Review corrections were independently rechecked with no remaining findings.
- `git diff --check` passed. The real private ledger and historical call claims were not modified; no new paid API calls, real credential-content reads by agent tools or push. Story 4.8/4.9 remain unfinished.


## Senere manuell brukerutprøving — 14. desember 2026

Eier rapporterer nå ekte live-generering i nettleseren: T1-live-pilot.pdf fungerte
med Norwegian Bokmål (norsk bokmål) og Detailed: Summary, Quiz med 10 spørsmål
og Flashcards med 8 kort. T1.pdf med
English og Brief fungerte med Summary, Quiz med 10 spørsmål og Flashcards med
10 kort. T3.pdf med English og Brief ble avvist med «Own-PDF generation is
unavailable with the current setup or limits»; årsaken er ikke bekreftet.

Dette supplerer implementeringens tidligere lokale tester, men dokumenterer ikke
full faglig kvalitet eller manuell verifikasjon av alle kildehenvisninger. Nye
kostnader, samlet kallantall og transport-/forsøksbinding er ikke kontrollert her.
Se [rapport med avgrensninger](../../evaluation/epic-4/manual-browser-live-2026-12-14.md).
Story 4.8/4.9 og full evaluering er fortsatt ufullført. Ingen nye agentkjørte
API-kall eller kodeendringer er gjort for denne dokumentasjonsoppfølgingen.
