# Saved Quiz editorial/source review

Reviewed 2026-12-05 by Codex implementation and parent Build agents, locally.
The inventory was frozen on 2026-12-04 before candidate authoring/scoring.
Camilla approved the exact source and implementation; neither approval is described
as her personal review of these newly authored questions. Human original-PDF
acceptance and aggregate manual Epic 2 review remain pending. No API-backed generation,
provider, private key or cost access was used to author or review these sets.

## Frozen protocol and exact reviewed material

[The inventory](quiz-coverage.md) was frozen before authoring/scoring: ten ordered
questions per language, every four alternatives, unique zero-based key, entire
explanation, every contributing passage and combined support. There was no sampling,
post-hoc deletion from denominators or pooling between languages. Each language
separately requires at least 9/10 correct unambiguous answers, 9/10 supported items
and 9/10 same-question joint successes; all if fewer. Every displayed reference
must locate. Known defects require correction and full affected-item retesting even
when numerical thresholds already pass. No smaller-source adaptation was needed.

The fresh original PDF (pypdf 7.1.1) was read directly before authoring, including
all the physical pages listed below. After authoring, the parent independently read
all twenty serialized prompts, eighty alternatives, twenty keys and explanations,
and twenty-two contributing references against fresh original PDF text. Both passes
checked the alternative meanings, not just the keyed option; explanation claims
and translation strength were compared to the original, including Q9's combined
support. English study text never replaces original Norwegian source excerpts.

The parent independently reconfirmed 26/26 original physical slots equal the frozen
snapshot. A separate pdfplumber 0.11.11 extraction locates all 11/11 contributing
references in each language after whitespace normalization on the cited original
physical pages. These extraction/location checks are separate from the editorial
judgments below. This slice uses approved native text, not omitted figures/tables;
no new graphical/full-PDF coverage or scholarly verification is claimed. Raw fresh
extracts and working reports remain private or disposable local temporary evidence
under [the owner's existing conditions](permissions.md).

| Reviewed input | SHA-256 |
| --- | --- |
| Approved edition 2 PDF | `5022ba76174adabef1b7dfceaa796f27ff78179231db12ec0e2e29faa0171084` |
| Independently pinned 26-slot snapshot | `4183f358829cf667d9a3598cec01c96fcffac43409b5b4bdd1b320e90586f9aa` |
| nb Quiz v1 | `7664c9fc0e8be13b87913447210471910f7b9c77f548092cc2b3e2068554defb` |
| en Quiz v1, after wording retest | `98302f1ece31eb9348d0228aa92df54aafe2cc7cb2a9b3e6c2e1727c00062f1d` |

## Complete item judgments

Every row below passed correctness/unambiguity (C), individually and jointly
supporting references (S), same-question joint C+S, relevance, language/readability
and all four alternative meanings. Options retain serialized order; keys are zero-based.
The explanation and distractor judgments are actual assertions checked, rather than
inferences from matching locations. Each language has its own assessed row.

| Item | Key | Four options / explanation judgments | Supporting original passage(s), including combined support | C / S / joint |
| --- | --- | --- | --- | --- |
| nb Q1 | 0 | Complementarity is correct; experience never influencing strategy, no preselected positions and budget-only scope all contradict the distinction. Explanation accurately contrasts planned analysis/actions with experience/interactions/choices without making them exclusive. | p4, plan/control–emergence paragraph supports both perspectives and their possible complementarity. | pass / pass / pass |
| en Q1 | 0 | Same four meanings are unambiguous in English. “Can complement” preserves possibility. Explanation retains both perspectives; grammar improved and retested below. | p4, same original Norwegian paragraph; no translated reference. | pass / pass / pass |
| nb Q2 | 2 | Existing product/new customer group is market development; penetration, product development and diversification occupy the other three cells. Explanation checks all four axes without reversal. | p5, four separate growth-option bullet definitions in one original passage collectively support the full explanation. | pass / pass / pass |
| en Q2 | 2 | “Existing product” and “new customer group” accurately instantiate market development. Other choices and all four explanation cells preserve product/market axes. | p5, original growth-option passage supports the application and all explanation distinctions. | pass / pass / pass |
| nb Q3 | 1 | Complete SMART list is correct. Ambitious/risk-free replacements, unrelated words and timeless substitute each fail the original criteria. Explanation correctly identifies substitutions rather than promising goal success. | p8, SMART statement and five-term list support the key and explanation. | pass / pass / pass |
| en Q3 | 1 | Specific/measurable/achievable/relevant/time-bound faithfully convey the list. Ambitious/risk-free/timeless distractors cannot also be correct. Explanation preserves the meanings. | p8, original SMART list, including the parenthetical “achievable”. | pass / pass / pass |
| nb Q4 | 3 | Broad market plus customer-valued distinctiveness is differentiation. Cost leadership uses lower costs; both focus alternatives explicitly narrow the market. Explanation retains the added-value/cost-or-price condition. | p11, generic-strategy bullets support the key, all distractor distinctions and cost/value qualification. | pass / pass / pass |
| en Q4 | 3 | Broad differentiation differs clearly from either niche option and cost leadership. Explanation faithfully translates customer value and the extra-cost/higher-price requirement. | p11, same complete original generic-strategy passage. | pass / pass / pass |
| nb Q5 | 1 | Relevant total costs plus quality is correct; supplier price alone, internal production without administration and automatic external-cost advantage are incomplete/false. Explanation checks both internal and external components. | p11, make-or-buy passage explicitly includes production/administration versus supplier/search/negotiation/follow-up and total costs/quality. | pass / pass / pass |
| en Q5 | 1 | “Make-or-buy” is the supported choice, with all three incomplete/absolute alternatives rejected. Explanation keeps price distinct from total costs and quality. | p11, original make-or-buy passage supports each required cost component and the conclusion. | pass / pass / pass |
| nb Q6 | 2 | High growth/low relative share is question mark. Star, cash cow and dog map to the other three combinations. Explanation correctly states every cell and relative share against largest competitor. | p12, BCG axes and four category bullets together support all explanation claims; no automatic divestment advice is invented. | pass / pass / pass |
| en Q6 | 2 | English labels preserve all four categories. “Low relative market share” avoids confusing absolute share with relative position. Explanation correctly maps all cells. | p12, original BCG passage includes relative-share definition and all category combinations. | pass / pass / pass |
| nb Q7 | 0 | N is non-substitutability and O is organization; rarity/easy copying/equating N and O/reversing them are all wrong. Explanation checks equivalent strategic result and organization mechanisms/value capture. | p15, VRIN criteria plus VRIO contrast and O bullet jointly within this passage support both halves. | pass / pass / pass |
| en Q7 | 0 | Non-substitutability and organization remain distinct; all other alternatives contradict the original. Explanation translates responsibilities/processes/systems/incentives accurately without promising guaranteed advantage. | p15, original VRIN/VRIO passage supports the full explanation. | pass / pass / pass |
| nb Q8 | 3 | Sensing identifies threats/opportunities; seizing and reconfiguring are subsequent distinct capabilities, and ownership-only description is false. Explanation assigns all three roles correctly. | p17, three-capability list explicitly supports identification, solutions/visions, and change/action distinctions. | pass / pass / pass |
| en Q8 | 3 | English capability terms match the original labels; roles stay in the source's formulation. Explanation distinguishes capability from ownership without adding a universal sequence/success claim. | p17, same original three-capability passage supports all required distinctions. | pass / pass / pass |
| nb Q9 | 1 | Correct option connects value/delivery/revenue/costs and intentional/new/substantial core changes. Revenue-only, guaranteed profit/new name and costs-only alternatives each fail. Explanation retains profitability's cost-coverage condition and all innovation qualifiers. | p19 supports value creation/delivery/capture and cost coverage; p21 separately supports intentional/new/substantial changes to core parts or relationships. Both are required; neither alone supports the combined answer. | pass / pass / pass |
| en Q9 | 1 | “Intentional, new and substantial” and “core parts or their relationships” faithfully preserve all qualifiers. All three distractors are uniquely incorrect. Explanation does not guarantee profitability or call every small change innovation. | p19 and p21 remain separate inspectable Norwegian passages, each supporting its assigned part; combined support checked explicitly. | pass / pass / pass |
| nb Q10 | 2 | Relational/service culture, long-term risk and service capabilities is correct. Unchanged transaction orientation, risk by ignoring it and name-only change fail. Explanation explicitly includes both supplier and customer. | p22, servitization heading and culture/time-horizon/organization lists support every explanation component; excluded Michelin example is not used. | pass / pass / pass |
| en Q10 | 2 | Servitization terms preserve culture, longer horizon and capabilities/processes. The three distractors cannot meet those requirements. Explanation accurately applies the requirements to both parties. | p22, same original servitization passage, entirely after the excluded example. | pass / pass / pass |

## First findings, corrections and retests

The first editorial passes found no incorrect/ambiguous key or unsupported explanation
in either language. Parent review identified a minor en Q1 agreement/clarity issue:
“Planning and control emphasizes” became “The planning and control perspective
emphasizes”. The first wording remains recorded here; only that opening changed. The initial
English candidate SHA-256 was `a02423d944472e1acbe42abc72e89e8f70044a42b5ba3f69dfe57055ba856b51`.
The parent reread the final Q1 and its unchanged four options/key/p4 reference against
the original and confirmed all judgments. The full revised English set was revalidated
and its final digest rebound in the catalogue. No source/snapshot bytes, question
inventory, answer order/key, denominator or frozen expectation changed.

An early negative Unicode test had an incorrect expectation for a fixture's combining
mark order. The fixture was changed to put the intervening cedilla before the acute,
which genuinely forces the requested partial composition across an unrequested mark.
The production normalizer remained unchanged. Both provenance-sensitive rejection
and accepted reordered-mark/Hangul/whitespace highlights now pass. This was a test
fixture defect, not a concealed production answer/source defect.

| Language/case | Correct unambiguous keys | Supporting items | Same-question joint | Original locations |
| --- | --- | --- | --- | --- |
| nb saved v1 | 10/10 | 10/10 | 10/10 | 11/11 |
| en saved v1, final wording | 10/10 | 10/10 | 10/10 | 11/11 |

All known findings above were corrected/retested. No editorial item was discarded or
refilled to improve the result. Structural/location automation cannot reproduce these
semantic judgments: an owned false-claim fixture deliberately still passes location
acceptance. These are Codex editorial results, not independent human sign-off or a
claim about the complete strategy literature. Pending human/aggregate Epic 2 review
and earlier Epic 1 evidence gaps remain unchanged.

## Implementation revisions and verification

The exact schema/validator/catalogue revision digests and automated results are in
[the Story 2.1 verification record](../../_bmad-output/implementation-artifacts/story-2-1-verification-2026-12-05.md).
The single parent Story commit binds those files and this evidence together; no
separate log commit or push is authorized. The same whole-shape/item-source validator
runs on every local load, without trust from an earlier validation run. Any change
to these candidate/source/contract/validator revisions requires affected review/retest
and renewed exact revision evidence; the pending human status must stay explicit.


## Post-authoring variety classification correction — 2026-12-05

Both actual Q8 prompts are factual recall: they ask for the capability name associated
with identifying threats and opportunities. The frozen inventory's “Understanding”
label was a planning classification, not the cognitive demand of the authored prompt.
The explanation's additional role distinctions do not make that prompt an
understanding question. Preserve the frozen table and ten-item denominators; all
correctness/support/joint judgments remain unchanged. This correction changes no
question, option, key, explanation, reference or candidate/source bytes. The sets
still contain factual, understanding and simple-application items without quotas.

## Functional closure — 2026-12-06

The owner reports completion of manual Epic 2 functional review and requests closure; see [the dated acceptance record](../../_bmad-output/implementation-artifacts/epic-2-acceptance-2026-12-06.md). Earlier pending aggregate functional wording is historical. This report's per-question Codex editorial evidence is unchanged; a full human original-PDF answer/support review was not separately reported and remains unverified.
