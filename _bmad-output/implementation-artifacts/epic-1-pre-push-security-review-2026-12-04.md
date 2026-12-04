# Epic 1 — pre-push security and publication review

Date: 4 December 2026. Decision: **no detected credential/private-original leak in the reviewed range; publication remains on hold for the owner's explicit security/publication approval. Nothing has been pushed.** Final functional acceptance of the work performed is recorded separately in the [combined Epic 1 review](epic-1-review-2026-12-04.md). Formal sprint states and unverified criteria are unchanged; Epic 2 implementation is reserved for a new chat.

## Exact scope

- Local tracking baseline `origin/main`: `9622cb8d82ed09e29d8d427b4eca3010d7b1401d`.
- Frozen review tip: `d51339d7ed87469b8ea872227531b2787b7bf197`.
- Exactly **30 unpublished commits**, **108 net changed paths**, **197 newly reachable blob objects**. Every intermediate commit tree, new blob version and commit message was checked, including content no longer present at the tip; this was not only a final diff scan.
- The full tip tree was also scanned: **799 paths**, **783 distinct blobs**. Combined history/tip scan: **872 distinct blobs / 31,296,650 bytes**. Existing baseline content included in this supplementary scan is distinguished from newly introduced content.
- Local destination is HTTPS `github.com/IBE160-2026/G89-halvorsen.git`, with no embedded password/token in the remote URL. Repository visibility and current server-side branch state were not queried; the range is based on the local tracking ref. No fetch, push, registry upload, provider/model/key-validation API or paid resource was used.
- This review adds documentation/log commits after the frozen 30. Those are not silently counted as part of the original 30; they receive a final incremental content/metadata scan before handoff. Push approval must concern the final reviewed tip, not an assumed fixed commit count.

## Executed checks and findings

| Area | Result | Evidence / limit |
| --- | --- | --- |
| Credential patterns | No real credential identified. | Local offline patterns cover private-key headers, OpenAI/Anthropic-style keys, Google keys, GitHub/GitLab tokens, AWS access IDs, Slack tokens, JWTs, credential-bearing URLs, authorization values and generic credential assignments. All blob bytes and commit metadata were scanned; decoded PDF text was checked separately. No candidate values were copied into this report or sent externally. |
| Candidate triage | All **13** assignment hits resolved as fixtures/examples: **11** in new blobs, **2** in existing baseline code. | Six historical README values are explicitly unrelated synthetic test keys; four historical Playwright values are synthetic browser-test keys; one privacy-test string is injected input whose non-disclosure is asserted. The two baseline hits are deliberately owned PDF fixture passwords, not accounts or private documents. Zero provider-format/private-key/JWT/credential-URL hits and zero commit-metadata pattern hits. |
| Additional entropy check | **78 occurrences / 7 distinct tokens**, all reviewed as non-credentials. | Documentation filenames, synthetic-key shell assignments, local cache/browser-path assignments and a runtime-protection description. Known lock hashes/integrity values and public URL lines were excluded from this heuristic; URL credential rules remain separate. |
| Private file paths/history | No private original or private evidence file in any of the 30 commit trees. | Path heuristics initially matched three public `t2-...` assessment/review report names (48 appearances across trees). Manual reading confirms they are review summaries, not original PDFs, raw extracts or quotation bodies. No symlinks/submodules; no .env, private key, runtime cost/sidecar, private working directory, original PDF, built distribution or environment/cache path found in the reviewed trees. |
| Existing local private files | Originals remain local and ignored. | T1/T2/T3, both working PDF editions and the private manuscript are ignored and untracked; cost-directory/sidecar/.env probes are also ignored. **101** existing private/working files were compared by Git blob identity against new/current objects. The sole match is the intentionally approved edition-2 PDF copied to `demo/assets/source.pdf`; no other exact private-file match. This identity check does not purport to detect every possible paraphrase. |
| Binary assets | Only one newly introduced binary object: the approved PDF. | No newly committed original slides, screenshots, review images, font files or archives. The new `brand.svg` is text and separately attributed. Existing older UX screenshots are baseline content, not a new addition in these 30 commits. |
| Dependency inputs | No credential-bearing dependency URL found. | npm/uv lock download URLs use `registry.npmjs.org` and `files.pythonhosted.org`. Installed direct packages and lock licence fields were inspected locally; no dependency installation or package vulnerability API was invoked. A supply-chain vulnerability assessment is outside this content/publication review. |
| Identifying metadata | **Disclosed for owner review, not treated as a credential leak.** | Git commits retain normal author/committer name and email; the PDF names its author. `deployment/container-baseline.json:10` records a Docker socket URL containing the local account directory. No socket bytes, key or authentication material is included. These identifying details will be visible wherever the history is published. No author metadata or history was rewritten. |

The scan used a local script and manual triage. Gitleaks, TruffleHog and detect-secrets are not installed, so no result from those tools is claimed. Pattern/entropy scans are bounded checks, not a guarantee against every encoded or unrecognized secret. Local reproducibility records, with no unredacted candidate values, are retained under Git-ignored `private/prepush-review-2026-12-04/`; they are not part of the push.

## Approved demo and publication rights

The PDF has exactly **26 physical pages / 104,514 bytes**, SHA-256
`5022ba76174adabef1b7dfceaa796f27ff78179231db12ec0e2e29faa0171084`.
This is the already approved edition 2, not original T2 or edition 1. A fresh local
pypdf inspection finds zero embedded images on all pages, zero attachments,
annotations or form fields, no PDF JavaScript name tree/OpenAction/associated
files, no local-account path in metadata and no email/secret candidate in decoded
text. No PDF bytes, page map or summaries were changed. The earlier complete
visual/editorial review remains applicable because the bytes are identical; no
new full visual or factual assessment is claimed.

Rights evidence was checked against [the exact-document approval](demo-document-approval-2026-12-03.md), [edition-2 editorial review](t2-demo-review-v2-2026-12-03.md) and [permissions record](../../demo/review/permissions.md). Camilla confirmed authorship of the notes; slide figures/tables and unnecessary direct definition/corporate quotations were removed, and independent explanations with references were approved. No new third-party material requiring removal was identified by this review. Bibliographic/historical uncertainties remain disclosed and are not turned into verified facts or licences. Source matching and absence of embedded images alone are not an originality/legal clearance test.

The recorded approval covers this derivative and its checked page/summary assets
as repository/demo/package/examiner material under the recorded conditions.
**It explicitly does not itself authorize a GitHub push or public upload.** The
present final functional approval likewise accepts the work performed and known
verification gaps; it is not silently converted into publication consent.
The owner's requested next security/publication approval must explicitly cover
including this exact approved PDF and its checked derivatives in the target
repository. No repeat document selection or general functional review is needed.

The PDF still contains historical “not approved for distribution” review wording.
The existing exact-document approval explains which intended uses it supersedes;
it does not override the remaining public-upload gate. The PDF was deliberately
not edited to avoid invalidating its locked identity and citations.

`THIRD_PARTY_NOTICES.md` contains the Lucide Layers geometry attribution and full
ISC notice for `frontend/src/assets/brand.svg`. Application illustrations use
existing authored CSS/SVG shapes; font names select system fonts and no proprietary
font binaries are committed. Direct runtime package metadata records React/MIT,
FastAPI/MIT, Pydantic/MIT and Uvicorn/BSD-3-Clause; developer-tool licences remain
with their installed packages and lock metadata. No node_modules, venv or compiled
bundle is part of this push. No new project/content licence has been selected on
the owner's behalf. This is a record of checked evidence and remaining authority,
not a blanket legal opinion or a grant of rights in cited academic works.

## Before any push

1. Owner reviews and approves this security result and the intended repository publication of the exact approved demo/derivatives. Decide whether the disclosed author/email/local-account metadata is acceptable; removing it from already committed history would need a separate deliberate change and rescan.
2. Recheck the exact final local tip and tracking range if anything changes; rerun affected scans for any added content. Preserve all private-file exclusions and the Lucide notice. Normal approval does not authorize publishing originals/private evidence or a new content licence.
3. Do not push until that approval. Do not start Epic 2 in this chat. Windows, full human factual review and remaining accessibility checks remain unverified in the existing acceptance records and sprint states.

## Inventory of the original 30 commits

Every row is covered by the history/object/metadata checks above. Changed-path counts
are per commit (the same path can recur), not the 108 net paths or 197 distinct blobs.

| Commit | Subject | Changed paths |
| --- | --- | ---: |
| `d5bcaa9eb3b5` | Logg: ai-study-buddy-historie-1-1 | 2 |
| `e2ff500fe7f1` | Logg: ai-study-buddy-historie-1-1 | 2 |
| `267fabff18c4` | Logg: ai-study-buddy-historie-1-1 | 2 |
| `961b2a337792` | Logg: ai-study-buddy-historie-1-1 | 2 |
| `f00d823b865f` | Logg: ai-study-buddy-historie-1-1 | 2 |
| `b8d0294e3f90` | Logg: ai-study-buddy-historie-1-1 | 2 |
| `ae7599908699` | Implementer Story 1.1 – lokal oppstart og Home-design | 35 |
| `955c0f60f057` | Logg: ai-study-buddy-historie-1-1 | 1 |
| `d8019e9df67c` | Logg: ai-study-buddy-historie-1-2 | 2 |
| `221e5c0dbfa3` | Logg: ai-study-buddy-historie-1-2 | 2 |
| `21331b602f88` | Logg: ai-study-buddy-historie-1-2 | 2 |
| `e7e908918c82` | Logg: ai-study-buddy-historie-1-2 | 2 |
| `8dfc971f98cc` | Logg: ai-study-buddy-historie-1-2 | 2 |
| `e7eb91651b82` | Logg: ai-study-buddy-historie-1-2 | 2 |
| `b22ff56df3eb` | feat: implement Story 1.2 saved demo summaries | 35 |
| `935c15f23dba` | Logg: ai-study-buddy-historie-1-2 | 2 |
| `2ee15dc60f1c` | Logg: ai-study-buddy-historie-1-2 | 2 |
| `ea597c3f39c0` | Logg: ai-study-buddy-historie-1-2 | 2 |
| `0d9431f63b36` | docs: record Story 1.2 walkthrough testing | 1 |
| `9034768a3a75` | Logg: ai-study-buddy-historie-1-2 | 2 |
| `a4af3dbe8016` | feat: implement Story 1.3 temporary study sessions | 22 |
| `3765537fa846` | feat: implement Story 1.4 saved summary journey | 20 |
| `0e55e16b1b79` | feat: implement Story 1.5 original source inspection | 15 |
| `1137f19d241c` | feat: implement Story 1.6 optional Docker demonstration | 24 |
| `6de685562dcd` | Logg: lokal oppstart for Epic 1-gjennomgang | 1 |
| `607422d75272` | Logg: sentrerte handlingsknapper | 1 |
| `eb10a3685332` | fix: center standalone action buttons and status text | 3 |
| `64d4df088364` | Logg: lokale studieplasser | 1 |
| `c21ab33eaf39` | docs: record Epic 1 functional acceptance and remaining gates | 4 |
| `d51339d7ed87` | Logg: Epic 1-aksept | 2 |
