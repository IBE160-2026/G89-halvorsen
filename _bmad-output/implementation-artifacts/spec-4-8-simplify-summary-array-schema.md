---
title: '4.8 Simplify Summary provider array constraints'
type: 'bugfix'
created: '2026-12-13'
status: 'done'
route: 'oneshot'
baseline_commit: 'ffe8065aea7c38e59cc9f987b17bfdd906044a1a'
story_key: '4-8-pilot-live-study-evaluation-and-freeze-the-original-source-r'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

Implement the owner's explicitly approved, bounded schema-complexity repair:
remove exactly seven maxItems fields only from the outgoing Summary schema.
Preserve canonical backend models, all application limits, source checks, strict
fields, provider/model/endpoint, token/cost controls and no automatic retries.
Quiz and Flashcards wire schemas must remain identical. Do not remove other
constraints or represent the provider projection as equivalent to app validation.
No intent gaps or irreversible effects: this is a small offline oneshot repair.

Reuse existing provider/preflight/generation/pilot tests and isolated Google SDK.
Test exact outgoing schema and non-schema preservation with MockTransport, plus
oversized Summary and invalid-source rejection. Perform mandatory blind review;
no implementation/edge/verification-gap agents are needed for this route.
Refresh exact Docker/delivery source fingerprints without building an image.
After review, append immutable private request/schema/configuration/code/estimate
bindings derived from retained call03 evidence; preserve prior attempts and claims.
The new packet is a blocked preparation draft, never execution authority: call03
has an unresolved USD0.35 hold, only call04 remains, and the existing retry runner
is intentionally bound to consumed call03. Do not extend execution authority.
Do not read the key or .env, run credential loaders, call external APIs, reconcile
accounting, overwrite prior evidence, switch model, or push. Story4.8/4.9 stay open;
remote acceptance remains unverified. Record targeted results in the session log.

</frozen-after-approval>

## Implementation Notes

The exact call03 schema hash de2329ac… has seven nested array maxima, including
60 blocks ×20 list items ×24 text runs. The generic Google400 provides no field
violations; complexity is a documented hypothesis, not a proven offending field.
Use a Summary-only wrapper around the existing equivalent _vertex_schema converter;
keep that generic converter and canonical contracts unchanged. Test actual build
output, not just the helper, and update the existing SDK probe to check the actual
provider projection. Private bindings must not manufacture pass/eligibility or
reuse a stale execution approval. One local implementation commit with session log.

Implemented _provider_schema as a Summary-only layer over unchanged equivalent
_vertex_schema. Actual outgoing Summary removes exactly the seven reviewed
maxItems; deep comparison checks every remaining field. Existing Quiz/cards golden
hashes are unchanged. Updated existing offline SDK probe to inspect actual wire.
MockTransport regressions cover all seven over-limit locations and invalid sources;
existing eight successful function/language/detail chains still pass.
323 focused provider-schema/preflight/generation/pilot tests pass in6.54s. Isolated
google-genai3.7.0 accepts all three native/strict wire projections with network
denied. Reviewed source/container/delivery digests refreshed; no image build.
Private binding refresh follows mandatory review; it cannot authorize call04.

## Review Triage Log

BMAD oneshot blind review completed; implementation/edge/verification-gap layers
are not prescribed on this route. Finding floor: sqrt(62.967kB)+1, floor8.
- B1 low / rejected: generic traversal could affect future Summary arrays. Current
  reachable contract has exactly the seven approved arrays; complete projection
  equality, array-count/value assertions and fixed schema hash fail on any drift.
  No currently reachable unapproved removal exists. Adding a second hard-coded
  schema traversal for hypothetical contract evolution is unnecessary here.
- B2 medium / patch: helper-derived transport expectations were not independent.
  Transport now checks the reviewed fixed schema hash; added pre-repair complete
  synthetic request hash with only schema restored, guarding all other fields.
- B3 low / rejected: add seven exact-limit success cases. Canonical models and
  validators are unchanged (also checked against private prior code hashes), all
  seven limit+one cases reject, and existing successful chains pass. No boundary
  arithmetic or acceptance rules changed; extra mirrored model tests add little
  evidence for this projection-only repair.
- B4 medium / patch: added list-item mixed good/bad reference rejection alongside
  prose invalid-reference coverage; whole Summary must reject.
- B5 low / patch: assert no logs/stdout/stderr for all new rejection cases.
- B6 low / patch: assert heavy admission released and study plan cleared after
  every new rejection.
- B7 low / patch: reproducible commands below and session-log reference added.
- B8 low / patch: restored requirements.json verbatim from baseline; its parsed
  content was unchanged, so Unicode-only serialization churn was removed.

Commands executed from project root:
- `.venv/bin/python -m pytest -q backend/tests/test_provider_schema.py backend/tests/test_preflight.py backend/tests/test_generation.py backend/tests/test_t1_pilot.py`: initial323 passed in6.54s.
- `/private/tmp/ibe160-model-check/bin/python evaluation/epic-4/check_vertex_schema.py`: pinned google-genai3.7.0, sockets/DNS denied, all3 actual wire/native/strict conversions pass; remote acceptance not proved.
- `.venv/bin/python -m pytest -q backend/tests/test_delivery_records.py`:13 passed,57 subtests.
- `.venv/bin/python delivery/check_integrity.py`:116 requirements/64 source inputs pass integrity only; readiness stays blocked.
- After review test-only changes, rerun only provider_schema and generation tests.

Session execution record: [.logs Story4.8](../../.logs/camilla-halvorsen/956-2026-12-11-14-31-21-ai-study-buddy-historie-4-8.md).
No new deferred finding or specification gap; no live request.

## Final local outcome

Post-review provider_schema/generation tests:77 passed in0.49s. No product-code
change followed the initial323-test run. No new deferred findings. A private0600
immutable request/binding draft was appended after review, rebuilding from the
approved retained six-page source and checking that the complete call03 body
changes only the seven approved maxItems. No PDF or key was re-read.
Body SHA256:9449dd3e3d0f22ee32f18b283bdcad795f8ede53b225f48dd23108a311f97003.
Schema SHA256:e58084b697a5ba296c53965aa533568789b4cc1b5207697e9b4d523fb83a2d15.
Disabled/unverified-account configuration SHA256:41df78e2534c4bf97dd813eb10069a9889dc75ebded92fcb9e6c355c73c74892.
Draft SHA256:cc5bbbc97c25a2b8287aafb44e40605a87f74b1c647423ecfcb49cd0bcf61482.
Engineering estimate189344 input +8192 output; conservative boundUSD0.3350528,
reservationUSD0.35 and pilot ceilingUSD1.50 unchanged. This is not exact tokenization.
Draft status blocked-preparation-draft, execution_authorizedfalse; account revision
is deliberately unverified. Exact implementation/lock/protocol/source/prior request,
claims01/02/03 and current ledger snapshot are hash-bound. Claims/ledger unchanged,
known0/held[350000000], no04/owner, one slot remaining. Backend validators and runner
hashes match the prior reviewed packet; only preflight changes in runtime app code.
Existing retry loader still rejects consumed03 and cannot execute this draft.
Current-account reconciliation, a reviewed call04 execution path and separate owner
approval remain blockers. Done means this approved offline repair, not Story4.8/4.9.
