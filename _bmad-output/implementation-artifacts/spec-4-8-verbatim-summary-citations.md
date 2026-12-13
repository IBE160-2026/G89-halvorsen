---
title: '4.8 Require verbatim contiguous Summary quotations'
type: 'bugfix'
created: '2026-12-13'
status: 'done'
route: 'oneshot'
baseline_commit: 'cc55ff60ef1ed31c49fef4bd257b95ed602485e9'
story_key: '4-8-pilot-live-study-evaluation-and-freeze-the-original-source-r'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

Investigate the retained call04 Summary quotation failures locally and make the
simplest safe correction to generation instructions. Preserve source validation
and all security controls. Evidence establishes two formatting/reproduction errors:
a source letter o became a bullet, and two individually exact excerpts were joined
with an invented ellipsis. No wrong-page or paraphrase explanation is needed.
The system prompt requested original quotations but did not explicitly define
contiguous verbatim excerpts or prohibit formatting changes and inserted ellipses.

Add Summary-only instructions requiring each excerpt to be copied verbatim from
one contiguous eligible span on its claimed physical page, preserving source
characters. Separate omitted passages into separate references. Prefer short but
sufficient excerpts; unsupported claims must be omitted instead of inventing
quotes. Leave schema, other function prompts, application/source validators,
normalization, source boundaries, cost/context/size controls and no-retry guards
unchanged. Never fuzzily accept, repair a returned quotation, strip ellipses or
replace bullets during validation. Prompt compliance still needs live evidence.

Small reversible prompt change with no intent gaps or irreversible effects:
oneshot, mandatory blind review only. Use owned synthetic regressions for both
observed errors and correct alternatives, existing focused preflight/provider/
generation checks, and complete request golden hashes. Refresh only affected
Docker/delivery source fingerprints; do not build an image. Preserve all private
attempt evidence/accounting/claims; old request bindings are invalid for the new
prompt. No API/key-file read, provider/account call, model switch or push. All4
call slots remain consumed; no new execution authority or ready-to-run packet.
Record local findings without PDF or generated passages in public output/logs.
Story4.8/4.9 remain incomplete until separately authorized live and quality work.

</frozen-after-approval>

## Implementation Notes

Read-only comparison of exact request04/typed candidate and retained source:
first rejected quote length148 differs from a contiguous source excerpt by one
character, U+006F in source versus generated U+2022. Second quote has an inserted
ellipsis; its36- and86-character fragments both occur verbatim on the claimed
page but the combined quote does not. No key or raw private passage was output.
Runtime change is limited to the Summary system prompt in backend/app/preflight.py.
Tests go in existing provider_schema and summary_validation suites; generation
suite retains end-to-end MockTransport/source acceptance evidence. Source controls
are not edited; demonstrate bad examples reject and exact copies/separate refs pass.

Implementation adds Summary-only explicit contiguous-verbatim rules, preserves
the distinction between explanations and copied references, separate references
for omissions and model self-check instructions. No automatic repair or source
validator edits. New owned regressions reject bullet substitution and fabricated
ellipsis joins, accept literal list markers, shorter quotes, separate references
and ellipses actually present in source; candidates remain unmodified. Golden
complete bodies refreshed for intentional Summary prompt; Quiz/cards unchanged.
`.venv/bin/python -m pytest -q backend/tests/test_preflight.py backend/tests/test_provider_schema.py backend/tests/test_generation.py backend/tests/test_summary_validation.py`:
271 passed in0.73s. This proves local behavior and instructions, not model compliance.
Exact affected Docker/delivery hashes refreshed without changing requirement statuses.

## Review Triage Log

BMAD oneshot blind review completed; floor(sqrt(23.754kB)+1)=5 findings.
Implementation/edge/verification-gap layers are not prescribed on this route.
- B1 medium / patch: splitting refs may exceed existing8-ref limit; explicitly
  remind the model of this unchanged per-block/list-item limit in the prompt.
- B2 low / patch: add genuine-source bullet positive regression.
- B3 low / patch: add Unicode ellipsis join negative regression.
- B4 low / patch: assert exact match for positive verbatim cases, preserving
  existing normalized-match tests rather than changing normalization.
- B5 low / patch: add focused inspectable prompt requirements alongside the
  complete request golden, including separate refs and unsupported-claim omission.
All five findings fixed directly; none deferred. Runtime remains Summary-only
prompt change; source validation, schema and budget controls stay unchanged.

## Final local verification

After review,148 provider_schema/summary_validation/generation tests passed in0.55s;
only affected suites repeated. Delivery integrity passes with readiness blocked.
Private read-only comparison confirms the final real-source proposed request differs
from call04 solely by inserted Summary system instructions. Body SHA256:
a97b87c3fe51feeb5dbcb5b2f4796e9de1fef5a6a53aafc70e80c7daa2d3905e.
Schemae58084b6… unchanged; approved engineering estimate196144 input +8192 output
remains below250000/full context. Not exact tokenization or live evidence. All
canonical validator/runtime files except preflight match the prior reviewed hashes.
Known4546700/held[] and all four claim hashes unchanged. Real Summary remains
rejected; no counterfactual repair was published or substituted. Private0600
forensic metadata records only cause classifications/proposal digest; no new
execution-ready packet or approval. No .env/key read, provider call or push.
Local repair is done; live compliance, quality/freeze and Story4.8/4.9 remain open.
Session record: [.logs Story4.8](../../.logs/camilla-halvorsen/956-2026-12-11-14-31-21-ai-study-buddy-historie-4-8.md).
