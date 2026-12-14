# Quiz07 - source-based quality review

Date: 14 December 2026. Reviewer: Codex, at the owner's request. **Agent review completed; owner factual acceptance and full-item quality approval remain pending.** No new API calls or credential access.

## Evidence and scope

Reviewed the unchanged ten-item accepted Quiz from run `t1-practice-1797281332576647000` against the original six-page pilot PDF. All items were selected in their original order before quality inspection; none was omitted, replaced or repaired.

- Source SHA-256: `60e8e03ef19f8f325c0c99aa268ed7de3666e22bf6ac08a2ad5d0ae59e2da363`.
- Result SHA-256: `a112eeb3a8d55491152d1908cdecea6edce75087316df3e6f848656c11bc5a79`.
- Read all six original pages visually using local PDFKit renders and extracted text using the installed pypdf. Checked every original candidate reference, accepted highlight and displayed context against the physical PDF page.
- Detailed questions, answer text, excerpts, proposed wording and page renders are retained in the existing ignored private evidence area. They are not copied into public documentation or the saved demonstration.

## Verified results

| Check | Result | Meaning |
| --- | --- | --- |
| Initial / displayed / omitted items | 10 / 10 / 0 | Complete existing output reviewed; no sample substitution or refill. |
| Answer keys against the PDF | 10/10 | Each selected answer agrees with the source in the stated context. |
| Displayed locations and original quotations | 10/10 | Every physical page and verbatim excerpt matches the original PDF. |
| Accepted highlights and surrounding context | 10/10 | Highlight equals original candidate quotation; displayed context exists in the PDF. |
| Alternatives | Four distinct alternatives per question | Structure confirmed; this alone does not prove all distractor assertions. |
| Whole-item review | Seven verified without the reservations below; three need clarification | Not three incorrect keys; uncertainty concerns claims in explanations and distractors. |
| Formal correctness / support / same-item joint scores | Unresolved | The protocol includes all relevant option assertions and explanations; unclear judgments are not counted as passes. |

| Item | Physical page | Key | Location | Whole-item finding |
| --- | --- | --- | --- | --- |
| question-1 | 1 | Verified | Exact | No reservation found. |
| question-2 | 1 | Verified | Exact | F1: explanation makes a broader claim about other data labels than the PDF establishes. |
| question-3 | 2 | Verified | Exact | No reservation found. |
| question-4 | 2 | Verified | Exact | F2: explanation groups all distractors under one category too broadly. |
| question-5 | 4 | Verified | Exact | Read both highlighted passage and displayed surrounding lists. |
| question-6 | 3 | Verified | Exact | Source-relative check, not independent validation of the source's historical simplifications. |
| question-7 | 4 | Verified | Exact | F3: PDF does not establish the approval rule asserted in one distractor; blanket dismissal is unsupported. |
| question-8 | 5 | Verified | Exact | The key is supported by displayed preceding context; highlight alone is not sufficient. |
| question-9 | 5 | Verified | Exact | Supporting comparison is present in displayed context. |
| question-10 | 5 | Verified | Exact | No reservation found. |

## Findings and required follow-up

F1-F3 concern explanation precision, not a discovered wrong answer key. Restrict each explanation to what the source actually establishes; clarify or replace an unsupported distractor where necessary. Preserve the original output. Any editorial correction must be a separate revision, reviewed against the PDF and distinguished from actual first-output results. No prompt, application code, stored answer or source was changed in this review.

The counting/quality rules in [the draft protocol](protocol.md#cards-quiz-and-contributing-reference-counting) apply to the **whole item**, including premises, relevant options and explanations. Key correctness and exact text location alone therefore do not establish a full-case PASS. Owner acceptance and resolution of these three findings remain outstanding; do not waive them using the 9/10 threshold or invent a full-item score.

Additional observations: readable Bokmål; predominantly recognition/factual questions; answer positions A=2, B=5, C=3, D=0. Position imbalance is an observation, not a failed adopted balancing requirement. No learning benefit or preparation-time saving is established.

## Remaining scope

This existing six-page Bokmål pilot is not a replacement for any full-evaluation case. Owner factual review/acceptance, actual built-app Quiz practice, Flashcards, remaining pilot/calibration, protocol freeze, full quality/effort matrix and existing platform/accessibility evidence remain incomplete. Story 4.8/4.9 remain in review, not done.

The review made zero API calls and changed no ledger, reservation, key or permanent call claim. The last live-test state remains seven calls used, zero remaining; known cost USD0.0169738 and no holds. Any later paid attempt requires separate explicit authority.
