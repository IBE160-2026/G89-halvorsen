# T2 — selected demo foundation and distribution review

Reviewed: 2026-12-03. Updated after Camilla confirmed that she wrote the study notes, explicitly selected T2 as the demo foundation, and clarified that the figures and tables were taken from lecture slides. **Document selection and the immediate origin of figures/tables are resolved; third-party rights and the exact distributable edition remain unresolved.** Local review/planning continues. No public GitHub release, final asset preparation or implementation is authorized by this planning update. Story 1.2 remains backlog; its specification remains draft. T1 and T3 remain test documents.

**Later authorization and result, same day:** Camilla approved preparing a separate review edition. That edition has now been created and checked locally; see the [edition 1 review report](t2-demo-review-v1-2026-12-03.md). This supersedes the earlier planning-only scope for preparation of that review artifact. The original T2, distribution status and application-implementation boundary remain unchanged. The analysis below records the original T2 review; new pagination and remaining review points are in the linked report.

**Latest edition and approval:** Camilla then authorized seven correction groups, including independent explanations of omitted graphical/table concepts, and approved [edition 2](t2-demo-review-v2-2026-12-03.md) with “Jeg godkjenner, fortsett”. The [exact identity, approved use and evidence conditions](demo-document-approval-2026-12-03.md) supersede earlier pending-document statements in this historical assessment. Original T2 and edition 1 are unchanged. Earlier statements below about leaving all figure-only concepts unexpressed describe the initial editorial scope; the new independent explanations were explicitly authorized. The future app still must not infer or reconstruct graphics. No push or external model call is authorized. The development specification awaits its separate Checkpoint 1; final summary quality remains unverified.

## Identity and review scope

- Local source: `test-data/pdfs/T2.pdf`, 1,215,340 bytes, 24 physical pages.
- SHA-256: `c7f568a234b9adcb2241c1c13fbf92bc0c803311ba08635d192efecc546edd29`.
- Norwegian lecture-style notes about strategic management, with some English quotations/terminology. Camilla confirmed authorship of her own notes in this session on 2026-12-03, and that the figures/tables came from lecture slides. The original creators/licences of incorporated figures and quoted third-party wording are not established; her authorship statement is not treated as a licence from those third parties.
- Read extracted text on all 24 pages; visually surveyed all pages through contact sheets and inspected pages 1, 4, 5, 10–13, 15, 19, 21, 23 and 24 at larger resolution.
- Local tools: pypdf 7.1.1, pdfplumber 0.11.11 and PDFium 5.15.2 rendering. Poppler was unavailable. Temporary tools were isolated from project dependencies and locks. No application implementation, saved demo summaries, final page snapshot or model/provider API calls were made.

## Suitability for the four variants

| Variant | Assessment | Required later review |
|---|---|---|
| Norwegian Brief | Enough readable source material for five distinct core points | Freeze original-based core coverage before authoring/scoring |
| Norwegian Detailed | Enough material for ten eligible points and meaningful extra explanation | Cover core points plus at least three additional points without padding |
| English Brief | Feasible translation of supported source meaning | Bilingual review of terminology, qualifications and negation |
| English Detailed | Feasible with the same source and coverage rules | Review every expanded claim; retain original-language source excerpts |

These are feasibility findings, not four accepted summaries or a frozen coverage baseline. Candidate topics include strategy/advantage, deliberate and emergent strategy, planning, environmental analysis, objectives, resources, capabilities, business models, digitalization and servitization. Original-text topic families can be reviewed on pages 2–4, 5–7, 7–10, 15–18 and 19–24. No figure-only knowledge should be supplied from familiarity with a model.

## Extraction and reliable references

All 24 physical pages contain native text: 39,322 characters with pypdf (about 5,567 whitespace-delimited words), 38,384 with pdfplumber; no replacement characters detected. Printed numbering corresponds to physical pages 1–24. Preserve all page slots, including page 24's short continuation (74 extracted characters).

One sampled, page-unique native-text anchor per page resolved exactly on its own page (24/24), including NFC/whitespace variants (24/24); all wrong-page checks rejected the sampled anchor (552/552). This exploratory check supports location feasibility only. It does not certify all passages, original highlight segments, semantic support or a production validator. Each eventual claim still needs review against its original passage and physical page.

Limitations requiring explicit treatment:

- Eleven embedded image objects occur on pages **10–13, 15, 19 and 21**. Models such as five forces, value chain/BCG and business-model diagrams contain visual information missing from native text. A text-based demo must state these omissions; it cannot claim complete coverage of all PDF content.
- Tables on pages **4–5** need original visual checks for row/column relationships. Flattened text alone is unsafe evidence for a relationship.
- pypdf emitted ten invalid-object-pointer warnings, while rendering and both text readers succeeded. The warnings are diagnostics, not proof of unusability or proof of a clean file. Recheck chosen passages if approved; do not silently repair or replace the source.
- The notes contain typos and potentially questionable factual details, including the chronology of the opening etymology discussion. Source support alone does not establish factual truth. Resolve questionable claims through subject review or omit them from the proposed coverage before freezing it.
- English output needs consistent terms such as sustained competitive advantage, emergent strategy and dynamic capabilities. Translated prose must not masquerade as an original English source excerpt.

## Privacy, rights and distribution

No obvious private contact information, student records, credentials or confidential business cases were found in the text/visual review. Pattern checks found no email addresses or Norwegian identity-number candidates; a telephone-pattern hit was a historical year range. Named scholars and public business examples appear in academic context. No encryption, attachments, form fields or annotations were detected. This is a bounded review, not a forensic guarantee.

The remaining sharing issue is **permitted reuse of incorporated material**, rather than authorship of Camilla's own prose. Figures/tables were taken from lecture slides, as Camilla confirmed. Several diagrams have no complete original-source/permission statement. Access to teaching slides does not establish a right to redistribute their contents; a lecturer's permission would also need to cover any incorporated third-party work. No infringement finding is made. Excluding the PDF alone would not automatically clear extracted page text, quotations, screenshots or saved outputs.

Kopinor distinguishes permitted internal educational copying from open-web publication and says its general agreement does not itself cover use as AI prompts/context. This is relevant guidance, not evidence that this particular file is covered. [Kopinor guidance](https://kopinor.no/kopiering-og-bruk/kopiering-i-hoyere-utdanning/).

The UHR/Kopinor model agreement separately limits distribution (§§1, 4–5) and does not itself authorize translation/adaptation (§2). Limited examiner delivery may have an institutional basis, but that basis and the applicable licence must be checked with the institution; it is neither automatically prohibited nor established here. [Model agreement 2025–2029](https://kopinor.no/wp-content/uploads/2026/02/Monsteravtale-universiteter-og-hogskoler-2025-2029.pdf).

| Intended use | Current recommendation |
|---|---|
| Local document review and Story 1.2 planning | Authorized with T2 as the selected foundation; original stays private and unchanged |
| Final saved-asset preparation | Resolve incorporated content and the exact edition/uses before implementation |
| Public GitHub / distributable app package | Do not include source or derived evidence until rights are clarified |
| Restricted examiner delivery | Clarify permitted recipients, contents and institutional basis separately |
| Later external model processing | Separate permission and provider/data-handling review; not authorized by this assessment |

## Incorporated content inventory and recommended disposition

Physical pages refer to the unchanged T2 identified above. Academic attributions below are **as recorded in T2**, not independently verified bibliographic records. Camilla has confirmed that the figures and tables were taken from lecture slides; references to establishing their source below concern the underlying creator/licence, not whether Camilla drew them herself. The planned demo treatment is to omit them unless their specific reuse basis is documented. No original figures or quotation bodies are reproduced here.

| Physical page(s) | Observed material | Recommended action before distribution |
|---|---|---|
| 10 | Five-forces diagram, attributed to Porter | Establish figure authorship/source and reuse basis, or remove the image |
| 11 | Generic-strategy matrix image and value-system diagram (2 objects) | Same; the matrix is an image despite its table appearance |
| 12 | Value chain, make/buy cost diagram and BCG matrix (3 objects) | Same; neither changing colours nor tracing the layout establishes independent authorship |
| 13 | Diamond/cluster diagram | Establish figure source/reuse basis or remove |
| 15 | Resource/advantage diagram associated with Barney (1991) | Establish source/reuse basis or remove |
| 19 | Planned/emergent strategy and business-model illustration | Origin is not established; clarify or remove |
| 21 | Ryanair causal model and customer-loyalty/service chain (2 objects) | The previous page attributes the causal-model approach to Casadesus-Masanell and Ricart (spelling differs in the notes); verify actual figure source or remove both images |
| 4–5 | Native-text comparison table and product/market matrix | Confirm wording/layout origin. Prefer independent explanatory prose if uncertain; do not assume native text means free to distribute |
| 2, 6 | Repeated English strategic-management statement attributed to Teece, Pisano and Shuen (1997) | Remove duplicate quotation; explain the idea independently or assess a necessary, correctly attributed quotation |
| 3 | Longer translated strategy definition attributed to Thompson, Strickland and Gamble (2008), plus attributed/quoted implementation claims | Prefer an independent explanation; verify original publication/translation and purpose if retaining any quotation |
| 7 | Corporate mission/vision quotations from Nike, Disney, Nokia and Amazon, plus a vision definition with no clear attribution | Prefer Camilla's own illustrative example; otherwise verify source/version and intended quotation use |
| 13, 15, 17 | Definitions attributed to Porter (2000), Barney (1991) and Teece et al. (1997) | Replace unnecessary direct wording with a self-contained explanation retaining academic credit, or document a valid quotation basis |
| 19 | Business-model quotations attributed to Teece (2010), Osterwalder/Pigneur (2010), and an unspecified textbook definition | Resolve textbook identity and references; use independent explanations where exact wording is unnecessary |
| 22–23 | Innovation/digitalization definitions attributed to Foss/Saebi (2016), Geissdoerfer et al. (2018), Parida et al. (2019) | Same; do not distribute a translated quotation as if it were Camilla's original wording |
| Other text, including 1–2, 5–9, 14, 16–18, 20–24 | Named theories, historical paraphrases, statistics, company examples, short expressions and lists | Keep Camilla's independent explanations with suitable references. Verify any wording known to be taken from teaching material; add a bibliography and resolve vague textbook/chapter references. Ancient attribution alone does not clear a modern translation |

The 11 embedded objects and the two native tables are different categories. A table-like image on pages 11–12 belongs to the image category. The inventory identifies observed material for review; it is not a determination that every simple diagram, label or brief expression qualifies for copyright protection.

Ideas and facts can be explained independently; protection of expression must be distinguished from the underlying theory. [Patentstyret discusses that distinction](https://www.patentstyret.no/artikler/skapende-kunstig-intelligens-vs-opphavsrett). Necessary quotations may be lawful without separate permission, depending on publication, good practice, purpose and extent; there is no automatic clearance from attribution or a fixed word allowance. [The government's discussion of quotation rights](https://www.regjeringen.no/no/dokumenter/prop.-104-l-20162017/id2547943/?ch=5) and [the Supreme Court's account of section 29 in HR-2022-1113-A, paragraph 44](https://www.domstol.no/globalassets/upload/hret/avgjorelser/2022/juni-2022/hr-2022-1113-a.pdf) support this case-specific approach. This review does not declare each observed quotation unlawful.

## Proposed distributable edition and source policy

**Recommendation and draft preparation route:** plan a separate, text-first demo edition based on Camilla's T2 notes, omitting the slide-derived figures/tables and unnecessary direct quotations. Retaining any such material requires a documented applicable reuse basis. This is a preparation plan, not a created or approved replacement PDF. The original T2 remains unchanged and ignored by Git.

1. Make an editable local manuscript using Camilla's independent formulations. Remove unresolved embedded images; do not simply trace, recolour, translate or lightly reword third-party expression. Keep academic references, and use a separate self-authored example where useful. Omit unnecessary direct quotations; retained quotations need a recorded purpose, accurate attribution and a checked legal/licence basis.
2. Use the existing readable prose as the starting point; omit slide-derived tables rather than mechanically converting them to prose. A new independent explanation or example is an explicit editorial addition for Camilla's review, never a recovered interpretation of an omitted diagram/table. Add author/date, a bibliography and an honest note about the text-based demo scope. Camilla reviews the edited prose and any substantive factual correction. No licence for her work is selected on her behalf.
3. Render and visually inspect the proposed PDF. Re-extract its native text; review readability, page order and every retained source passage. If the edition changes, give it its own filename, hash and physical page map; never reuse T2 page numbers or anchors blindly. Camilla approves that exact edition and its intended distribution uses before it becomes final data.
4. Only after rights/edition and specification approval: freeze coverage from the chosen edition's readable native text before authoring/scoring exactly nb/en × Brief/Detailed. Recheck technical limits and factual support; do not transplant earlier sample-anchor results as evidence for a different file.
5. Keep a rights/disposition ledger identifying own prose, retained quotations, independent examples, exclusions and permissions. Record public GitHub, packaged demo and restricted examiner delivery separately. Private correspondence stays outside Git. No broad ignore exception, public upload or external generation is authorized now.

For the original T2 review, classify source material as follows:

| Source category | Summary/source rule |
|---|---|
| Readable native prose and lists | Potentially eligible after factual, rights and original-passage review; an image elsewhere on the same page does not exclude this prose |
| Native tables on 4–5 | Relationships are ineligible until reading order and row/column meaning are manually checked against the original; exclude unreliable fragments explicitly |
| Embedded diagrams and image tables on 10–13, 15, 19, 21 | Not eligible native-text evidence. No OCR, visual-to-text reconstruction or inferred labels/relationships from background knowledge; record omissions |
| Partial/unclear text | Exclude the identified fragment or stop if the retained text cannot support reliable study; never guess missing meaning |

Any revised demo edition receives its own actual categories after review. Its source view must cite that file and that file's physical pages, preserving original-language excerpts. English summaries translate supported meaning, not the source excerpts. This policy separates extraction eligibility from copyright clearance and from semantic correctness: all three must pass.

## Remaining decisions

1. **Resolved:** Camilla wrote her study notes and selected T2 as the demo foundation; figures/tables were taken from lecture slides. Do not request the same selection or immediate-origin clarification again, or substitute another source.
2. **Open:** complete the disposition/rights check for the exact independent demo edition. Plan to omit slide-derived figures/tables and unnecessary quotations; document a specific reuse basis for anything retained. Clarify source PDF, excerpts and Norwegian/English saved-summary uses for each distribution context; record relevant evidence owner/access/review/deletion conditions.
3. **Open:** approve the exact distributable edition (only if changed), permitted uses and implementation specification. Then freeze coverage and review the four real outputs during authorized Story 1.2 work. No implementation begins during this planning task.

No raw extracted text, quotations, rendered pages or PDF copies are included in this report. All three original PDFs were rehashed unchanged; Git exclusions remain intact. Temporary extracted text/images are removed after assessment. No public upload, push or later-story work was performed.
