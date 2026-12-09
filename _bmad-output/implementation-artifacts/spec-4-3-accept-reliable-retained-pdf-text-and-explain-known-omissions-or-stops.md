---
title: '4.3 — Retained source scope and guarded SourceReady'
type: 'feature'
created: '2026-12-09'
status: 'done'
baseline_commit: '22ace7ea8e88f93edd99b801b40605616e354864'
route: 'dispatch'
story_key: '4-3-accept-reliable-retained-pdf-text-and-explain-known-omission'
review_loop_iteration: 0
context:
  - '{project-root}/_bmad-output/implementation-artifacts/epic-4-context.md'
  - '{project-root}/_bmad-output/planning-artifacts/epics-drafts/story-4-3.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Mechanical extraction has no accepted source scope, evidence-based omission policy or SourceReady gate.

**Approach:** Extend the tracked preparation with versioned observable policy, immutable originals/eligible spans, shared citation enforcement and atomic readiness. All seven canonical Story 4.3 acceptance blocks remain binding unchanged.

## Boundaries & Constraints

**Always:** All seven canonical blocks apply unchanged. Freeze pure original/retained/evidence/outcome schemas first. Keep immutable physical pages/text and exact eligible original spans. Bounded diagnostics come from the same plain extraction pass.

Retain useful/short text despite graphical omissions; no invented minimum. Empty/recognizable labels/noise stops insufficient. Isolate reliably located unsafe fragments/tables/pages; stop on unisolatable meaning-affecting corruption or insufficient remainder. Generic warnings/layout changes/isolated empty pages alone prove no unusability, blankness or scans.

Retained text is inclusively capped at 100,000 code points including whitespace, independently of 4.1 bounds; never cut source to fit. References must fit one eligible original span: exact then NFC/collapsed whitespace, original highlights, no bridging excluded gaps.

Assess cooperatively within the existing preparation deadline without resetting clocks. Hold admission through assessment/release; atomically publish SourceReady/snapshot/notices only after current identity/lease/settings and complete child/raw/request/IPC cleanup checks. End/expiry/restart clears ownership; preserve unrelated accepted work. Status contains safe English notices/recovery, no text. Readiness grants no AI/transfer/spending authority.

**Never:** Another extraction/parser/mode/OCR/repair, semantic/completeness claims, guessed omissions, whitelist/override, unsupported notices, model/URL/cost access, automatic retry or student/browser steps. Preserve saved playback. One local Story commit includes logs; no push. Group manual Epic review; label unavailable evidence.

## I/O & Edge-Case Matrix

| Input/state | Required outcome |
|---|---|
| Useful/short text, empty slots, graphical omissions | Stable eligible scope; only observed nonblocking notices |
| Empty/noise/labels; unisolatable corruption | Typed insufficient/unreliable stop, no ready source |
| Located unsafe fragment/table/page | Exclude exact boundary; accept useful remainder or stop |
| 100,000 / 100,001 retained code points | Accept boundary / reject whole scope without truncation |
| Excluded/partly excluded/across-gap/wrong-page quote | Reject reference; preserve whole-summary versus whole-item rules |
| Unicode/whitespace match | Exact first, permitted normalization only; original highlights |
| Stale/end/expiry/cancel/cleanup failure during assessment | No SourceReady/revival, owned release before capacity |

</frozen-after-approval>

## Code Map

- `backend/app/pdf_{ipc,worker,jobs}.py`: v1 text-only result; revise diagnostics before consumers.
- `backend/app/sessions.py`: private candidate/heavy release at extraction completion; extend through assessment/readiness.
- `backend/app/summary_validation.py`: shared SourceResolver/normalization; exclusion strings and whole-page context cannot express exact retained spans.
- `backend/app/contracts.py`: demo PageSnapshot's 30,000/page and nb/en language must not restrict or mislabel own-PDF originals.

## Tasks & Acceptance

- [x] `backend/app/{contracts,pdf_ipc}.py`: pure source/evidence/notice/outcome contracts and bounded IPC revision before consumers.
- [x] `backend/app/pdf_worker.py`: bounded same-pass diagnostics; unchanged physical slots and mechanical bounds.
- [x] `backend/app/source_policy.py`: versioned observable rules, exact exclusions, retained limit and immutable scope; document limitations/expected outcomes.
- [x] `backend/app/{summary,quiz,flashcard}_validation.py`: one eligibility resolver; context stays within original eligible spans; preserve saved behavior and whole-result/item failure rules.
- [x] `backend/app/{sessions,preparation,pdf_jobs}.py`: remaining-deadline assessment and guarded atomic SourceReady after cleanup; no generation.
- [x] `scripts/export_contracts.py`, `frontend/src/api/{schema.json,types.ts}`: regenerate; keep source-language metadata truthful and existing presentation coherent.
- [x] `backend/tests/test_source_{policy,scope,preparation}.py`: matrix, diagnostics, immutable spans, deadlines/lifecycle/races/leakage and affected regressions; separate fixture permissions/comparisons from logs.
- [x] `scripts/verify_source_policy.py`, `README.md`, `.dockerignore`, `deployment/context-files.json`, dated evidence/sprint/spec/log: native/container checks, mandatory review and one commit; retain platform/representative gaps.

**Acceptance Criteria:** Given owned/permitted evidence, when policy/readiness checks run, then canonical blocks pass or unavailable evidence remains unverified; location proves no semantic/model quality.

## Implementation Notes

IPC v2 and policy v1 use the immutable same-pass page result and exact eligible
complement. Observed direct/inline images yield physical-page notices; C0 line
corruption yields exact exclusions, with bounded whole-page fallback. This is no
universal table/order/semantic detector. No second extraction or repair is used.
Scope revalidation protects all citation consumers; own original language is `und`.
SourceReady is committed by the owner completion callback only after cleanup and
identity/lease/settings/deadline checks. No AI or billing integration is present.
Native synthetic and exact permission-approved demo checks pass; broader visual,
Windows and owner acceptance remain explicitly unverified. See
[verification evidence](story-4-3-verification-2026-12-09.md).

## Spec Change Log

## Review Triage Log

All three required layers reported before triage. Each finding is retained below;
shared roots are grouped only for the implementation patch handoff.

| ID | Layer | Verdict | Evidence and route |
|---|---|---|---|
| B1 | Blind | medium | pypdf forwards visitors recursively into Forms; the closure resolves nested names in outer page resources. A collision can fabricate a graphical notice. Patch: restrict evidence to a known resource context and test real Form collision. |
| B2 | Blind | medium | `useful` accepts `Side 1` and combined English labels because neither matches its label regex. Patch supported-language/combined recognizable labels while preserving useful prose. |
| B3 | Blind | medium | Worker treats vertical-tab whitespace as unsafe, although matching permits collapsed whitespace and the rule concerns non-whitespace corruption. Patch the predicate and test whitespace/NUL separately. |
| B4 | Blind | medium | Assessment yields without scanning, then scans each whole span synchronously. Combined with E1 this blocks cancellation. Patch actual bounded cooperative classification. |
| B5 | Blind | false | Real worker currently emits only image/control-line evidence; synthetic unlocated evidence tests the versioned fail-closed consumer. No concrete unlocated unsafe extraction was demonstrated. Universal semantic/table/order detection is explicitly excluded and absent capabilities are documented; inventing a producer would assert unsupported evidence. No patch. |
| B6 | Blind | medium | `_preparation_status` returns only a generic sentence for three distinct policy stops. Patch safe plain-English reasons into existing recovery metadata, without a new public field. |
| B7 | Blind | medium | `_pdf_done` maps an expired remaining deadline to unavailable despite an otherwise-current scope. Patch timeout classification and assert the deadline race code. |
| B8 | Blind | medium | All three own-scope acceptance branches emit the same document ID, losing distinct source metadata. Patch a stable contract-valid ID derived from immutable session identity in one shared helper; no schema change. |
| B9 | Blind | low | Own Quiz/cards remove saved-material yet reduced-set notices still say saved. Direct copy correction for own scopes; saved copy preserved. Patch. |
| B10 | Blind | low | Final operational task was checked while review/container/log/commit were underway; spec in-review and sprint in-progress are required different workflow states. Reject proposed spec/status fix: this is an intermediate checkpoint, and completion is verified before final presentation. Findings whose fix edits this build's spec are rejected by the workflow. |
| E1 | Edge | high | The label pattern has overlapping whitespace quantifiers. Reviewer isolated `Figure` + 10,000 spaces + `!` exceeding two seconds; synchronous `useful` blocks the parent loop. Patch a linear classifier and bounded adversarial regression. |
| E2 | Edge | high | Same verified E1 root defeats the remaining asyncio timeout because it runs without a cooperative boundary. Group with E1/B4 for bounded classification patch. |
| V1 | Verification | medium | Pre-verified gap: own-scope Summary tests only rejection; successful own-source result/notice construction can regress unnoticed. Patch a successful own-scope acceptance regression. |
| V2 | Verification | low | Pre-verified gap: source reader fixtures cover only nb/en, so restoring the wrong English fallback would pass. Patch a narrow und-language browser assertion. |

No intent change, public schema addition, or new permission is needed by the patches.
No new deferred finding. Existing platform/representative/owner acceptance evidence
remains open as recorded in the verification note.

Review patch outcome: all surviving findings corrected and verified. Final edited-file
backend run: 240 passed. One new Chromium regression passed. Contract drift,
final native synthetic/approved-demo checks and exact 60-file local image build/
three container lifecycle modes passed. No new deferred finding. Matrix rows map
to `test_source_policy.py`, `test_source_scope.py`, `test_source_preparation.py`
and worker diagnostics/Form regressions; each covering test ran in the 240-test run.

## Verification

Run targeted policy/citation/readiness and affected regressions, contract/build checks, native/available container probes. Reuse unaffected evidence. Representative PDFs require existing use-specific permission; otherwise mark comparisons blocked. Complete mandatory BMAD review.
