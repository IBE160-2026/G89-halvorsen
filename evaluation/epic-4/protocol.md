# Original-source review protocol — draft v0.1

**Freeze blocked; pilot not performed.** Camilla owns source/evidence decisions.
This draft contains rules and empty source slots only. Original T1–T3 authority,
source revisions, pilot calibration and SM-6 target remain unresolved. No full
output may be viewed/scored under a claimed frozen protocol until these are fixed.
Use [pilot plan](pilot-plan.md), [case manifest](cases.json),
[readiness](readiness.md) and the
[canonical story](../../_bmad-output/planning-artifacts/epics-drafts/story-4-8.md).

## Freeze record and original-PDF maps

Future freeze record: protocol version/date, owner/reviewer, pilot evidence and
resolved defects/retests, exact source hashes/revisions, map hashes/revisions,
configuration/model/endpoint/prompt/schema/parser revisions, item/reference rules,
SM-6 tasks/target and permissions/gates evidence IDs. Currently all these execution
bindings are unresolved. Freeze after actual pilot and before viewing full outputs;
version amendments and recheck/re-pilot relevant changes before declaring a freeze
valid for that configuration. Never overwrite earlier first outputs or failures.

Safe-ID freeze record format (private supporting evidence retained separately):

```text
freeze_id: F-<revision>
status: blocked | proposed | approved | invalidated
owner_id / reviewer_id: unresolved
approval_evidence_id / pilot_evidence_id / defect_resolution_ids: unresolved
immutable_bindings: protocol hash; source/map hashes; configuration/model/endpoint/
  prompt/schema/parser revisions; case manifest hash; counting-rule revision;
  SM-6 task/target revision; applicable permission/gate evidence IDs (unresolved)
supersedes_freeze_id: unresolved
invalidated_by_change_id / affected_case_ids / required_rechecks_or_repilot: unresolved
```

The current draft is `blocked`, never `approved`. After pilot/calibration a proposed
record needs Camilla's approval evidence and complete immutable bindings before
approval. A relevant change invalidates the affected approved record; preserve it,
record the change and required rechecks/re-pilot, and approve a new revision that
explicitly supersedes it. Never reuse an approval for changed bindings. Safe IDs
reference separately permitted private evidence without embedding content or paths.

Each permitted map has these fields: `document_id`, `source_revision/hash`,
`map_revision`, `native_text_scope`, `point_id`, `is_core`, `expected_meaning`,
`physical_page` (1-based physical PDF slot), `original_language_passage`,
`reviewer`, `original_pdf_evidence_id`, `status`. Multiple passages remain separately
identified. Deliberate source text/evidence belongs only in separately authorized
private storage; the shared draft records safe IDs/statuses without private paths.
Parser-returned text/generated outputs cannot alone establish expected points.
Readable expected text missing from extraction/output stays a missing outcome.

Every cell below is **unverified**, including page/passage and meaning; the five
core IDs must also occur in the ten Detailed eligible points. No subject matter is
inferred from document IDs or the separately approved derivative demo.

| Document | Five Brief/core slots | Ten Detailed eligible slots | Source/map revision |
| --- | --- | --- | --- |
| T1 | T1-P01…T1-P05 | T1-P01…T1-P10 | Unresolved / unresolved |
| T2 | T2-P01…T2-P05 | T2-P01…T2-P10 | Unresolved / unresolved |
| T3 | T3-P01…T3-P05 | T3-P01…T3-P10 | Unresolved / unresolved |

For each of those slots Camilla/authorized original-PDF reviewer must fill the
actual supporting physical passages under local inspection authority. Record
visual/figure/uninterpretable-table omissions separately from eligible native text,
including inspection of **T2 physical p12** and **T3 physical p30** where relevant.
These are known inspection examples, not verified omissions in this package.
Do not reconstruct graphical content or claim whole-PDF/all-omission coverage.
A genuinely short source needs an evidenced explicit eligible list and adapted
coverage threshold fixed in the freeze record before full scoring; there is no
automatic adaptation and no dropping a missing point after an output fails.

## Summary scoring, separately for all 12 cases

Brief passes coverage only at all five core points. Detailed passes only at the
same five core points plus at least three of the five additional eligible points.
Example: 5 core + 2 extra fails Detailed; 4 core + 5 extra also fails; 5 + 3 meets
coverage but still needs all other quality checks. Report covered/missing point
IDs and numerator/denominator; do not pool languages/documents/detail levels.

A point counts only when the Summary expresses its source-faithful essential
meaning and necessary qualifications. Partial coverage counts as missing; repeated
statements add no points. One sentence may cover multiple points only when each
is independently supported and fully expressed. Borderline synthetic example:
if the frozen point is “X can help only under condition Y”, “X helps” omits the
condition and counts missing (and requires factual review), not partial credit.
This example supplies no actual T1–T3 expectation.

Review **every factual claim** against original PDF, not just mapped points.
Any unresolved factual error, unsupported addition or unclear judgement blocks a
Summary quality pass even with complete coverage and correct locations. Also
assess language, readability, organisation, relevance, repetition, selected detail
and explicit omission notices. A located excerpt only verifies location.
Store per-case claim judgments, coverage, defects and evidence separately from
extraction success. Stopped/empty/malformed Summary cannot pass content quality.

## Cards, Quiz and contributing-reference counting

Unit = one full card or question: review the card front and its premises plus
answer, or question stem/premises, relevant option assertions, correct unambiguous
key and explanation. Judge correctness and combined source support for that whole
unit, including whether distractors are appropriately false in the stated context.
Report all returned, displayed usable, omitted and rejected items/counts/notices.
Ordinary ten-item displayed usable sets are reviewed in full. For a larger valid
set select exactly the first ten displayed usable items in preserved original
response order, before quality inspection. Retain immutable response revision/IDs
and original-to-displayed position mapping; record every rejected/omitted item
separately, including its original position when available. “Usable” is the app's
displayed accepted set, never an evaluator's quality filter. Never replace an item
after quality review or choose easier/better items. Smaller valid nonempty displayed
sets use all displayed items.
Malformed output, zero usable items or controlled stops are not successful smaller
sets. Rejected/omitted items remain in the defect record and never get padded away.

Use the **same selected items** for correctness, source support and joint results.
For each selected item inspect **every displayed contributing page/excerpt** and
verify physical location/text against original PDF, then judge combined semantic
support for all required claims. An item has support success only if its contributing
locations verify and its passages together support the full-item claims above,
including front/stem premises and relevant option assertions, answer/key/explanation.
A multi-passage item counts once in the item denominator, not once per passage.
Also report locations checked/total and each failure: **every displayed location
must verify**, including locations on unselected items in a larger set. Extra
correct passages cannot cancel a false location or missing combined support.
Any unresolved counting ambiguity blocks freeze/scoring until fixed, never inferred
from a favorable output.

For n selected items, correctness, support and same-item joint each need ≥9/10
when n=10, or n/n when n<10. Joint succeeds only when both correctness and support
succeed on that same item. Report three independent numerators/denominators per
case, plus the all-displayed-location check and defects; no cross-case pooling.

| Example | Correctness | Support | Joint | Quality outcome |
| --- | --- | --- | --- | --- |
| Same one fails both, ten selected | 9/10 | 9/10 | 9/10 | Thresholds met only; unresolved defects/location failures still prevent acceptance |
| Different items fail the two checks | 9/10 | 9/10 | 8/10 | Fail |
| Valid seven, all pass | 7/7 | 7/7 | 7/7 | Thresholds met; record actual reduced count/notices and all locations |
| Valid seven, one incorrect | 6/7 | 7/7 | 6/7 | Fail |
| One item has three passages, one false location | As reviewed | Item fails support | Item fails joint | All-location requirement fails regardless of aggregate score |
| Zero/malformed/stopped | Not a passing denominator | Not a passing denominator | Not a passing denominator | Quality failed/blocked; failure handling scored separately |

Numeric passes never waive known defects. Record each defect, severity/impact,
affected case/configuration/source map, required fix and regression/manual retest,
owner, evidence and resolution. Keep original failure and first output, append fix/
retest results; do not replace samples. Prompt/schema/parser/model/configuration or
source/scope changes require a new protocol revision, affected rechecks and any
necessary re-pilot before claiming post-pilot freeze. No automatic repair/retest is
introduced. Unresolved pilot defects block dependent full scoring.

## SM-6 timing comparison — draft task SM6-v0.1

Freeze an equivalent manual/app task after pilot, **before** full outputs: same
permitted source revision, language, Summary level, five/ten source expectations,
required card/Quiz item count/content scope and factual/source review rubric.
For each [full case](cases.json), bind a versioned manual task and app task plus
provisional target. Current task details and target are unresolved; no numerical
savings target is invented before pilot calibration. The post-pilot SM-6 freeze
record must fill these explicit currently **unresolved** fields: target metric,
units (for example seconds or percentage), exact calculation/formula and direction,
provisional target value, per-task denominator/baseline, aggregation across cases/
participants (including weighting), and treatment of failures/incomplete tasks,
interruptions and unmatched tasks. Bind this record's revision per case; no metric,
aggregation or target may be selected after viewing full results.

Manual task starts when the participant begins source reading/preparation for the
specified deliverable and stops when the deliverable and required original-PDF
review/corrections are complete, or at recorded abandonment. App task starts with
source selection/current acknowledgement/preparation for the same deliverable and
stops after generation, original-PDF reading/review, corrections and necessary
practice/recovery required by that task, or abandonment. Count all reading, setup
needed for that task, review, manual corrections, failures, waiting, approved
retries and recovery; record interruptions and elapsed plus active time separately.
Prerequisite Summary effort for cards/Quiz is recorded and attributed by an explicit
frozen allocation rule; never omit it to favor app effort. No rule is calibrated
against full results. Failed/incomplete tasks stay failed/incomplete with time spent.

Record participant familiarity, prior exposure to source/answers, manual/app order,
order rationale/counterbalancing, environment/device/platform/setup and differences,
start/stop timestamps, item/point counts, interruption rule, corrections and failure
counts. Pilot must resolve concrete comparable deliverables, allocation/order rules
and target before freeze. No participant identity/private source enters ordinary logs.

Usefulness/friction form per task: participant's usefulness rating (1–5 with reason),
observed friction/event, correction type/count and time, recovery action/time, and
whether the deliverable was usable. Keep these observations separate from accuracy/
support results. Compare equivalent complete tasks only under declared rules while
retaining failures and limits. Generation latency proves neither preparation savings
nor retention, exam performance or learning gain; pilot alone proves none of them.

## Execution/report boundary

The manifest has exactly 12 new separate-session Summary cases, six cards and six
Quiz cases. Cards/Quiz have no detail variants; their prerequisite Summary detail
is fixed `brief` in the manifest, not an extra quality case. Each uses a fresh case
session and explicitly generated content; no pilot reuse or replacement samples.
Initial generation inventory: 12 Summary-case calls plus six fresh card sessions
(each one prerequisite Summary + one Flashcards call) plus six fresh Quiz sessions
(each one prerequisite Summary + one Quiz call) = **36 initial full-evaluation
attempts**, plus **three pilot attempts**. This is an inventory, not a batch or
approval. Verified per-attempt/aggregate maximum cost and remaining-allowance
calculation are unresolved; include existing charges/holds and failures/manual
retests in the same lifetime budget. US$0.35 reservations are ceilings, not actual
costs; 36 × US$0.35 is not a verified cost estimate or automatic authority, and
reservation arithmetic must not be used to increase/reset the US$5 limits. Pilot
approval authorizes neither full-case nor prerequisite attempts. Each needs a
separately scoped approval binding case/attempt IDs and exact verified bounds.

The full matrix, actual SM-6 comparison and affected regression/real-device/UJ-1
checks are later work. The same correctness/support rubric applies to the saved
demo, reported distinctly; existing exact-demo approval and Camilla's personal
final-PDF approval requirement remain unchanged.
