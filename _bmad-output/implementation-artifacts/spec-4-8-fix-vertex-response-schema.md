---
title: '4.8 Fix native Vertex response-schema incompatibilities offline'
type: 'bugfix'
created: '2026-12-12'
status: 'done'
route: 'oneshot'
story_key: '4-8-pilot-live-study-evaluation-and-freeze-the-original-source-r'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

Investigate the retained HTTP400 response and correct locally reproducible native
Vertex Schema incompatibilities in the original model's outgoing response schema.
The retained provider error does not identify an offending argument: distinguish
documented/local failures from unproven attribution of the remote rejection.
Inline local definitions, translate string constants to singleton enums, contiguous
integer enums/constants to exact bounds, and only provably disjoint discriminated
oneOf branches to anyOf. Preserve every validation constraint, source-reference
field and existing strict application model/validator; remove only redundant
discriminator metadata after proving branch exclusivity. Unsupported conversions
must fail closed. Keep normal startup disabled and all model/token/cost gates.

Use synthetic offline tests plus the already installed isolated official SDK to
validate all three schemas; add no runtime dependency or API probe. Refresh the
changed source's exact Docker hash. Keep old attempts/evidence/authority immutable:
changed schema/code invalidates old live proof, and no new attempt is authorised.
No credential reading, provider/API call, retry, ledger/hold adjustment or push.
Check Activity only if an existing permitted UI is accessible; unavailable browser
permissions leave actual cost unknown and the US$0.35 hold intact. Save concise
findings and session log. Small reversible wire-schema repair, no intent gaps or
external effects: BMAD oneshot, with only its prescribed blind review.

</frozen-after-approval>

## Implementation Notes

- Stored error is generic400 INVALID_ARGUMENT, without field details or usage.
- Official google-genai3.7.0 native Schema validation rejects original Summary
  discriminator/oneOf/$defs, practice const/$ref/$defs. Strict conversion also
  rejects discriminator/string const. Numeric enums are incompatible with native
  string-enum fields. A local inline/constant/disjoint-union prototype passes all3.
- [Native Schema reference](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/reference/rest/v1/Schema)
  defines string enum and anyOf; [structured output guidance](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/control-generated-output)
  documents the supported subset and possible schema-complexity400 failures.
- Browser inventory reported unavailable access host; native Chrome access reported
  Computer Use permissions not granted. No Activity page loaded or cost API queried.

- Implemented a private equivalent wire-schema projection in preflight. Definitions
  are inlined with cycle/sibling rejection; only discriminated branches proven
  disjoint by required singleton type tags become anyOf. Integer enums must be
  contiguous; bounds intersect prior constraints. Unsupported transformations fail.
- Canonical contract schemas/validators are unchanged. additionalProperties=false,
  required/source fields, length/item limits, patterns and numeric bounds remain.
  Price/model/output/estimate/budget gates stay active; no key or ledger access.
- Targeted tests:243 passed in2.06s across provider_schema/preflight/generation/
  t1_pilot. Isolated google-genai3.7.0: all3 native Schema validations and all3
  strict JSONSchema-to-Vertex conversions pass with outbound sockets denied.
- Local old request metadata plus corrected schemas stays well below the approved
  estimate cap; Summary exact new draft15572 bytes,190112 estimated input. This is
  not a provider acceptance result. Existing source/body/implementation approvals
  must not be reused for changed schemas; all prior claims/holds remain untouched.
- Only BMAD oneshot blind review applies; no implementation/edge/verification-gap
  agents or live calls are required for this bounded local repair.


## Review Triage Log

- F1 low / patch: branches without object type could overlap on primitive inputs.
  Require object type before proving tag exclusivity; synthetic regression passes.
- F2 low / patch: enum container/type mismatches could pass projection. Require
  nonempty list and correct string/integer element type; negative tests pass.
- F3 medium / patch: reported SDK check lacked a retained executable. Added
  `evaluation/epic-4/check_vertex_schema.py`, pinned to isolated google-genai3.7.0,
  denying outbound and testing old-schema/integer-enum rejection plus all6 positive
  native/strict checks. No credential, private file, Client or API is accessed.
- F4 medium / patch: selected-field assertions could miss removed nested rules.
  Added reviewed complete wire-schema golden hashes for all3 actual request
  projections, alongside explicit constraint/source/strict-model negative tests.

After review, only provider_schema/preflight tests were repeated:152 passed in0.30s.
The initial affected four-file run passed243 in2.06s. Retained isolated SDK probe
passes all3 original rejection controls, integer-enum rejection,3 native and3
strict-conversion checks. Every review finding fixed; none deferred. All64 exact
Docker hashes match. Corrected draft input estimates are190112/177424/174928;
all stay within250000 and full context/output limits, never claimed exact counts.

Activity remains inaccessible (browser host unavailable; native Computer Use
permissions not granted). No page, authentication/control/generation API or key
read was performed. Claims remain01/02 and existing hold350000000 nanodollars is
unchanged. Original remote field attribution/provider acceptance remains unverified:
local SDK reproduction establishes native compatibility defects, not which field
OpenRouter transmitted or Google checked first. Old live authority cannot be reused
because code/body/schema changed. New attempt requires separate owner approval and
settlement/reconciliation; no reset, retry or spending authority inferred here.
Done means this offline repair, not successful T1 or Story4.8 completion.

Reproducer used: `/private/tmp/ibe160-model-check/bin/python evaluation/epic-4/check_vertex_schema.py` (existing isolated SDK3.7.0; no install).
