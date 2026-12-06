# Epic 2 — publication security review

Date: 2026-12-06. Owner authorizes push to origin/main only after a clean review. No new content licence or external model/cost authority is inferred.

## Reviewed scope

Fetched origin/main: `038b6e0023a97ddce7ef4b5f68e2719fef9abf76`. Initial local tip: `29d4be92b993a1b75ae4b8905f8bfe2154d1727e`. Four existing unpublished commits were inspected, including every intermediate tree/new blob, commit metadata and messages. The pending owner-directed design changes and all closure/status/log documents receive incremental scanning before commit. The final committed tip must be rescanned before push; no force push or history rewrite is authorized or needed.

Initial scan: **76 newly reachable blobs**, **834 unique history/current blobs**, **31,033,893 bytes**. This includes session logs and documentation, not only the final code diff. Full commit inventory:

- `29d4be92b993a1b75ae4b8905f8bfe2154d1727e` — feat: add quiz results review and same-set restart
- `f70efc5ab4ccfebc30e5779a540b32ab55db9d53` — feat: add saved quiz practice with confirmed answers
- `a65b7b7e305c5291e6bf541f380cbe3547e4b2d6` — feat: prepare reviewed bilingual quiz sets
- `db2d1d569577ec033c7e78c0654232ab3d909ad0` — Logg: BMAD-hjelp

## Findings

- No real credential/private-key/provider-token/JWT/credential-URL or commit-message secret identified. Three new assignment hits are explicitly synthetic README test-key examples; five baseline hits are previously reviewed fixtures. No key validation/API calls were made.
- No newly introduced email identifiers or Git author/committer identities compared with the published baseline. Existing normal project author metadata, approved PDF authorship and the already published local-account path remain present; no new private personal identifier was found. No author/history rewriting was performed.
- Supplemental checks found no numerical personal-ID candidate. Fifty entropy occurrences/18 distinct tokens were documentation paths/story labels or synthetic examples; none remained unclassified.
- Every historical tree excludes .env/private keys/private originals/runtime state. Twelve path heuristics are three already published `t2-...` review reports repeated across four trees, not private PDFs/extracts. No symlink/submodule or new binary asset was introduced.
- **109 local ignored private/working files** were compared by Git object identity: no match to newly introduced objects. Originals, renders, working PDFs and raw test evidence remain local/ignored. This check does not claim to detect every paraphrase.
- The only PDF is `demo/assets/source.pdf`: **104,514 bytes**, SHA-256 `5022ba76174adabef1b7dfceaa796f27ff78179231db12ec0e2e29faa0171084`, identical to the approved and previously published edition 2. No private test PDF or new PDF metadata is added. Derived Quiz data uses only that approved source under the recorded exclusions.
- Exact context, ignore rules and final path inventory exclude dependency directories, .env, private evidence, browser traces/screenshots and compiled output from the commit. No lock/dependency change is needed.

Checks use local pattern/entropy scans and manual triage, including history. No Gitleaks/TruffleHog execution or absolute guarantee is claimed. Raw/sanitized working scanner records stay in ignored private storage. Publication gate: rescan the final commit/tree and metadata, verify only intended paths, then push the reviewed fast-forward tip and confirm origin/main matches it.
