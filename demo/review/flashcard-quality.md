# Flashcards editorial and original-source review — 2026-12-07

Reviewer: Codex. Owner/use/access/deletion conditions: `permissions.md`, Story 3.1
extension. The inventory in `flashcard-coverage.md` froze before authoring and scoring:
ten cards per language, no pooling, sampling or denominator changes. Candidate v1
fronts/answers are authored for recall; Quiz alternatives/keys are absent. Both full
language sets were reviewed for language, clarity, central-concept coverage, repetition,
answer correctness, every reference and same-card joint support.

Original edition 2 physical pages 4, 5, 8, 11, 12, 15, 17, 19, 21 and 22 were freshly
read via pypdf 7.1.1 using the pre-existing local PDF environment. These were original
PDF reads, separate from snapshot-based location automation. No original PDF/snapshot
bytes or exclusions changed. Textual review does not establish graphical coverage;
excluded cases and absent graphics remain outside scope. Each answer's entire set of
claims was checked against its cited original passage(s), not merely its front/topic.

| Case | Correctness, clarity/language and coverage review | Every reference and combined answer support | Correct / support / joint |
| --- | --- | --- | --- |
| nb C1 | Distinguishes planned analysis/positions/actions from emergence through experience/interaction/new choices; preserves “kan”. Clear relational front. | p4 paragraph explicitly covers both formation and follow-up and complementarity. | pass / pass / pass |
| en C1 | “Can complement” retains possibility; planning/control perspective and emergence have faithful, distinct English descriptions. | p4 original Norwegian paragraph supports all three answer sentences. | pass / pass / pass |
| nb C2 | All four product/market cells are correct; no reversed axes. Definition front adds no scenario assumptions. | p5 four growth bullets individually support penetration, product development, market development and diversification together. | pass / pass / pass |
| en C2 | Established English labels preserve existing/new product/market distinctions without ambiguity. | p5 same four original bullets jointly support every cell. | pass / pass / pass |
| nb C3 | Five SMART terms accurately recalled; MBO statement is attributed to the text rather than a guarantee. | p8 MBO statement and five-term list support both sentences. | pass / pass / pass |
| en C3 | Specific/measurable/achievable/relevant/time-bound accurately translate the original; “works best” retains source scope. | p8 original list includes “achievable”; MBO statement separately supports final sentence within the same passage. | pass / pass / pass |
| nb C4 | Broad cost leadership/differentiation versus narrow focus; added value/cost-or-price qualification retained. Distinct from C5 cost accounting. | p11 three generic-strategy bullets jointly support breadth, type of advantage and condition. | pass / pass / pass |
| en C4 | Broad/narrow distinction and extra-cost/higher-price condition translated correctly; no guaranteed competitive success. | p11 all three original strategy bullets support entire answer. | pass / pass / pass |
| nb C5 | Total costs and quality, internal production/administration and external search/negotiation/follow-up are correct and readable. | p11 make-or-buy passage explicitly supports all cost components and rejection of quoted-price-only choice. | pass / pass / pass |
| en C5 | “Make-or-buy” and internal/external cost descriptions faithfully convey source; no assumption outsourcing always saves. | p11 complete original make-or-buy passage supports answer jointly. | pass / pass / pass |
| nb C6 | BCG axes and all four cells correct; relative share measured against largest competitor, no invented disposal advice. | p12 axes sentence plus four category bullets support all definitions. | pass / pass / pass |
| en C6 | Stars/question marks/cash cows/dogs preserve both axes and correct cells; concise factual front. | p12 original axis definition and all four category bullets support entire answer. | pass / pass / pass |
| nb C7 | N is lack of equivalent substitutes; O is organization enabling use/value, not rarity or guaranteed advantage. | p15 N criterion and VRIO O description support respective halves; intervening VRIN/VRIO contrast makes distinction explicit. | pass / pass / pass |
| en C7 | Non-substitutability and organization to exploit resource remain distinct; organizational mechanisms translated faithfully. | p15 original N/O descriptions jointly support all listed mechanisms and value capture. | pass / pass / pass |
| nb C8 | All three roles correct; no universal sequential or success claim. Distinct capabilities rather than resource ownership. | p17 three-item dynamic-capability list supports each role. | pass / pass / pass |
| en C8 | Sensing/seizing/reconfiguring terms match source labels; threat/opportunity, solution/vision and change/action mappings remain accurate. | p17 original three-role list supports entire answer. | pass / pass / pass |
| nb C9 | Model definition retains value creation/delivery/capture and profitability condition. Innovation retains intended/new/substantial and parts-or-relationships qualifiers. | p19 supports model/value/revenue/costs; separate p21 Foss/Saebi passage supports innovation qualifiers. Both references are necessary for the combined answer and separately inspectable. | pass / pass / pass |
| en C9 | English preserves all innovation qualifiers and cost coverage without promising profit. Combined front clearly asks relationship of two concepts. | p19 model definition and p21 innovation passage each support their assigned claims; neither alone supports full answer. | pass / pass / pass |
| nb C10 | Both supplier and customer require cultural, temporal/risk and organizational changes. No excluded Michelin benefits used. | p22 heading and culture/time-horizon/organization lists support each answer component, entirely outside excluded case. | pass / pass / pass |
| en C10 | Both parties, relationships/services, customer value/performance, risk and service capabilities accurately translated. | p22 original heading and three requirement groups jointly support answer; no added business-benefit guarantee. | pass / pass / pass |

| Language | Correct answers | Supporting cards | Same-card joint | Original displayed locations |
| --- | --- | --- | --- | --- |
| nb | 10/10 | 10/10 | 10/10 | 11/11 |
| en | 10/10 | 10/10 | 10/10 | 11/11 |

The ten topics are distinct central concepts/definitions/relationships; C4 addresses
competitive positioning while C5 addresses production boundaries, and C9 deliberately
combines two concepts with two references. There is no unnecessary card repetition.
All 22 original reference locations were also checked against original text and the
unchanged snapshot; runtime exact/NFC-whitespace highlighting is separately automated.

## First findings, corrections and retests

No editorial answer/reference defects were found in the first complete original-text
review. No card was discarded/refilled or denominator changed to improve results.
The first automated test run found two inherited Quiz-wording assertions expecting
“usable questions” instead of “usable cards”; these test expectations were corrected.
The production validator was unchanged and the complete Flashcards matrix retested.
The initial PDF-tool attempt lacked pypdf in the app environment; the already-existing
local pypdf environment enabled original review without adding app dependencies.

Exact candidate/schema/validator/source revisions and checks are recorded in the
Story 3.1 verification artifact. Hash consistency and source matching cannot certify
these editorial judgments: the owned false-claim test intentionally passes locations.
This is Codex editorial evidence, not independent Camilla human original-PDF sign-off.
Earlier human/platform gaps remain open. Manual Epic 3 review follows Stories 3.1–3.3;
reveal, source-only-on-back, navigation, resume and restart belong to Story 3.2.
No learning-gain/mastery or complete-demo readiness claim is made.

## Build review corrections — 2026-12-07

The first test matrix failed to detect replacement of retained answers by a constant.
Distinct synthetic answers and exact front/answer associations now cover retained
ordering and earlier-card filtering. Review also removed the unused document override
from the candidate helper and aligned exported front/answer schemas with nonblank
backend validation. Targeted retests (82 Flashcards cases and two affected packaging
cases) pass. Final bilingual candidate/source bytes, frozen inventory, per-card
editorial findings and scores are unchanged; updated schema/loader revision hashes
are in the verification record. Human sign-off remains unverified.
