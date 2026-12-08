# Epic 3 — publication security review

Date: 2026-12-08. Owner authorizes fast-forward push to origin/main only after a safe review. No remote image publication, new licence, private-document publication or external processing is authorized.

## Scope and method

Fetched origin/main: `ca1604007279eaa2e4a2122af5acffc6b8b323c4`. Initial local tip: `7a668df75730b3b4626f6ed4e806bf7f56bc3157`. Five unpublished commits, including their intermediate/deleted blob versions, metadata, session logs, docs, generated schemas, assets and CSS design correction were examined. Initial scan covers **78 newly reachable blobs**, **1246 total reachable history blobs**, **37493821 bytes**. The closure commit is rescanned with the same procedure before push; no force push/history rewrite is needed.

- `7a668df75730b3b4626f6ed4e806bf7f56bc3157` — fix: keep flashcard width independent of content
- `07d72b3dd646f23015b5468fe4c7f119ada3bdf2` — Logg: Epic 3 lokal demostart
- `1184e66d893d9824659a8bbdd16404060acc3776` — test: verify complete saved-demo handoff
- `a6d30f6f33ec0ff681202e79a4cf06feee76cbc6` — feat: add flashcard recall and same-set practice
- `6caed173467b412d4af7cb81570d492aae21334c` — feat: prepare reviewed bilingual flashcard sets

## Results

- No real API/provider token, private key, credential-bearing URL, JWT or secret in commit metadata identified. Five new assignment occurrences (one shared synthetic value across README/config blob versions) are explicitly synthetic bootstrap examples; published baseline fixture hits remain unchanged. No credential validation/provider calls were made.
- Nine entropy candidate occurrences / three distinct values are two synthetic build environment assignments and an architecture-document path. None is an unclassified credential. No numerical personal-ID candidate, new email identity or new local-account path was found. Existing ordinary author metadata was already published; no new sensitive personal information was identified.
- Every new historical tree and the published baseline contain only the exact approved demo PDF at demo/assets/source.pdf; SHA-256 `5022ba76174adabef1b7dfceaa796f27ff78179231db12ec0e2e29faa0171084`. No other PDF is permitted. Approved new cards/review records derive only from that source and its fixed exclusions.
- No .env/credential/private-test-PDF/private evidence/cost sidecar/runtime/dependency/build-output path, symlink or submodule was introduced. All 61 initial changed paths were reviewed; the closure changes only status/docs/logs. Ordinary session logs contain project/process/test summaries, not raw private study inputs or user credentials.
- 111 local private/working files were compared by Git blob identity against new history objects, with no matches. This does not claim to detect arbitrary paraphrases; new study text and review references were inspected as approved-source derivatives. Full raw/working scanner records stay in local temporary storage.
- The sole product design adjustment after Story 3.2 is shared Flashcards width:100%, retaining cap/padding/mobile behavior. Current lint/build/contracts, exact context and 51 context cases pass; no package lock or dependency change is introduced.

This is a local pattern/entropy/path/object/history review with manual triage. Gitleaks/TruffleHog are not installed; no execution or absolute detection guarantee is claimed. The final commit receives the same scan plus exact intended-path/metadata and safe-PDF checks. Push only the reviewed HEAD to main, then confirm the server ref. No private working scanner output is committed.
