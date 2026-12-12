# Story 4.8 — authorised pilot preflight, 11 December 2026

**Generation blocked; pilot not performed; protocol not frozen.** No PDF content
has been sent externally. Camilla authorised local inspection, OpenRouter/Google
Vertex processing and private evidence for the exact selected pilot file, subject
to material/safety checks, and at most4 API calls/US$1.05 total without retries.
This is no approval for the full matrix, other PDFs, publication or GitHub push.

## Observed local evidence

- Pilot source ID: `PILOT-T1-6P`; SHA-256
  `60e8e03ef19f8f325c0c99aa268ed7de3666e22bf6ac08a2ad5d0ae59e2da363`.
  141729 bytes,6 physical pages,9878 extracted code points. Existing supervised
  worker and retained-source acceptance passed with proper ownership/cleanup.
  An initial standalone harness omitted its required owner marker and was correctly
  rejected; no parser/limit/fallback change was made.
- All six original pages rendered using local PDFKit and visually inspected;
  native text inspected in full. No obvious personal, credential, customer or
  transaction secrets found. Educational named-company examples were observed.
  This is a limited content review, not a rights/sensitivity guarantee.
- Suitable short, native-readable pilot material with unchanged five-core/ten-point
  rubric. A private original-page-supported draft map was prepared; it is neither
  pilot-calibrated nor frozen. This six-page Norwegian input differs from PRD's
  original ten-page English T1. It does not replace the original full-case T1 or
  establish permissions for T1.pdf/T2.pdf/T3.pdf.
- `T1-live-pilot.pdf`, `T1.pdf`, `T2.pdf`, `T3.pdf` under `test-data/pdfs/` are all
  Git-ignored and none is tracked. Only the selected pilot PDF was opened.
  Source text, page renderings, draft maps and sanitised control evidence remain
  private/ignored, access limited to Camilla and authorised local reviewers;
  review at pilot/Epic4 review, delete redundant disposable copies after acceptance
  or owner request while preserving originals/permission history.

## Authorised control request

Used **1 of4** calls: one GET `https://openrouter.ai/api/v1/key`, no study material,
no redirects/proxy inheritance/retries, bounded response and fixed sanitisation.
An exclusive private attempt claim prevents automatic repetition. Raw response,
key, key label and identity-bearing fields were not saved or emitted.

Observed HTTP200; authentication passed. The key reports limit US$5,
limit_remaining US$5, usage US$0, limit_reset null. These are observations for this
key, not proof of whole-project historical charges/holds, account privacy settings
or settlement behaviour. **0 generation calls**,3 calls remain. No real production
budget was initialised and no paid-generation cost is claimed.

## Public verification and owner's later clarification

Owner confirms a dedicated project key/US$5 cap, no known earlier project charges
on other keys, training/sharing disabled, Google ZDR off, and acceptance of Google
Safety Retention for this pilot. These are owner attestations, not independent
account inspection. Region and other content logging remain unverified.
No additional API call or credential read was used for this update.

| Published fact | Verified public source |
|---|---|
| Input/context1,048,576; maximum model output65,536 | [Google model card](https://docs.cloud.google.com/gemini/platform/models/gemini/3-5-flash-lite) and [input/output guide](https://docs.cloud.google.com/gemini/platform/models/guides/gemini-3-5-flash-lite) |
| App output8192 includes thinking/final tokens under documented output cap | [Google thinking limits](https://docs.cloud.google.com/gemini/platform/models/capabilities/thinking), [OpenRouter reasoning mapping](https://openrouter.ai/docs/guides/best-practices/reasoning-tokens) |
| Standard Vertex input/output US$0.30/US$2.50 per million | [OpenRouter model prices](https://openrouter.ai/google/gemini-3.5-flash-lite) |
| Platform fee applies to credit purchases, not each inference request; no purchase is planned | [OpenRouter pricing](https://openrouter.ai/pricing) |
| Google Safety Retention can keep flagged prompts up to90 days for abuse monitoring, not training | [OpenRouter Google policy](https://openrouter.ai/docs/guides/features/zdr) |
| Fixed Vertex global route gives no EU residency guarantee; regional variants have different rates | [Regional routing](https://openrouter.ai/docs/guides/features/in-region-routing) |

Exact Decimal arithmetic:1,048,576×0.30/1,000,000 +8192×2.50/1,000,000
= US$0.3350528 per request; three = US$1.0051584. This conditional token-price
envelope fits the existing0.35/1.05 limits using even the full published input
maximum, provided the exact standard route/output mapping and absence of auxiliary
charges hold. It is not an actual token count, complete billing guarantee or proof
that this request fits the context. Regional/Priority rates do not satisfy current
rate ceilings and are not substituted. No paid service, plan or credit purchase.

Existing builder produced private, disabled nb/brief drafts with outbound denied:
Summary15228 bytes, Quiz14040, Flashcards13740, each with body/schema hashes.
Nothing was admitted or sent. Bytes are not tokens. The reviewed official
[local tokenizer loader](https://raw.githubusercontent.com/googleapis/python-genai/main/google/genai/_local_tokenizer_loader.py)
lacks the exact model entry. Full system/source/schema/protocol token/context and
all-charge/settlement evidence remains unresolved; no neighbouring-model tokenizer,
arbitrary overhead allowance or remote token probe was used.

## Owner confirmations complete for this pilot

Camilla now confirms US$5 usable account balance, Input & Output Logging off,
no known active external log destinations, training/sharing off, global processing
without EU guarantee approved for the exact pilot PDF including Google Safety
Retention, and automatic top-up off. Recorded as owner confirmations; no additional
account API was used. No repeat of these questions is needed without new evidence.
Scope remains the exact pilot file,4 calls total/US$1.05, no automatic retries.

## Fastest-safe-path recommendation — research only

- Current3.5 Flash-Lite: official [remote CountTokens](https://docs.cloud.google.com/gemini/platform/models/capabilities/get-token-count)
  supports the model, but needs Google API authentication and additional authorised
  requests carrying countable input. It does not fit the existing1 control+3
  generation call envelope without revising that plan. None was executed.
- No documented complete-request local token upper bound was found for3.5. Its
  context maximum bounds capacity/cost, not this exact request's token count/fit.
- Recommend **evaluating google/gemini-3.1-flash-lite through the same Vertex
  recipient locally first**. Google's [official loader](https://raw.githubusercontent.com/googleapis/python-genai/main/google/genai/_local_tokenizer_loader.py)
  maps this exact model to Gemma4; the [local counter](https://raw.githubusercontent.com/googleapis/python-genai/main/google/genai/local_tokenizer.py)
  handles contents, system instructions and typed response schemas. The exact
  request conversion/protocol coverage must still be demonstrated before admission;
  model-name support alone is not full-proof acceptance.
- [Google model card](https://docs.cloud.google.com/gemini/platform/models/gemini/3-1-flash-lite)
  confirms structured output,1,048,576 context and65,536 maximum output.
  [Vertex standard prices](https://openrouter.ai/google/gemini-3.1-flash-lite):
  US$0.25 input/US$1.50 output per million, below current rate ceilings. Keeping8192
  output gives a conditional maximum-input token-price envelope US$0.274432 per
  request/US$0.823296 for three, not a live bill guarantee or quality result.
- No dependencies/model/profile changed, no PDF/key read, no model/count API called.
  First local validation must pin SDK/tokenizer assets, count all supplied fields,
  reject unsupported coverage without logging source, and preserve existing gates.
  A successful local check would support requesting approval for a model/protocol
  revision with focused BMAD review; existing code deliberately accepts only3.5.
  No silent fallback or increase of4-call/US$1.05 authority.

## Remaining technical gate

### Conditional3.1 model approval: local validation failed

The owner conditionally approved3.1 if all app/source/token/cost requirements are
confirmed. Isolated google-genai3.7.0 initialized the exact official local tokenizer,
but the offline synthetic diagnostic found incomplete schema coverage: each actual
Summary/Quiz/Flashcard native JSON schema counted7 tokens, identical to text/system
alone. Enlarging a typed direct description changed8→1508; descriptions under
any_of stayed7→7 and defs/ref stayed8→8. Strict native-schema conversion also failed
for all three contracts. No schema fields were discarded to force acceptance.

Reproducer: isolated `python evaluation/epic-4/check_model_tokenizer.py --cache-dir <populated-cache>`
using isolated google-genai3.7.0/transformers5.27.1/tokenizers0.23.3. It denies outbound
connections and uses only synthetic text/public contracts; expected exit1 reports
coverage failure. Its output can never certify full request coverage. The installed
[official counter](https://raw.githubusercontent.com/googleapis/python-genai/main/google/genai/local_tokenizer.py)
ignores response_json_schema and does not traverse these typed union/reference fields.
The upstream main link is background; tested SDK3.7.0 counter SHA256 is
`f7cf0985af5b1630b45e1ae151720c13976b8b832f9d482e6f885c3cc60cd1ef`, tokenizer
snapshot `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`. The diagnostic reports public
asset hashes, dependency versions, safe failure stages and strict conversion results.

Therefore the conditional approval is not satisfied: no runtime model switch,
quality/source-citation claim or generation. Published structured-output capability
and the conditional US$0.823296 three-request token-price envelope remain candidate
facts, not full admission/billing proof. A verified full-schema/protocol counting
method is required; remote counts would require a separately approved call plan.
No new provider calls, key/PDF reads, production dependencies or app changes.
Existing owner permissions and4-call/US$1.05 limits remain;1 used,0 generations.

The exact model/full-request token/context proof and complete charge/settlement
proof are still not established. The published token-price envelope does not
replace those prerequisites. Public research checked the exact-model SDK mapping
again and alternative local-tokenization references without finding verified exact
support; no neighbouring-model estimate or external counting service was used.

A pure local admission check rebuilt all three private drafts with outbound denied:
with missing evidence, both disabled and enabled candidate configurations returned
`setup-required` for every function (six checks). This created no Service/transport,
credential access, real budget or external request. No production code changed.
Existing BMAD gates stay active; unsupported proof is not recorded as confirmed.

Developer/operator must establish the supported full-protocol counting/bound method,
finish charge/settlement evidence, reconcile accounting and compose/review the real
service. This is a technical blocker, not a missing owner permission. No further
owner account action is requested now. The pilot remains unperformed/unfrozen;
1/4 calls used,0 generations,3 left. No PDF transfer or push.


## Revised owner authority: original model, estimates and US$1.50

The owner now keeps google/gemini-3.5-flash-lite, authorises a conservative estimate
instead of exact counting, and raises only the T1 pilot ceiling to US$1.50.
At most three further API sends remain, without retries. Earlier US$1.05 and exact
counting requirements above are historical and superseded only within this exact
approved pilot scope; other security/source/routing gates remain active.

Concrete implementation/admission revision is in
[the pilot execution draft](spec-4-8-run-authorised-estimated-token-pilot.md).
The existing US$0.35 reservation need not rise: full model input plus8192 output at
standard capped rates is US$0.3350528/request, US$1.0051584 for three. Add enforced
provider rate/request-price filters and retain unknown-charge holds; do not assume
an unverified billing dimension is zero. No extra account/token-control API needed.
The engineering estimate is explicitly not an exact count or a proven upper bound.
Existing private draft estimates leave ample context headroom; rebuild final bodies
before admission. Production/live composition is not yet implemented or authorised
by the draft itself. BMAD dispatch Checkpoint1 is required for the concrete revision
because implementation includes irreversible external sends; no new API call has
been made. All earlier owner material/account/privacy confirmations stand.


## Executed pilot attempt — recorded12 December 2026

Reviewed local composition and22 individually referenced gates passed, including
original3.5/Vertex global profile, supported runtime lock, exact file/approval/code/
map hashes, metadata-only credential continuity, explicit estimated input187808,
8192 output, enforced price caps, same US$0.35 reservation and US$5 protection.
A fresh six-page preparation passed before backend credential loading. Only the
approved retained study text/schema/instructions were sent in one real Summary POST.

At11 December23:58:12 Europe/Oslo the run began; Google returned HTTP400,
INVALID_ARGUMENT: Request contains an invalid argument. No argument detail or
usage.cost was supplied. Summary was rejected service-failed, then accounting-
unresolved stopped the runner. The first bounded redacted response, typed candidate
record, request bindings, source snapshot and failure/accounting records are private.
No credential value was read into chat/logs/frontend/Git; no further API call/retry.

Total2/4 calls used: account GET + one generation attempt. No accepted Summary,
Quiz or Flashcards; two slots remain. Ledger known0/held350000000 nanodollars:
actual failed-attempt charge is unknown, never inferred zero. Preserve ledger/claim
history independently of disposable evaluation copies. Process/session/child/scratch
cleanup completed; numeric hold and call02 claim persist. Existing private owner/
review/delete conditions remain, with monetary accounting explicitly non-disposable.

Next actions: verify actual charge in OpenRouter Activity and reconcile existing
hold; diagnose request INVALID_ARGUMENT locally. Its precise cause is unverified;
no unsupported-parameter theory is labelled proven. One retry plus Quiz/Flashcards
needs at least three more generations, exceeding the two remaining slots: a concrete
revised call approval is required before that complete sequence. No such approval
is requested or inferred before a reviewed fix exists. Full Story4.8/pilot quality/
practice UX/calibration/freeze remain blocked; no candidate/full-matrix pass.


## Offline schema compatibility repair —12 December 2026

The full retained error has no fieldViolations or named argument: exact remote
attribution cannot be recovered from this response. Local official google-genai3.7.0
Schema validation rejects Summary `properties.blocks.items.discriminator`/`oneOf`
and `$defs`, practice `version.const`, `$ref`/`$defs`; native integer enum `[2,3]`
also fails its string-enum representation. These are reproducible native-profile
incompatibilities, not proof of OpenRouter's internal conversion or the first
remote validation failure. Google's native Schema reference documents anyOf,
string enum elements and numeric bounds; complex schemas can also cause400.

A constraint-equivalent wire projection now inlines local definitions, converts
constants to singleton enum/exact bounds, contiguous integer enums to exact ranges,
and only proven disjoint object/tag unions to anyOf. Canonical application models,
strict source validators, additionalProperties=false and other constraints remain.
Unsupported transformations fail closed. All3 corrected schemas pass native and
strict conversion in the retained [offline SDK probe](../../evaluation/epic-4/check_vertex_schema.py).
243 initial targeted tests passed;152 affected post-review tests passed, with all
four review findings fixed and complete reviewed wire hashes pinned in regression
checks. No runtime SDK dependency, actual API call, key read or ledger change.

[Repair spec](spec-4-8-fix-vertex-response-schema.md) records evidence and limits.
Changed wire/body/code hashes invalidate old proof; previous attempt/authority
artifacts stay immutable. Cost could not be checked: browser host unavailable and
native Computer Use permission denied. No Activity page loaded or billing API
queried. Actual cost remains unknown, US$0.35 stays held and2/4 calls remain used.
A new attempt is not performed or authorised by this repair; provider acceptance
and exact remote root cause require a separately approved, reconciled retest.
