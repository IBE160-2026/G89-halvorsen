# Requirement evidence inventory — 12 December 2026

Canonical wording and owning stories are copied from [epics](../_bmad-output/planning-artifacts/epics.md). This is the complete active inventory: 42 FR, 5 NFR, 31 AR, 4 SR, 9 EV, 25 UX-DR (116 total); retired FR-16/20/22/23 are excluded. Status describes the whole obligation, not whether a local implementation exists. `unverified` means partial scoped proof with missing mandatory observations; `blocked` means a prerequisite prevents completion. No broad readiness PASS is implied. Machine-readable equivalent: [requirements.json](requirements.json).

Each evidence record is digest-bound in [identity.json](identity.json); per-requirement JSON bindings reproduce those digests. Index date is not an execution revision. Exact execution commits are explicitly unknown here; dated baseline/image/file identities retained in the original sanitized records remain authoritative for their own scope.

## FR-1

**Upload a study document.** Accept text-based academic PDFs, such as notes, slides, articles and compendia. Reject unsupported formats, damaged files and files without usable text with a detected reason and next step. No-text errors must not claim every such file is a scan.

Owners: 4.1, 4.2, 4.3, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-1-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-1-verification-2026-12-09.md), [story-4-2-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md), [story-4-3-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-3-verification-2026-12-09.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-2

**Reuse the uploaded PDF.** Switching learning functions requires no new upload.

Owners: 4.3, 4.5, 4.6, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-3-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-3-verification-2026-12-09.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-3

**Retain content and progress.** Function switches preserve generated content and practice progress. Quiz resumption follows FR-13; card answer visibility follows FR-31.

Owners: 2.2, 2.3, 3.2, 3.3, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-2-2-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-2-verification-2026-12-06.md), [story-2-3-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-3-verification-2026-12-06.md), [story-3-2-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-2-verification-2026-12-07.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-4

**Choose output language.** Before generation, select Bokmål or English independently of source language. The choice applies to every learning function for this session; excerpts remain in their original language.

Owners: 1.2, 1.3, 1.4, 2.1, 3.1, 4.5, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-2-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-2-verification-2026-12-03.md), [story-1-3-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md), [story-1-4-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md), [story-2-1-verification-2026-12-05.md](../_bmad-output/implementation-artifacts/story-2-1-verification-2026-12-05.md), [story-3-1-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-1-verification-2026-12-07.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-5

**Choose summary detail.** Before generation, select Brief (main points/key concepts) or Detailed (fuller explanations and relevant source-grounded examples). Keep that level for the session; it affects neither cards, quiz questions nor wrong-answer explanations.

Owners: 1.2, 1.3, 1.4, 4.5, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-2-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-2-verification-2026-12-03.md), [story-1-3-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md), [story-1-4-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-6

**Read a structured summary.** Present headings, key concepts and explanations at the selected level. Keep one summary variant in the session.

Owners: 1.2, 1.4, 4.5, 4.6, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-2-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-2-verification-2026-12-03.md), [story-1-4-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-7

**Recall before revealing.** Show one card at a time with a term/question on the front and answer on the back. Clicking flips it; every newly displayed card starts on the front.

Owners: 3.1, 3.2, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-3-1-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-1-verification-2026-12-07.md), [story-3-2-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-2-verification-2026-12-07.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-8

**Test understanding.** Normally produce ten document-based questions, each with four alternatives and one correct answer. Reduced counts follow FR-28/FR-37.

Owners: 2.1, 2.2, 4.5, 4.6, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-2-1-verification-2026-12-05.md](../_bmad-output/implementation-artifacts/story-2-1-verification-2026-12-05.md), [story-2-2-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-2-verification-2026-12-06.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-9

**Explain incorrect answers.** After confirmation, show correct/incorrect feedback immediately. Wrong answers reveal the correct option, a short explanation of the mistake and correct answer, and source access.

Owners: 2.1, 2.2, 4.5, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-2-1-verification-2026-12-05.md](../_bmad-output/implementation-artifacts/story-2-1-verification-2026-12-05.md), [story-2-2-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-2-verification-2026-12-06.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-10

**Report the result.** A completed quiz with N ≥ 1 questions and C correct answers shows C, 100 × C / N percent and its incorrectly answered questions. Use actual set size and that attempt's confirmed answers; reviewing does not change the result.

Owners: 2.3, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-2-3-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-3-verification-2026-12-06.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-11

**Inspect references.** Display filename, physical page and a short original-language excerpt. Generated translations/paraphrases do not replace the original excerpt.

Owners: 1.2, 1.5, 2.2, 3.2, 4.6, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-2-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-2-verification-2026-12-03.md), [story-1-5-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-5-verification-2026-12-04.md), [story-2-2-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-2-verification-2026-12-06.md), [story-3-2-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-2-verification-2026-12-07.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-12

**View sources in a sidepanel.** Show those fields and highlight the excerpt. Closing preserves position/progress, including a revealed card answer. No PDF viewer, direct page navigation or highlighting inside the PDF is required.

Owners: 1.5, 2.2, 3.2, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-5-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-5-verification-2026-12-04.md), [story-2-2-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-2-verification-2026-12-06.md), [story-3-2-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-2-verification-2026-12-07.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-13

**Resume an unfinished quiz.** Returning from another function or closing View source preserves the same position and previous answers.

Owners: 2.2, 2.3, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-2-2-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-2-verification-2026-12-06.md), [story-2-3-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-3-verification-2026-12-06.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-14

**Use one active PDF.** A session contains one PDF and fixed output choices, not multiple documents or variants.

Owners: 1.3, 1.4, 4.2, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-3-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md), [story-1-4-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md), [story-4-2-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-15

**Confirm New session.** Provide New session as the single explicit action for ending the current session, including when the student is finished or wants different PDF/output choices. Changing the document, language or level requires this confirmed flow. Explain that the active PDF, content and progress will be lost and request confirmation. The original device file is unaffected. Apply the shared session rules below; starting another session is optional.

Owners: 1.3, 1.4, 2.2, 3.2, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-3-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md), [story-1-4-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md), [story-2-2-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-2-verification-2026-12-06.md), [story-3-2-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-2-verification-2026-12-07.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-17

**Explain temporary sessions.** State that reload/closing ends the session. A fresh load restores no PDF, generated content or practice progress. A guaranteed reload/closing warning is not required.

Owners: 1.3, 1.4, 1.6, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-3-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md), [story-1-4-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md), [story-1-6-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-6-verification-2026-12-04.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-18

**Ignore ended-session results.** Late results must neither repopulate an ended session nor appear in another session.

Owners: 1.3, 1.4, 2.2, 3.2, 4.2, 4.6, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-3-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md), [story-1-4-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md), [story-2-2-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-2-verification-2026-12-06.md), [story-3-2-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-2-verification-2026-12-07.md), [story-4-2-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-19

**Continue to Quiz.** Provide navigation from Summary to the existing Quiz function, preserving any current attempt. Do not create a separate post-summary question set or mode.

Owners: 2.2, 2.3, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-2-2-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-2-verification-2026-12-06.md), [story-2-3-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-3-verification-2026-12-06.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-21

**Start a new session for different choices.** Changing language or summary level uses the same confirmed New session flow as changing the document. Return to ordinary startup and select the PDF, language and level again, even for the same file.

Owners: 1.3, 1.4, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-3-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md), [story-1-4-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-24

**Confirm an answer.** Present one question at a time. Selection shows no feedback until explicit confirmation; confirmed answers stay locked for that attempt.

Owners: 2.2, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-2-2-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-2-verification-2026-12-06.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-25

**Navigate and follow progress.** After feedback, Next question advances. Show current/actual-total progress; earlier questions and confirmed answers remain reviewable and locked.

Owners: 2.2, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-2-2-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-2-verification-2026-12-06.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-26

**Review completion.** After completion, allow review of questions, answers, explanations and sources, including wrong answers.

Owners: 2.3, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-2-3-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-3-verification-2026-12-06.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-27

**Restart the same quiz.** Restart the same questions without generation, clearing answers/progress/result for a new attempt. No earlier-attempt history is required.

Owners: 2.3, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-2-3-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-3-verification-2026-12-06.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-28

**Prioritize question quality.** Produce fewer than ten with a notice when the source cannot support ten correct, varied questions. Do not pad with unsupported content or repetition.

Owners: 2.1, 2.2, 4.5, 4.6. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-2-1-verification-2026-12-05.md](../_bmad-output/implementation-artifacts/story-2-1-verification-2026-12-05.md), [story-2-2-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-2-verification-2026-12-06.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-29

**Adapt the question mix.** Use factual, understanding and simple-application questions as the material supports, without fixed percentages or additional modes.

Owners: 2.1, 4.5, 4.9. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-2-1-verification-2026-12-05.md](../_bmad-output/implementation-artifacts/story-2-1-verification-2026-12-05.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [readiness.md](../evaluation/epic-4/readiness.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-30

**Prioritize card quality.** Normally produce ten cards, fewer with a notice when the source cannot support ten. Cover central concepts, definitions and relationships without unnecessary repetition; every answer is document-grounded and cited.

Owners: 3.1, 3.2, 4.5, 4.6. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-3-1-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-1-verification-2026-12-07.md), [story-3-2-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-2-verification-2026-12-07.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-31

**Navigate and resume cards.** Provide forward/back and current/actual-total counts. Returning from Summary or Quiz keeps the position and shows the front.

Owners: 3.2, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-3-2-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-2-verification-2026-12-07.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-32

**Show sources after recall.** Source references appear only on the back with the answer.

Owners: 3.2, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-3-2-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-2-verification-2026-12-07.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-33

**Repeat the same cards.** At the end, restart the same set at the first card's front without generation. No mastery ratings or advanced tracking are required.

Owners: 3.2, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-3-2-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-2-verification-2026-12-07.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-34

**Separate location from support.** A page/excerpt match establishes location, not factual correctness or semantic support. Do not label it factual verification.

Owners: 1.2, 1.5, 2.1, 3.1, 4.3, 4.6, 4.9. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-2-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-2-verification-2026-12-03.md), [story-1-5-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-5-verification-2026-12-04.md), [story-2-1-verification-2026-12-05.md](../_bmad-output/implementation-artifacts/story-2-1-verification-2026-12-05.md), [story-3-1-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-1-verification-2026-12-07.md), [story-4-3-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-3-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [readiness.md](../evaluation/epic-4/readiness.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-35

**Cite supporting passages.** Interpretations, simplifications and paraphrases cite original supporting wording. Where several passages contribute, provide their separate inspectable references.

Owners: 1.2, 1.5, 2.1, 3.1, 4.5, 4.6. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-2-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-2-verification-2026-12-03.md), [story-1-5-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-5-verification-2026-12-04.md), [story-2-1-verification-2026-12-05.md](../_bmad-output/implementation-artifacts/story-2-1-verification-2026-12-05.md), [story-3-1-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-1-verification-2026-12-07.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-36

**Withhold invalid summary references.** Check cited pages and excerpts. Missing/invalid pages, empty/missing excerpts and excerpts not verifiable on the cited page cannot be published as valid references. Any invalid reference withholds the entire new summary; show an error and manual Try again. Do not regenerate automatically.

Owners: 1.2, 1.3, 1.4, 4.6, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-2-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-2-verification-2026-12-03.md), [story-1-3-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md), [story-1-4-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-37

**Deliver usable items only.** In an otherwise structurally valid set, omit an entire card/question if any reference is unverifiable, even alongside valid references. Deliver a nonempty valid subset with a notice and actual count; this is a usable result. Zero usable items means error and manual Try again. Do not fill the set automatically. Malformed structures follow NFR-3.

Owners: 2.1, 2.2, 3.1, 3.2, 4.6, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-2-1-verification-2026-12-05.md](../_bmad-output/implementation-artifacts/story-2-1-verification-2026-12-05.md), [story-2-2-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-2-verification-2026-12-06.md), [story-3-1-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-1-verification-2026-12-07.md), [story-3-2-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-2-verification-2026-12-07.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-38

**Use reliable extracted material.** Use ordinary text and simple table/figure content only when reliably extracted and interpretable with source support. Never reconstruct information available only in an unreadable image.

Owners: 4.1, 4.3, 4.5, 4.6, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-1-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-1-verification-2026-12-09.md), [story-4-3-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-3-verification-2026-12-09.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-39

**Show processing and failure status.** Display a loading indicator and the operation actually running: Checking PDF, Extracting text, Generating summary, Generating flashcards or Generating quiz. End the indicator on completion/failure. Use no artificial percentage or implication that all functions generate automatically.

Owners: 4.2, 4.6, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-2-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-40

**Disclose text-scope omissions.** Generate study material from readable, source-verifiable PDF text even when images, figures or tables cannot be interpreted. Where observable evidence indicates content may not have been included, show a short nonblocking notice naming only the known limitation and affected physical pages where known. Never infer excluded information or imply complete-PDF coverage.

Owners: 4.3, 4.6, 4.7, 4.9. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-3-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-3-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [readiness.md](../evaluation/epic-4/readiness.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-41

**Stop on insufficient or unreliable text.** Stop generation when insufficient usable text remains for meaningful source-grounded study material, or concrete extraction failures make the retained main text unusable or its meaning unreliable. Explain the detected problem and offer applicable manual retry or another PDF through New session. Missing graphical/table content, unknown full-PDF coverage, generic parser warnings or a plain/layout difference alone do not require rejecting the whole PDF. Verify operational stop criteria in Architecture; detection of every omission is not promised.

Owners: 4.3, 4.7, 4.9. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-3-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-3-verification-2026-12-09.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [readiness.md](../evaluation/epic-4/readiness.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-42

**Run a labelled key-free demo.** Supply one shareable predefined PDF and saved summaries at both levels plus card/quiz sets in both languages. Startup selects the session's language/level; load only matching saved content. Different choices require New session. Core learning/source flows run from README without private keys or paid accounts. Label playback as demo; own PDFs/fresh generation require live mode. Explain unsupported actions. Apply the same content/source rubric to demo content and validate live integration separately.

Owners: 1.1, 1.2, 1.6, 2.1, 3.1, 3.3, 4.10. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-2-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-2-verification-2026-12-03.md), [story-1-6-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-6-verification-2026-12-04.md), [story-2-1-verification-2026-12-05.md](../_bmad-output/implementation-artifacts/story-2-1-verification-2026-12-05.md), [story-3-1-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-1-verification-2026-12-07.md).

Approved saved playback and matching variants have scoped automated and owner functional evidence; unreported human source/content rubric acceptance and current64-image parity remain unverified. Live integration is evaluated separately and cannot be inferred from saved output.

Action: Camilla: complete the unreported original-PDF factual/support review of saved outputs; packaging owner: verify current64-image parity after an approved offline/public-dependency build path. Retain independent key-free native instructions and existing scoped saved checks.

## FR-43

**Reject password-required PDFs.** Reject before generation with a message naming the password problem and suggesting another file. Provide no password-entry or unlocking workflow.

Owners: 4.1, 4.2, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-1-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-1-verification-2026-12-09.md), [story-4-2-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-44

**Explain external processing.** Before first generation, visibly explain that extracted PDF text goes to an external AI service. Tell students to exclude sensitive personal data, confidential material and content not permitted for external sharing. A privacy-policy-only notice is insufficient.

Owners: 1.4, 4.5, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-4-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-45

**Require current-upload acknowledgement.** Block every extracted-content transfer to external AI, including external checks, until active acknowledgement of FR-44. Each accepted upload requires it, even for the same file. Function switches and manual retries in the same session reuse it; an ended session does not.

Owners: 1.3, 4.2, 4.5, 4.6, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-3-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md), [story-4-2-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## FR-46

**Support provider claims.** Claim no storage, no training use or automatic deletion only when documented and upheld by the selected service/configuration. App cleanup does not imply provider deletion. Verify terms and configuration before real transfer.

Owners: 4.5, 4.6, 4.8, 4.9, 4.10. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [readiness.md](../evaluation/epic-4/readiness.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## NFR-1

**Separate content from authority.** PDF/model content is study data and cannot change app rules, settings or actions. Give the model no shell, arbitrary-file or URL-fetch tools.

Owners: 1.1–1.3, 2.1, 3.1, 4.1, 4.5, 4.6. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-2-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-2-verification-2026-12-03.md), [story-1-3-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md), [story-2-1-verification-2026-12-05.md](../_bmad-output/implementation-artifacts/story-2-1-verification-2026-12-05.md), [story-3-1-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-1-verification-2026-12-07.md), [story-4-1-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-1-verification-2026-12-09.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## NFR-2

**Render untrusted content inertly.** Text, excerpts and filenames cannot execute HTML/scripts, load remote images automatically or trigger external requests. Safe headings, emphasis and lists are allowed.

Owners: 1.4, 1.5, 2.2, 2.3, 3.2, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-4-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md), [story-1-5-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-5-verification-2026-12-04.md), [story-2-2-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-2-verification-2026-12-06.md), [story-2-3-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-3-verification-2026-12-06.md), [story-3-2-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-2-verification-2026-12-07.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## NFR-3

**Validate generated structures.** Check required fields, types, lengths, four-option structure, answer keys and app-owned source locations. Reject malformed replies as a whole using shared failure rules. FR-37 filtering applies only to otherwise valid structure.

Owners: 1.2, 2.1, 3.1, 4.1–4.6. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-2-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-2-verification-2026-12-03.md), [story-2-1-verification-2026-12-05.md](../_bmad-output/implementation-artifacts/story-2-1-verification-2026-12-05.md), [story-3-1-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-1-verification-2026-12-07.md), [story-4-1-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-1-verification-2026-12-09.md), [story-4-2-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md), [story-4-3-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-3-verification-2026-12-09.md), [story-4-4-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-4-verification-2026-12-09.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## NFR-4

**Protect credentials.** Keep private credentials out of PDF/model content, browser-delivered code and exposed errors/payloads. Apply content/rendering boundaries to demo content too.

Owners: 1.1, 1.6, 4.1, 4.4, 4.5, 4.6. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-6-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-6-verification-2026-12-04.md), [story-4-1-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-1-verification-2026-12-09.md), [story-4-4-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-4-verification-2026-12-09.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## NFR-5

**Bound working data.** No permanent history of ordinary PDFs, extracted text or generated content. Confirmed New session removes app-owned working copies; other ended sessions have an Architecture-defined/tested cleanup deadline. Exclude study material from ordinary app/SDK/error logs. Deliberately saved permitted evaluation/demo evidence has separate owner, access and review/deletion conditions. Provider retention follows FR-46.

Owners: 1.3, 1.4, 1.6, 3.3, 4.1–4.4, 4.6–4.10. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-3-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md), [story-1-4-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md), [story-1-6-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-6-verification-2026-12-04.md), [story-4-1-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-1-verification-2026-12-09.md), [story-4-2-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md), [story-4-3-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-3-verification-2026-12-09.md), [story-4-4-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-4-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [readiness.md](../evaluation/epic-4/readiness.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-1

(AD-1; dependency rules): Implement a client-server modular monolith with one FastAPI state owner and one React session/startup controller. Views dispatch through a typed API client; routes delegate to services. Only services compose storage, PDF supervision, adapters, validation and cost controls. Adapters return data without mutating state/publishing. Pure contracts perform no I/O or service/bootstrap imports; the extraction child imports only extraction/pure IPC contracts. No database, Redis, object store or generic orchestration framework is required.

Owners: 1.1, 1.3, 1.4, 4.1, 4.4–4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-3-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md), [story-1-4-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md), [story-4-1-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-1-verification-2026-12-09.md), [story-4-4-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-4-verification-2026-12-09.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-2

(AD-2): Extract once per session into immutable original physical-page text and a separate retained generation scope. Backend memory owns fixed choices/acknowledgement and opaque identity; each browser tab holds its accepted content/practice in React memory. Reload/close/backend restart restore no workspace. Keep the browser File only through required preparation/manual recovery; release it on accepted extraction, rejection or ending. Release backend raw/spooled uploads and parser handles on every outcome; preserve the device file.

Owners: 1.2, 1.3, 4.1–4.3, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-2-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-2-verification-2026-12-03.md), [story-1-3-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md), [story-4-1-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-1-verification-2026-12-09.md), [story-4-2-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md), [story-4-3-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-3-verification-2026-12-09.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-3

(AD-3): Confirmed New session synchronously invalidates/clears browser identity/content/progress and returns empty startup. Backend ending is idempotent and invalidates before cancellation/deletion, including task-held copies. Unknown/ended identities cannot reconstruct state. An unreachable cleanup request cannot restore the browser session. Check current acknowledgement before transfer and current session/attempt before publication.

Owners: 1.3, 1.4, 4.2, 4.6, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-3-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md), [story-1-4-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md), [story-4-2-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-4

(AD-3): Relevance belongs to preparation/function attempts, not the currently selected tab. Navigation/source opening must not cancel valid work, erase accepted caches or force navigation when results publish. Explicit superseding attempts/cancellation/ending can invalidate work; late results cannot mutate a newer session. Stale output must still settle incurred cost.

Owners: 1.3, 2.2, 3.2, 4.6, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-3-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md), [story-2-2-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-2-verification-2026-12-06.md), [story-3-2-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-2-verification-2026-12-07.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-5

(AD-4): Keep pypdf plain provisional; verify retained-text policy using owned negative/boundary fixtures and representative PDFs. Reject unsupported/protected/password/damaged/fatal decoding/resource failures. Stop on insufficient meaningful text or meaning-affecting retained-text corruption/order errors that cannot be isolated. Missing graphical/table material alone does not block useful reliable text. Do not infer scans/blank pages from empty extraction, reject useful short material by an invented minimum, or treat generic diagnostics/plain-layout differences as failure proof.

Owners: 4.1, 4.3, 4.8, 4.9. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-1-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-1-verification-2026-12-09.md), [story-4-3-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-3-verification-2026-12-09.md), [readiness.md](../evaluation/epic-4/readiness.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-6

(AD-4): Preserve all physical-page slots, starting at 1. Isolate/exclude a demonstrated unsafe fragment/table, or whole page when that is the smallest reliably located boundary, from generation and source eligibility. Continue with remaining sufficient reliable text and evidence-based notices naming only observed classes/pages. No guessed table relationships, OCR, repair, automatic parser/mode switching/blending, universal detector promise, coverage percentage, demo whitelist or continue-anyway override.

Owners: 1.2, 4.3, 4.5, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-2-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-2-verification-2026-12-03.md), [story-4-3-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-3-verification-2026-12-09.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-7

(AD-4, AD-13): Validate each nonempty original-language excerpt on its cited physical page: exact matching first, then NFC plus collapsed whitespace only. No translation, compatibility folding, punctuation/hyphen/case/number edits or fuzzy matching. Resolve normalized matches back to original text segments on the backend; never apply unlabelled Python offsets directly in JavaScript. A location match does not prove semantic support.

Owners: 1.2, 1.5, 2.1, 3.1, 4.3, 4.6. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-2-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-2-verification-2026-12-03.md), [story-1-5-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-5-verification-2026-12-04.md), [story-2-1-verification-2026-12-05.md](../_bmad-output/implementation-artifacts/story-2-1-verification-2026-12-05.md), [story-3-1-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-1-verification-2026-12-07.md), [story-4-3-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-3-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-8

(AD-5): Use backend-owned HTTPX and Pydantic through OpenRouter with one fixed model and explicit upstream endpoint. Disable transport/application retries, provider/model fallback, tools, output repair/regeneration/refill. One explicit generation/manual-retry attempt allows one outbound generation request. Keys/routing are backend-only; failed live output cannot silently become demo content.

Owners: 4.5, 4.6, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-9

(AD-6): Gemini 3.5 Flash Lite (`google/gemini-3.5-flash-lite`, proposed `google-vertex/global`) is an evaluation candidate, not a finally verified model. Before separately authorised calls verify actual endpoint/account policies/settings, permissions, current-upload acknowledgement and all limits. Candidate failure returns to a coached choice without substitution or weakened evaluation. Dated advertised capabilities/prices and old trials do not establish current availability, quality or fit.

Owners: 4.5, 4.8, 4.9. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [readiness.md](../evaluation/epic-4/readiness.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-10

(AD-7): Supply the whole accepted retained original-language text with immutable app-owned physical-page markers on each explicit Summary/cards/Quiz attempt. Separate instructions from untrusted content. No RAG, retrieval, separate selection model/tool, chunk/synthesis calls or replacing sources with generated aids. Before transfer independently verify complete instructions/text/markers/schema, output/reasoning reservation, context and total cost; character counts do not prove tokens. Stop without cutting/selecting pages or extra calls if full input cannot fit.

Owners: 4.5, 4.6. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-11

(AD-8): Enforce inclusive backend limits of 10 MiB upload, 50 physical pages including empty/textless pages, and 100,000 retained-generation Unicode code points including whitespace. Frontend checks only assist. Never partially accept/truncate to fit. Busy rejects without a hidden queue. Generation has one total 120-second deadline from admission through response/source validation, not a timeout renewed per read; timeout withholds late output but does not prove provider billing stopped.

Owners: 4.1–4.3, 4.5–4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-1-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-1-verification-2026-12-09.md), [story-4-2-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md), [story-4-3-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-3-verification-2026-12-09.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-12

(AD-9): Preserve a project-wide US$5 model/API usage budget and `max_tokens=8192` per attempt. Verify reasoning/visible output semantics, fixed route and maximum US$0.30 input/US$2.50 output rates per million tokens before authorised tests; unverifiable/higher rates/missing required parameters stop without fallback. Configure/verify a separate project key's US$5 lifetime limit/no reset before live tests. No automatic increase or reset by session/reload/restart/schedule. Purchase fees/taxes are separate; no all-in guarantee is implied. If budget/output limits block the full matrix, report blocked cases for explicit user decision without shrinking quality/case requirements.

Owners: 4.4–4.6, 4.8, 4.9. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-4-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-4-verification-2026-12-09.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [readiness.md](../evaluation/epic-4/readiness.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-13

(AD-10): Server time owns a renewable 30-minute lease from last accepted contact/renewal. Check expiry before every access/renewal; never renew unknown/expired identities. Local text-free/provider-free heartbeats every 60 seconds are independent of clicks, best effort while hidden. Server work cannot renew itself; blur alone does not end a session. Check validity on wake/action before reuse and clear expired state. Suspended JavaScript is not promised timed erasure; no absolute four-hour cutoff is adopted.

Owners: 1.3, 1.4, 4.2, 4.6, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-3-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md), [story-1-4-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md), [story-4-2-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-14

(AD-10): Implement/verify a 30-second sweep and five-second cancellation/release target, leaving deletion margin within 31 minutes after last accepted contact while service operates. Include task/parser/upload copies. New session invalidates immediately rather than waiting for expiry. Verify scheduling/crash/cancellation and whole-system cleanup deadlines.

Owners: 1.3, 1.6, 4.1–4.3, 4.6, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-3-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md), [story-1-6-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-6-verification-2026-12-04.md), [story-4-1-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-1-verification-2026-12-09.md), [story-4-2-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md), [story-4-3-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-3-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-15

(AD-11): Start one fresh extraction-only Python child per attempt under asynchronous standard-library supervision, with fixed interpreter/worker and app-owned arguments. No shell, user-controlled commands/paths, pickle/shared session state, pool, external queue, credentials or provider access in the child. Parent owns child/attempt/deadline/uploads; validate complete current-attempt physical-page JSON, rejecting partial/malformed/failed/stale results. Bound complete result receipt before buffering/decoding and bound diagnostic drains without retaining raw source/PDF/stderr content; StreamReader.limit alone is insufficient.

Owners: 4.1, 4.2. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-1-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-1-verification-2026-12-09.md), [story-4-2-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-16

(AD-11, AD-16): Timeout/cancel must terminate, bound wait, asynchronously reap and close pipes/handles/copies. POSIX may escalate SIGTERM to SIGKILL; Windows terminate/kill both use TerminateProcess. Never depend on killed-child finally. Verify parent-loss detection, child lifetime and startup leftover cleanup, deleting only app-owned resources. No Unix-only signal/fork assumptions or thread-parser fallback.

Owners: 4.1, 4.2, 4.10. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-1-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-1-verification-2026-12-09.md), [story-4-2-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-17

(AD-12): Enforce separate total 30-second upload and 30-second child clocks, the latter including startup/transfer through complete result. Admit one shared heavy-work slot for upload/PDF OR generation, and at most two total reserved/active/awaiting-cleanup workspaces, without queue/eviction. Reserve workspace/slot atomically before unbounded body spooling; release only after child/tasks/copies clear. Controls/heartbeat/invalidation/cleanup remain responsive outside that slot and long-held session locks.

Owners: 1.3, 4.1, 4.2, 4.6, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-3-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md), [story-4-1-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-1-verification-2026-12-09.md), [story-4-2-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-18

(AD-12): Bound all original text, including excluded pages/whitespace, to 1,000,000 code points and received child JSON to 2 MiB UTF-8 before decode. Independently sample registered live-child RSS every 250 ms and stop at observed 256 MiB; sampling may overshoot and is not a hard cap. Handle child-exit races; unreadable monitoring of a running child fails the attempt. psutil is provisional; peak RSS/address-space limits/container limits do not substitute. Failures release failed-attempt resources and preserve unrelated valid content without truncation.

Owners: 4.1, 4.2, 4.3, 4.10. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-1-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-1-verification-2026-12-09.md), [story-4-2-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md), [story-4-3-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-3-verification-2026-12-09.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-19

(AD-13): Represent Summary as typed headings/paragraphs/lists/controlled emphasis and cards/Quiz as ordered typed records. Attach backend-verified original sources to each accepted Summary passage/item/explanation in the same complete response; separate passages remain inspectable and empty surrounding context is allowed. Models cannot own identity, filename, choices, counts, score or actions. Render inert components without HTML/CSS/Markdown interpretation, remote images, automatic links or model-directed actions; literal source code/markup stays plain text.

Owners: 1.2, 1.5, 2.1, 2.2, 3.1, 3.2, 4.6, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-2-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-2-verification-2026-12-03.md), [story-1-5-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-5-verification-2026-12-04.md), [story-2-1-verification-2026-12-05.md](../_bmad-output/implementation-artifacts/story-2-1-verification-2026-12-05.md), [story-2-2-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-2-verification-2026-12-06.md), [story-3-1-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-1-verification-2026-12-07.md), [story-3-2-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-2-verification-2026-12-07.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-20

(AD-13): Validate whole required shape/strict fields/types/lengths/four options/answer keys before source filtering. Malformed structures reject the entire reply; any invalid Summary reference withholds the whole new Summary. In otherwise valid card/Quiz sets, any invalid reference removes its entire item even beside valid references. Publish only a nonempty accepted subset with actual count/notice, or fail at zero. Publish accepted result/sources/notices atomically for the current attempt; preserve accepted state on failure and never auto-repair/refill.

Owners: 1.2, 2.1, 3.1, 4.6, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-2-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-2-verification-2026-12-03.md), [story-2-1-verification-2026-12-05.md](../_bmad-output/implementation-artifacts/story-2-1-verification-2026-12-05.md), [story-3-1-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-1-verification-2026-12-07.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-21

(AD-13): Practice, reveal/confirm, draft/locked answers, C/N scores, review/restart and View source operate on accepted memory records without generation or a separate source-content fetch. Preserve source-close versus function-return card visibility and current lease/wake gates. No PDF viewer/full-page download.

Owners: 1.5, 2.2, 2.3, 3.2, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-5-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-5-verification-2026-12-04.md), [story-2-2-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-2-verification-2026-12-06.md), [story-2-3-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-3-verification-2026-12-06.md), [story-3-2-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-2-verification-2026-12-07.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-22

(AD-14): Parent alone owns `.local/ai-study-buddy-costs/budget.json`, with known cost amounts and pending reservations only. Exclude study/session/filename/provider/user identifiers, prompts/text/content/progress, personal data/IP/timestamps/key fingerprints/credentials. Ignore the complete directory/lock/atomic sidecars in Git. Cost state survives ending/cleanup/reload/backend restart and cannot restore study history or silently reset/delete spending.

Owners: 1.6, 4.4, 4.6, 4.10. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-6-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-6-verification-2026-12-04.md), [story-4-4-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-4-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-23

(AD-14): Persist reservations atomically before transfer using exact or conservatively rounded-up amounts. Missing expected/corrupt/version-invalid state is not zero. Settle actual account charges even for failed/stale/ended attempts, release only reconciled unused amounts, and hold unknown settlement or block new live calls. Settlement cannot retain study task objects. Independently verify every billed dimension, full context, lifetime limits/usage/remaining allowance and settlement delay. US$0.35 is only a conditional seed if the verified conservative full bound fits, never authority to spend/increase limits. Reconcile documented account usage.cost rather than model text/upstream estimates. Demo requires no key/provider-budget check/cost-file initialisation; setup/reconciliation stays outside learning UI.

Owners: 4.4, 4.5, 4.6, 4.9. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-4-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-4-verification-2026-12-09.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [readiness.md](../evaluation/epic-4/readiness.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-24

(AD-15): Develop with Vite and one FastAPI process; native demo serves built frontend/API on host loopback and same origin with no separate Node runtime after build. Provide portable prerequisites/build/start instructions and verify API precedence/client routing with pinned versions. Cloning does not supply ignored dist files. No public launch, extra API workers, database/cache/proxy stack or remote image publication.

Owners: 1.1, 1.6, 3.3, 4.10. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-6-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-6-verification-2026-12-04.md).

Native clean-checkout Windows build/start and exact-pin same-origin API precedence remain unverified; current built-file digests observe local bytes only, not a historical execution/source match.

Action: Native platform verifier: execute the documented exact-pin clean-checkout build/start/stop on Windows and record platform/browser identities; preserve independent native setup and one loopback API owner.

## AR-25

(AD-15): Provide optional Docker delivery of the same app via one multi-stage Node/Vite-to-Python image/service, backend/built UI/approved demo assets, non-root runtime, exec/signal forwarding/init and verified bounded shutdown. Publish host loopback only; internal binding is separate. Docker is not required for native demo. Before context transfer/build caching, `.dockerignore` plus narrow COPY allowlists exclude private PDFs/extractions, .env/secrets, cost directory/sidecars, .git, logs and unrelated plans/caches. Gitignore/later-layer deletion is insufficient.

Owners: 1.6, 3.3, 4.10. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-6-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-6-verification-2026-12-04.md).

Current64-input optional image build/start/parity is unverified: cached bases exist, but existing BuildKit wrapper cannot enforce zero external metadata/dependency traffic. Historical63-input image evidence is scope-bound.

Action: Packaging owner + Camilla: authorize a narrowly reviewed public-dependency build path or separately approve enforced offline resolution; then build the exact64-input staged package and check current image startup, parity and lifecycle. No private mounts or provider authority follows.

## AR-26

(AD-15): Use ephemeral scratch (e.g. supported tmpfs), without ordinary study-data volumes; stopped container layers do not erase themselves. Verify stop/kill/restart/parent-loss cleanup. Later authorised live Docker use mounts the existing persistent project cost DIRECTORY outside image/layer so recreation does not reset spending. Demo needs no mount. Never run simultaneous native/container live instances for the same project; container/VM limits prove neither native parity nor hard child-RSS limits.

Owners: 1.6, 4.1, 4.2, 4.4, 4.10. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-6-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-6-verification-2026-12-04.md), [story-4-1-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-1-verification-2026-12-09.md), [story-4-2-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md), [story-4-4-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-4-verification-2026-12-09.md).

Current64-image stop/kill/restart/parent-loss lifecycle is unverified behind the offline-build blocker. The saved demo needs no cost mount; a later authorized live directory mount is not implemented by this package.

Action: Packaging owner: close current-image lifecycle evidence after the approved package build path; preserve ephemeral saved operation. If live Docker is later authorized, separately implement/verify persistent existing cost-directory ownership using owned numeric fixtures and prohibit simultaneous live owners.

## AR-27

(AD-15): Both delivery paths default to labelled saved playback of one separately approved shareable PDF, matching Brief/Detailed summaries and card/Quiz sets in both languages, under identical validation/source/UX rules. Build/start/health/core demo require no key, account, provider/token/budget call or cost-file initialisation, even when a host key exists. Missing/invalid variants, own PDFs and fresh-generation requests get honest information/errors without wrong variants, silent live fallback, app mode selector or key form. Private T1–T3 are not approved demo assets.

Owners: 1.1–1.6, 2.1, 3.1, 3.3, 4.7, 4.10. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-2-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-2-verification-2026-12-03.md), [story-1-3-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md), [story-1-4-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md), [story-1-5-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-5-verification-2026-12-04.md), [story-1-6-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-6-verification-2026-12-04.md), [story-2-1-verification-2026-12-05.md](../_bmad-output/implementation-artifacts/story-2-1-verification-2026-12-05.md), [story-3-1-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-1-verification-2026-12-07.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Default saved behavior has scoped approved-content evidence; current64-image equivalence remains unverified behind the offline-build blocker. No real live evaluation is required to establish key-free saved startup itself.

Action: Packaging owner: close current-image source/built-byte/startup parity once an approved build path is available; Camilla: complete missing human source/content acceptance for saved material. Preserve no-key/no-ledger startup and honest missing-variant behavior.

## AR-28

(AD-16): Target native macOS and Windows, plus optional Linux-container packaging on documented hosts/CPUs. Verify portable setup/build/start, both languages/levels, sources/ending/expiry, upload/IPC/RSS/cancel/forced-stop/parent-loss/temp cleanup on each native target, and numeric atomic-cost behaviour with content-free owned fixtures. Demo uses one API process/no autoreload; verify Windows Proactor subprocess support with exact pins. Baseline Windows development uses manual backend restart with Vite HMR until another path is verified. Set minimum OS/CPU/image support before support claims; native Linux is not an additional mandatory target.

Owners: 1.1, 1.6, 3.3, 4.1, 4.2, 4.4, 4.10. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-6-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-6-verification-2026-12-04.md), [story-4-1-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-1-verification-2026-12-09.md), [story-4-2-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md), [story-4-4-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-4-verification-2026-12-09.md).

Native Windows exact-pin setup, async subprocess/IPC/RSS/cancel/atomic file/lock/replace and cleanup evidence is absent. Current optional64-image parity/lifecycle also remains unverified.

Action: Native platform verifier: record actual Windows OS/CPU/browser and all required native checks; packaging owner: close only affected current-image checks after build authorization. Do not infer either platform from macOS/container results.

## AR-29

(AD-17): One Generate Summary action registers opaque workspace/attempt identity before body processing, uploads/checks bounded input and starts one tracked parent-owned preparation task. Parent owns raw copies before request handles close; source-ready follows complete source/resource validation and child/raw cleanup. Read-only local status polling starts no work/model calls. Only the still-current browser intent requests the initial Summary once; worker completion cannot trigger generation.

Owners: 4.2, 4.3, 4.6, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-2-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md), [story-4-3-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-3-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-30

(AD-17): Registration/admission starts the existing 30-second upload clock, including abandoned pre-body reservations. Retain preparation reservations until resources clear; keep parser/generation clocks distinct. If another job wins the slot after preparation, retain the accepted snapshot and require manual Try again, not queue/poll retries. Consume continuation once; backend rejects duplicate admission. Ending/expiry/reload invalidates continuations/polls; check relevance before mutation and acknowledgement/scope/context/cost before transfer. Saved loading must not pretend actual extraction/live AI work.

Owners: 4.2, 4.3, 4.6, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-2-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md), [story-4-3-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-3-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## AR-31

(bootstrap contract): Before dependent features, bootstrap owner pins runtime/package/image baselines/locks and launch/proxy/origin rules. Then backend contract owner publishes pure Pydantic API/model/result/child-IPC contracts, OpenAPI and generated frontend types, including untrusted candidates versus accepted results, lease wire clocks/units, phases/errors/lengths/schema versions and tooling. Use UTF-8 JSON/camelCase, app-owned opaque IDs, summary|flashcards|quiz, nb|en, brief|detailed, 1-based pages, backend code-point/byte/MiB units and original highlight segments. Freeze Quiz indexing/keys/source-error classes; update server/frontend/demo together. No independent latest or competing contracts.

Owners: 1.1–1.3, 1.6, 2.1, 3.1, 4.1–4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-2-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-2-verification-2026-12-03.md), [story-1-3-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md), [story-1-6-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-6-verification-2026-12-04.md), [story-2-1-verification-2026-12-05.md](../_bmad-output/implementation-artifacts/story-2-1-verification-2026-12-05.md), [story-3-1-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-1-verification-2026-12-07.md), [story-4-1-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-1-verification-2026-12-09.md), [story-4-2-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md), [story-4-3-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-3-verification-2026-12-09.md), [story-4-4-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-4-verification-2026-12-09.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## SR-1

(PRD shared rules): Cancel/Escape in New session preserves PDF, fixed choices, acknowledgement, accepted content and progress. Confirmation clears working state and returns ordinary empty startup; stopping there is valid. Starting later requires fresh PDF/settings/acknowledgement even for the same file. Cancelled/rejected later file selection must not restore ended content; original device files remain unchanged.

Owners: 1.3, 1.4, 2.2, 3.2, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-3-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md), [story-1-4-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md), [story-2-2-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-2-verification-2026-12-06.md), [story-3-2-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-2-verification-2026-12-07.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## SR-2

(PRD shared rules): Missing live setup, unavailable service, timeout, failed generation, invalid structure or no usable content ends processing with a detected reason and applicable setup/manual retry/another-PDF action. Preserve accepted active-session content/progress; no fabricated success or empty scored quiz.

Owners: 1.4, 2.2, 3.2, 4.3, 4.5–4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-4-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md), [story-2-2-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-2-verification-2026-12-06.md), [story-3-2-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-2-verification-2026-12-07.md), [story-4-3-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-3-verification-2026-12-09.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## SR-3

(PRD shared rules): Manual Try again alone authorises another failed-operation attempt. No automatic repeat/repair/refill; navigation and restarting accepted sets never generate. A nine-item accepted subset displays nine; eight questions with six correct scores 6/8 and 75%, listing two wrong questions.

Owners: 1.4, 2.2, 2.3, 3.2, 4.6, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-4-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md), [story-2-2-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-2-verification-2026-12-06.md), [story-2-3-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-3-verification-2026-12-06.md), [story-3-2-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-2-verification-2026-12-07.md), [story-4-6-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## SR-4

(PRD boundaries): Keep one temporary PDF/fixed output language/one Summary level and English UI. Exclude non-PDF input, accounts/login, synchronization, ordinary persistent history/reload recovery, learning plans, written-answer assessment, OCR/repair/advanced figure-table interpretation, advanced stats/gamification/adaptation/spaced repetition/mastery. Later language/level variants/browser persistence are not v1 commitments.

Owners: 1.3, 1.4, 2.3, 3.2, 4.3, 4.5, 4.7. Status: **unverified**. Evidence type: reused local synthetic/approved saved checks; exact dates/revisions inside linked records. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-1-3-verification-2026-12-03.md](../_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md), [story-1-4-verification-2026-12-04.md](../_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md), [story-2-3-verification-2026-12-06.md](../_bmad-output/implementation-artifacts/story-2-3-verification-2026-12-06.md), [story-3-2-verification-2026-12-07.md](../_bmad-output/implementation-artifacts/story-3-2-verification-2026-12-07.md), [story-4-3-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-3-verification-2026-12-09.md), [story-4-5-verification-2026-12-09.md](../_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md), [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Listed owning-story implementer + Camilla: reconcile this requirement against the linked scoped checks, record its missing native/manual or source evidence where applicable, and retest only affected behavior after changes. Real live proof applies only to clauses requiring actual external operation; saved-only behavior retains its own evidence boundary.

## EV-1

(SM-1, AD-6): Run 12 separate-session Summary cases: T1–T3 × Bokmål/English × Brief/Detailed; six card and six Quiz cases: T1–T3 × both languages. T1=10 pages, T2=24, T3=40 are local ignored test inputs, not upload limits/shareable assets. Parser pilots are not model/app evidence. Set expected readable/omission/stop outcomes before testing; controlled stops can pass failure handling, never content-quality scoring. Record blocked cases.

Owners: 4.8, 4.9. Status: **blocked**. Evidence type: plan + actual rejected live attempt (4.8); no full results. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [readiness.md](../evaluation/epic-4/readiness.md), [full-evaluation.md](../evaluation/epic-4/full-evaluation.md), [full-evaluation-results.json](../evaluation/epic-4/full-evaluation-results.json).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/operator: approve exact missing material/calls/costs after reconciliation; complete pilot/freeze and 4.9; EV-8 assignment and EV-9 observed UX remain separate blockers.

## EV-2

(manual protocol, AD-6): After the T1 evaluation pilot and before full scoring/viewing outputs, freeze five Brief native-readable original-PDF core points and ten Detailed eligible points. Brief covers all five; Detailed covers those five plus at least three additional points. Fix smaller-source lists/thresholds before scoring. Never derive expectations solely from parser output or drop missing expected points after viewing outputs. Report graphical/table omissions separately without full-PDF-coverage claims.

Owners: 1.2, 4.8, 4.9. Status: **blocked**. Evidence type: plan + actual rejected live attempt (4.8); no full results. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [readiness.md](../evaluation/epic-4/readiness.md), [full-evaluation.md](../evaluation/epic-4/full-evaluation.md), [full-evaluation-results.json](../evaluation/epic-4/full-evaluation-results.json).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/operator: approve exact missing material/calls/costs after reconciliation; complete pilot/freeze and 4.9; EV-8 assignment and EV-9 observed UX remain separate blockers.

## EV-3

(SM-1–SM-4): Review every Summary factual claim against original PDF; no unresolved factual error, unsupported addition or unclear judgment passes. Assess language/organization/relevance/repetition/detail. Per card case require at least 9/10 correct reviewed answers, all if smaller. Per Quiz case require at least 9/10 correct unambiguous keys, all if smaller. Every displayed source location must verify; per case require at least 9/10 reviewed supporting references, all if smaller, and the same threshold for joint answer-correctness/source-support on the same sampled item. Freeze sampling/counting; inspect each reference and combined support; report separate/joint/per-case results without pooling away failures.

Owners: 1.2, 2.1, 3.1, 3.3, 4.8, 4.9. Status: **blocked**. Evidence type: plan + actual rejected live attempt (4.8); no full results. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [readiness.md](../evaluation/epic-4/readiness.md), [full-evaluation.md](../evaluation/epic-4/full-evaluation.md), [full-evaluation-results.json](../evaluation/epic-4/full-evaluation-results.json).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/operator: approve exact missing material/calls/costs after reconciliation; complete pilot/freeze and 4.9; EV-8 assignment and EV-9 observed UX remain separate blockers.

## EV-4

(SM-5): Verify wrong-answer feedback, navigation/results/review/restart, cancelled/confirmed New session, empty startup without another upload, fresh acknowledgement, manual retry, late results, invalid structure/source and unusable PDF cases. Verify key-free demo and live separately. Fix/retest known defects despite numeric quality passes; apply current FR-40/FR-41 rather than obsolete prototype blocking conditions.

Owners: 2.2, 2.3, 3.2, 3.3, 4.1–4.3, 4.6–4.9. Status: **blocked**. Evidence type: plan + actual rejected live attempt (4.8); no full results. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [readiness.md](../evaluation/epic-4/readiness.md), [full-evaluation.md](../evaluation/epic-4/full-evaluation.md), [full-evaluation-results.json](../evaluation/epic-4/full-evaluation-results.json).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/operator: approve exact missing material/calls/costs after reconciliation; complete pilot/freeze and 4.9; EV-8 assignment and EV-9 observed UX remain separate blockers.

## EV-5

(SM-6): Compare equivalent manual/app-assisted tasks including review/correction/failures; freeze tasks and provisional time target after the T1 pilot before full evaluation. Record usefulness/corrections and familiarity/order effects without claiming achieved savings or learning gains before evidence.

Owners: 4.8, 4.9. Status: **blocked**. Evidence type: plan + actual rejected live attempt (4.8); no full results. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [readiness.md](../evaluation/epic-4/readiness.md), [full-evaluation.md](../evaluation/epic-4/full-evaluation.md), [full-evaluation-results.json](../evaluation/epic-4/full-evaluation-results.json).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/operator: approve exact missing material/calls/costs after reconciliation; complete pilot/freeze and 4.9; EV-8 assignment and EV-9 observed UX remain separate blockers.

## EV-6

(PRD/addendum, AD-6): Record model/provider/prompt/schema/parser/configuration revisions and permitted first outputs, failures, omissions, defects, corrections and affected retests. Apply the same content/source rubric to saved demo separately from live. Select samples before review. Original-PDF checks include known figure-loss examples T2 p12/T3 p30; previous parser/source probes neither finalise candidates nor prove app isolation/quality.

Owners: 1.2, 2.1, 3.1, 3.3, 4.8–4.10. Status: **blocked**. Evidence type: plan + actual rejected live attempt (4.8); no full results. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [readiness.md](../evaluation/epic-4/readiness.md), [full-evaluation.md](../evaluation/epic-4/full-evaluation.md), [full-evaluation-results.json](../evaluation/epic-4/full-evaluation-results.json).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/operator: approve exact missing material/calls/costs after reconciliation; complete pilot/freeze and 4.9; EV-8 assignment and EV-9 observed UX remain separate blockers.

## EV-7

(FR-44–FR-46, addendum): Verify material permissions separately for local/API/demo/repository evidence, and actual provider/account retention/training/sharing/deletion/region/access/payment settings before real transfer. Permitted saved evaluation/demo evidence has an owner, allowed uses/access and review/deletion conditions, outside ordinary app/SDK/error logs. App cleanup never promises provider deletion; current planning creates no account/key/spending authority.

Owners: 1.2, 3.3, 4.5, 4.8–4.10. Status: **blocked**. Evidence type: plan + actual rejected live attempt (4.8); no full results. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [readiness.md](../evaluation/epic-4/readiness.md), [full-evaluation.md](../evaluation/epic-4/full-evaluation.md), [full-evaluation-results.json](../evaluation/epic-4/full-evaluation-results.json).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/operator: approve exact missing material/calls/costs after reconciliation; complete pilot/freeze and 4.9; EV-8 assignment and EV-9 observed UX remain separate blockers.

## EV-8

(handoff/addendum): Verify original assignment/full marking rubric and exact deadline before delivery claims; the supporting 70% functionality/30% reflection description is unverified context. Deliver README explaining stack/parser/model rationale, native/optional-Docker demo setup, separate live/cost configuration and credential-free .env.example where applicable. Retain permitted AI/prompt/decision/code-quality/test/reflection evidence, challenges/solutions, and distinguish plans from completed checks.

Owners: 1.1, 1.6, 3.3, 4.8–4.10. Status: **blocked**. Evidence type: plan + actual rejected live attempt (4.8); no full results. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [readiness.md](../evaluation/epic-4/readiness.md), [full-evaluation.md](../evaluation/epic-4/full-evaluation.md), [full-evaluation-results.json](../evaluation/epic-4/full-evaluation-results.json).

Authoritative original assignment, full marking rubric and exact deadline have not been supplied/verified. Reflection index does not establish educational compliance; SM-6 has no actual time findings.

Action: Camilla: provide authoritative source/version/rubric/deadline and map each deliverable; reflection owner: reconcile this public evidence index against that material, retaining unknown AI-model identity and absent time results.

## EV-9

(UX follow-up): In the built app verify real devices, zoom, long text, full keyboard/screen-reader behaviour and observe an actual UJ-1 walkthrough covering preferred Summary → Quiz → Flashcards plus the alternative order. Prior automated synthetic prototypes/visual inspection are not production cleanup/accessibility/observed-usability evidence; permitted demo content still needs preparation and review.

Owners: 3.3, 4.7, 4.10. Status: **blocked**. Evidence type: plan + actual rejected live attempt (4.8); no full results. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [readiness.md](../evaluation/epic-4/readiness.md), [full-evaluation.md](../evaluation/epic-4/full-evaluation.md), [full-evaluation-results.json](../evaluation/epic-4/full-evaluation-results.json).

Actual device, screen-reader and permitted observed-participant UJ-1 evidence is missing. Chromium/axe/viewport automation and general owner functional review do not establish those observations.

Action: Camilla + UX reviewer: record permitted participant, actual device/browser/zoom/assistive-technology configuration and full keyboard/UJ-1 walkthrough on the exact built revision; correct and retest observed defects without inventing findings.

## UX-DR1

Implement the complete semantic colour token set from DESIGN frontmatter: home/summary/flashcards/quiz canvases #edeef2/#eef5ef/#fbf7e5/#edf4fc, white surfaces, ink #29372f, supporting ink #56615b, brand ink #343a40, headline #171a19, three brand colours, answer outcome surfaces and all function action/ink/focus tokens. Use neutral Home tab/focus, white coordinated secondary controls and neutral disabled controls; function states combine text and colour.

Owners: 1.1, 1.4, 2.2, 2.3, 3.2, 4.7. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR2

Preserve the original three-layer logo geometry/strokes/responsive sizes on every tab, illustrated PDF with dark arrow and exactly golden upload cloud, selected soft shadows/corner forms and calm professional Notatkort/Atlas-inspired style. Empty Home keeps illustration left and three pastel learning cards right without covering heading/form; simplify/hide decoration on narrow screens. Decorative elements are not sole instructions and are hidden from assistive technology.

Owners: 1.1, 1.4, 4.7. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR3

Implement Avenir Next/Avenir/Segoe UI/system sans-serif fallback, 16px/1.6 body, near-black Make studying easier at selected responsive 56/48/35px scale, and Summary 17px/1.8 with maximum 68ch and 20px paragraph rhythm. Preserve selected headings and readable measure, without a new type direction.

Owners: 1.1, 1.4, 4.7. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR4

Implement 22px learning-group spacing; 10px standard-control, 14px answer, 16px learning-card and 34px Home-card radii. Active Home actions retain 15px corners. Preserve soft Home/illustration shadows and calm learning surfaces.

Owners: 1.4, 2.2, 2.3, 3.2, 4.7. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR5

Build one wrapping Home/Summary/Flashcards/Quiz navigation with rounded active state and function-themed visible focus. Learning tabs require an active session; navigation never generates or discards content/progress. Keep document information and the visible New session action on learning views without hover-only controls.

Owners: 1.1, 1.4, 2.2, 3.2, 4.7. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR6

Build Empty Home's centred introduction/white card, dashed rounded PDF upload zone, two labelled language/detail choices, visible concise external-sharing/material-restriction/temporary-session copy and unchecked per-upload acknowledgement. Generate Summary is disabled until one PDF, choices and acknowledgement exist; no external checks/transfers before acknowledgement.

Owners: 1.4, 4.7. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR7

Build Active Home with read-only filename/locked settings, Continue studying and New session. Use equal-column desktop buttons and equal full-width mobile stack, 56px height, 16px/500 labels, 15px radii and 14px gap; Continue is green and New session light neutral #f2f3f5. Continue returns to the last learning tab (initially Summary) with preserved progress and focus at the visible destination.

Owners: 1.4, 2.3, 3.2, 4.7. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR8

Build Summary as one selected-level white reading surface with clear headings/prose, original-source access and a route to the existing Quiz attempt. Keep reading/notices left aligned and preserve reading position when source inspection closes.

Owners: 1.2, 1.4, 1.5, 2.2, 4.7. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR9

Build Flashcards as one white front/back card with actual current/total count, Previous/Next and answer-side source access only. New cards and function returns show the front; function returns keep position. Clicking/keyboard reveal flips; source close preserves a revealed answer. End/restart reuses the accepted set from first front without generation.

Owners: 3.1, 3.2, 4.7. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR10

Build Quiz with four separate rounded answer controls, clear selection and explicit Confirm answer. Confirm stays neutral until selection; selection alone gives no feedback. Confirmation locks the answer and shows labelled correct/incorrect feedback; wrong answers show generated explanation in the fixed study language and source access. Next follows feedback; earlier confirmed answers remain reviewable/locked; drafts and position survive navigation.

Owners: 2.1, 2.2, 4.7. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR11

Build Quiz result/review with C/N, 100×C/N and wrong-question list using actual accepted count; never score an empty set. Review cannot alter result/confirmed answers. Restart clears only the current attempt and reuses the same accepted questions without generation or prior-attempt history.

Owners: 2.3, 4.7. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR12

Build View source as a white sidepanel/full-width narrow-screen reader with filename, 1-based physical page, highlighted original-language excerpt and individually inspectable contributing passages. Preserve original excerpt language and left alignment; do not add a PDF viewer or factual-verification badge. Opening/closing preserves learning position/answer/progress; Close/Escape restores actual trigger focus.

Owners: 1.5, 2.2, 3.2, 4.7. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR13

Build one shared white New session confirmation from active Home and learning tabs, explaining loss of PDF/session content/progress while preserving the device file. Cancel/Escape keeps all state and restores focus; confirm returns ordinary empty Home without forcing another upload. Subsequent startup needs fresh file/choices/acknowledgement; no separate Clear or active-session settings editor.

Owners: 1.3, 1.4, 2.2, 3.2, 4.7. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR14

Build one reusable rounded processing/status card. Announce only the actual Checking PDF, Extracting text, Generating summary, Generating flashcards or Generating quiz operation, with a real loading indicator ending on completion/failure. No fake percentage/time estimate, fabricated success or automatic retry; saved loading cannot imply extraction/live generation that did not occur.

Owners: 1.4, 2.2, 3.2, 4.2, 4.6, 4.7. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR15

Reuse a document-error surface for detected unsupported/damaged/password/no-usable-text input and current insufficient/unreliable retained-text stops. Name only the detected condition and applicable manual retry/another-PDF recovery. No password field, unlocking/OCR/repair, inferred scan or blanket block on unknown full coverage/graphical omissions/generic diagnostics.

Owners: 4.1, 4.2, 4.3, 4.7. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR16

Reuse a generation-error surface with concise Flashcards could not be created / Quiz could not be created wording as applicable, reason and manual Try again only where useful, plus access to ready functions. Preserve accepted Summary/cards/Quiz/progress during failed/retried operations. Missing setup offers available-material/setup guidance; retry cannot fix configuration. Technical cause codes/schemas/keys stay internal.

Owners: 1.4, 2.2, 3.2, 4.5–4.7. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR17

Build a distinct nonblocking usable-content notice with short heading/explanation, actual remaining count or only an observed omission class/page. Keep it with accepted reliable text or valid reduced sets; never imply whole-PDF/factual verification. Reject malformed structures/invalid Summary/zero-item sets using error surfaces without invalid partial publication. Use four reusable outcome presentations (document error, generation error, notice, demo info) plus processing; historical 17-case/13-error counts do not freeze current policy.

Owners: 2.2, 3.2, 4.3, 4.6, 4.7. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR18

Build visibly labelled saved-demo information, matching language/level and ordinary source/practice flows without private keys/accounts. Explain own-PDF/fresh-generation limitations through existing information/error treatment; do not add a product mode switch, credential form, silent live fallback or wrong-variant substitution.

Owners: 1.1, 1.4, 1.6, 3.3, 4.7, 4.10. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR19

Use concise direct English sentence-case interface text and consistent Home, Summary, Flashcards, Quiz, Norwegian Bokmål, English, Brief, Detailed, Try again and New session terminology. Interface feedback stays English while generated explanations use selected study language; filenames/source excerpts keep original language. No UI-language switch, technical jargon, unsupported retention/training/deletion/support claims or prototype review selectors in product flows.

Owners: 1.4, 1.5, 2.2, 2.3, 3.2, 4.7, 4.10. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR20

Implement labelled native file/select/checkbox/radio/button controls with natural keyboard/reading order, meaningful names, visible 3px function-themed focus and effective touch targets at least 44×44px. No required hover-only action; decorative illustration/logo icons are excluded from assistive reading.

Owners: 1.1, 1.4, 1.5, 2.2, 2.3, 3.2, 4.7, 4.10. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR21

Contain focus while New session/source dialogs are open; support Escape, meaningful Close/Cancel/confirm controls and restoration to their actual triggers. Continue studying moves focus to its visible destination. Preserve revealed-card versus function-return distinctions and full progress through these focus changes.

Owners: 1.4, 1.5, 2.2, 3.2, 4.7, 4.10. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR22

Provide labelled/announced processing and outcome statuses; never use colour alone for selection/function/success/failure. Verify actual rendered normal text ≥4.5:1, large text ≥3:1 and essential control/focus boundaries ≥3:1 across hover/selected/error/zoom states. Native labels/reading order/source language must remain usable with screen readers.

Owners: 1.4, 1.5, 2.2, 2.3, 3.2, 3.3, 4.7, 4.10. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR23

Use one desktop-first responsive app. Stack startup fields/actions and simplify decoration on narrow screens; retain selected navigation/document wrapping and desktop placement. At widths ≤540px centre Flashcards/Quiz prompts, options/help/counts/feedback/results/notices/actions and short empty/loading/error cards, with mobile status icon above centred text. Keep Summary prose/notices and source excerpts left aligned. Essential controls reflow at 320px without horizontal page scrolling; verify zoom/long text.

Owners: 1.4, 1.5, 2.2, 2.3, 3.2, 4.7, 4.10. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR24

Retain only the existing 200ms canvas-colour transition and respect reduced motion. Avoid extra decorative animation, crowded/gamified styling, invented features and changes to selected identity; allow only small evidence-led spacing/copy refinements.

Owners: 1.4, 1.5, 2.2, 2.3, 3.2, 4.7, 4.10. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.

## UX-DR25

Verify full UJ-1: empty startup → current-upload acknowledgement → truthful preparation/Summary → source inspection → Quiz request/explicit confirmation/wrong-answer sources/result/review/restart → Flashcards recall/sources/restart → active Home/Continue → cancelled and confirmed New session/empty Home. Also support Summary → Flashcards → Quiz; failed generation preserves other accepted work. Observe actual use and test real device/zoom/full keyboard/screen-reader behaviour in the built app rather than treating prototype automation as final evidence.

Owners: 3.3, 4.7, 4.10. Status: **unverified**. Evidence type: reused built Chromium/owned fixtures + owner functional report. Index snapshot: local handoff index, 2026-12-12; not an execution revision.

Evidence: [story-4-7-verification-2026-12-11.md](../_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md), [epic-3-acceptance-2026-12-08.md](../_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md).

Partial evidence only; no complete requirement PASS. Historical checks retain their original platform/revision. See seven-block handoff and verification reuse audit.

Action: Camilla/UX reviewer: record actual device, zoom, full keyboard, screen-reader and permitted observed UJ-1 on exact built revision; correct/retest affected defects.
