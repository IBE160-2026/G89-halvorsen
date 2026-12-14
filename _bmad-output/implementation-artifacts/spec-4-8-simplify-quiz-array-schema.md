---
title: '4.8 Reduce Quiz provider schema complexity after Quiz06 rejection'
type: 'bugfix'
created: '2026-12-14'
status: 'done'
route: 'oneshot'
baseline_commit: '998bc3fcd0ada28cf3cc4403e368b9956ce7c715'
story_key: '4-8-pilot-live-study-evaluation-and-freeze-the-original-source-r'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

Investigate whether Quiz06 HTTP400 INVALID_ARGUMENT shares the earlier Summary
schema-complexity failure, then implement the analogous bounded local repair.
The owner explicitly authorizes local investigation, implementation and testing;
no new paid/API call is authorized. No intent gaps or irreversible operations.

Retained Quiz06 body hash69518dc33cc8996637aa3beba603de54e918c5693f7d2b3f15340ffef76242d1
and schemaeaf5939a4f23e1e539487f082030e3c6e6caa38fd1b99a4a70b39799ac236824
match the current projection. Accepted Summary05 uses schemae58084b697a5ba296c53965aa533568789b4cc1b5207697e9b4d523fb83a2d15
with seven array maxima omitted. Model, provider/routing/prices, max_tokens8192,
streamfalse and complete retained user/source message are equal. Quiz retains
questions.maxItems10, options.maxItems4 and references.maxItems8. Generic400
identifies no field; lower Quiz nesting and prior successful local SDK checks
mean shared cause is plausible, not proven.

Extend the existing provider-only omission to Quiz: remove exactly these three
maxItems, keep minItems and every other field, preserve Summary and Flashcards
wire bytes. Canonical contracts, ten-question/eight-reference/exactly-four-option
limits, source validation, strict response fields, prompt, model, routing, token,
cost and no-retry controls remain unchanged. Keep actual requests/private evidence
immutable; do not prepare an executable retry, alter claims, reconcile holds,
read .env/key, invoke a credential loader, send account/provider/token requests,
change UI, push or claim live success. Story4.8/4.9 stay review/incomplete.

Reuse existing offline provider-schema/generation/practice tests and isolated
Google SDK3.7.0, sockets/DNS denied. Test full actual outgoing requests against
fixed reviewed hashes and all non-schema preservation. Exercise over-limit Quiz
responses (questions/options/references), nonempty/zero arrays and source failures
through the generation pipeline, including valid-subset behavior where applicable,
settlement/cleanup and no retries. Update only affected container/delivery digests;
no image build or historical evidence upgrade. Perform mandatory oneshot blind
review; implementation/edge/verification-gap layers are not prescribed here.
Record evidence and outstanding real cost/quality gates in the existing4.8 log.

</frozen-after-approval>

## Implementation Notes

Code map: backend/app/preflight.py::_provider_schema is the sole product change;
_vertex_schema stays equivalent and unchanged. backend/tests/test_provider_schema.py
owns exact projection and request golden hashes. backend/tests/test_generation.py
owns isolated MockTransport/temporary numeric-state end-to-end assertions.
evaluation/epic-4/check_vertex_schema.py already checks actual _provider_schema
without Client/key/network and needs no algorithm change. Practice runner bindings
already reject changed body/schema/code, so stale06 approvals must remain unusable.
The footprint is one small internal projection extension, regressions and derived
digests, not a new public API or live execution path. Baseline provider/generation
suite:80 tests; baseline SDK accepts all3 old projections locally, zero API calls.


Implemented only Quiz provider maxItems omission (three locations); Summary and
Flashcards projection/body goldens unchanged. New schema SHA256
9f487181b1c28a8dee9020e8642334b30f44734dc45a3c5624b9bda8e0314bf4.
Fixed synthetic new request hash0d38a7b83c1caa6ec9e27d270413474d2934241f505090077e59c351d5de5177;
restoring old Quiz schema reproduces old request hasha6f270bc… exactly. Actual
private Quiz06 schema matches old fixed golden; comparison emits only schema
bounds/digests/control equality, never source/prompts/output/key/account content.
Private request originals are read-only; no private packet or approval is created.

314 provider_schema/generation/preflight/practice/provider_config tests passed in
3.96s with outbound denied. Eight accepted function/language/detail chains and
existing valid-subset/whole-invalid-source behavior remain covered. Seven added
Quiz rejection cases exercise three upper bounds, empty arrays and invalid source,
with actual transport, numerical settlement, release and silent failure assertions.
SDK3.7.0 passes native/strict conversion for all three actual wire projections;
zero provider calls and no Client/key.13 delivery regression tests/57 subtests pass.
Updated preflight source SHA and its context-manifest SHA in the existing exact
Docker/delivery inventories only, preserving readiness blocked and image history.
Full delivery checker reaches link validation but fails on pre-existing explicit
HTML README anchor: validator scans headings only. Baseline HEAD contains the same
anchor, README is untouched, and this is not a new schema/digest failure.

A final read-only projection of retained actual Quiz06 removes exactly the three
reviewed maxItems and no other body field; new hypothetical body SHA256
c30373abaf081c04f3babb78df406296ce317450fdbf408fa49f4ce00d7dbae7.
This in-memory comparison is not a prepared/review-bound/executable retry packet.
Original private bytes remain unchanged. No financial or call authority changed.


## Review Triage Log

Blind review floor5 from23.712kB; implementation/edge/verification-gap layers
skipped as prescribed for oneshot. All five findings checked individually:
- B1 medium / patch: refreshed context made New session invalidation ambiguous.
  Confirmed against Story4.7 and existing context; clarify confirmation versus
  opening/Cancel/Escape. Product lifecycle code unchanged.
- B2 medium / patch: context said canonical schema is transmitted; actual wire is
  deliberately weaker. Explicitly distinguish projection from backend validation.
- B3 medium / patch: refresh dropped Windows single-owner/Proactor/no-autoreload
  and TerminateProcess distinction from prior context and architecture. Restore.
- B4 medium / patch: refresh omitted measurement definitions from architecture:
  textless pages, whitespace/excluded text, pre-decode bytes, launch/transfer time.
  Restore exact scope without changing numeric limits or implementation.
- B5 medium / patch: add end-to-end inclusive10 questions/4options/8references
  accepted response, settlement and cleanup; preserve deduplication semantics and
  avoid factual-quality claims. Also add3options rejection alongside5options.

No deferred schema finding. The separate pre-existing HTML-anchor validator gap
is recorded for later repair, not fixed by broadening this Quiz-only change.


## Final local outcome

Post-review provider_schema/generation:91 passed in0.97s; production code did not
change after the314-test run. All five findings patched, no unresolved new finding.
13 delivery tests/57 subtests passed; complete check remains stopped only by the
independently confirmed pre-existing HTML-anchor parser gap, tracked separately.
No additional provider request, key access, cost/claim mutation, prepared execution
packet, model change, UI change, image build or push. Existing6/7 used and unknown
Quiz06 hold are historical last-reported state, not freshly reconciled allowance.
A later paid test requires settled/verified accounting, a fresh exact reviewed
request/code/source/config/cost binding and explicit owner approval; the old06
approval cannot authorize a changed request. Flashcards wire is unchanged and
its existing approval dependency on accepted/manually reviewed Quiz remains.
Done applies only to this offline repair; canonical4.8/4.9 stay incomplete/review.

The new deferred-work entry also requires refreshing its own evidence-record SHA
in delivery/identity.json. No requirement references that record; existing116
requirement bindings and rendered status/wording remain unchanged. Revalidated all
source/config/built/evidence hashes and requirement bindings;13 delivery tests/
57 subtests pass after refresh. The known HTML-anchor link limitation remains.
