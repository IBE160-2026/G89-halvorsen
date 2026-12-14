# Epic 4 Context: Create reliable study material from an own PDF within verified limits

<!-- Compiled from planning artifacts. Edit freely. Regenerate with compile-epic-context if planning docs change. -->

## Goal

Let a student use a permitted own PDF through the existing fixed-language/detail temporary learning journey, with cancellable preparation, reliable retained sources, explicit generation and verified transfer/context/cost gates. Evaluate the candidate against unchanged quality and effort criteria. The default key-free saved demonstration remains independent. Planning or implementation approval grants no external transfer or spending authority.

## Stories

- Story 4.1: Extract PDF text in a supervised, bounded and cancellable child process.
- Story 4.2: Register and receive a bounded PDF upload with cancellable preparation.
- Story 4.3: Accept reliable retained PDF text and explain known omissions or stops.
- Story 4.4: Preserve project spending and pending reservations across restarts.
- Story 4.5: Prepare complete study requests and block unverified external transfer.
- Story 4.6: Create source-checked study material with one bounded AI request.
- Story 4.7: Start from my PDF and continue through the same temporary study journey.
- Story 4.8: Pilot live study evaluation and freeze the original-source review protocol.
- Story 4.9: Evaluate every live study case against frozen quality and effort criteria.
- Story 4.10: Prepare a traceable examiner handoff with verified delivery evidence.

## Requirements & Constraints

Use one text-based PDF per temporary session, with Bokmål/English and Brief/Detailed fixed before generation; detail affects Summary only. Reject unsupported, protected/password-required, damaged or fatally undecodable inputs. Generate from reliable retained readable text despite uninterpretable visuals/tables, disclosing detected omissions without claiming full-PDF coverage. Stop for insufficient usable text or concrete retained-main-text unreliability. No OCR, repair, source cutting, parser switching or invented completion guarantees.

Treat source/model content as untrusted data, never instructions or tool authority. Enforce strict result shape and original-page/excerpt location checks. Any invalid Summary reference rejects the whole Summary; otherwise structurally valid Quiz/cards lose whole invalid items and require a nonempty accepted subset with true counts/notices. Matching text establishes location, not factual or semantic support. Preserve valid active-session material/progress after a failed attempt; no automatic retries, repair or refill.

Require explicit current-upload acknowledgement and separately verified material/service/upstream/account policies, context and all-charge bounds before each real transfer. Keys, ordinary logs and learner messages must not expose private text, PDF bytes, credentials, paths or raw requests/responses. Retained evaluation evidence requires separate use/access/review-deletion permissions. Local cleanup never proves provider deletion.

Pilot T1 before freezing original-PDF native-readable-text maps and the full evaluation. Evaluate 12 Summary cases and six each Quiz/cards across T1–T3/languages; pilot cases replace none. Brief covers five frozen core points; Detailed covers those plus at least three additional eligible points. Fix short-source adaptations and sampling before full outputs. Review every Summary factual claim, every displayed location and per-case correctness/support/joint outcomes on the same items: at least 9/10, or all when fewer. No unresolved known error passes. Preserve first outputs/failures/corrections/retests; freeze equivalent timing tasks before comparison. Missing evidence stays blocked/unverified, never inferred from fixtures or functional acceptance.

## Technical Decisions

One authoritative API owner controls session/attempt identities, leases, admission and publication. One shared upload/PDF-or-generation reservation; at most two reserved/active/awaiting-cleanup workspaces. Busy rejects without queues/eviction. Hold capacity until actual resources are released, with controls outside heavy work and long-held locks.

Use provisional pypdf plain in a fresh asynchronous child, fixed interpreter/worker, owned input/arguments and minimal environment. No shell, pickle, pool or secret/application assembly import. Pure versioned UTF-8 JSON IPC returns complete current physical-page maps. Bounds are independent and inclusive: 10 MiB PDF, 50 physical pages including textless slots, 1,000,000 original Unicode code points including whitespace and excluded text, 2 MiB received IPC before decoding and 30-second child lifetime including launch and transfer; upload has its own 30-second clock. Sample child RSS every 250 ms and stop at observed 256 MiB; this is a soft watchdog, with monitoring failures closed. Generation permits 100,000 retained code points and one 120-second deadline through validation/publication.

Use one explicit request to provisional `google/gemini-3.5-flash-lite` through verified `google-vertex/global`, without fallback/tools/retry. Include complete retained original text, immutable physical-page boundaries, instructions and the provider projection of the candidate schema; canonical backend validation remains authoritative; Summary never replaces PDF text for practice requests. Verify exact or conservative whole-protocol context fit including schema/reasoning overhead. Local SDK acceptance and character limits do not prove remote acceptance or token fit.

Preserve `max_tokens=8192` and US$5 total-project/provider lifetime-no-reset limits. Verify actual parameters, rates and every billed dimension; maximum adopted rates are US$0.30 input/US$2.50 output per million tokens. US$0.35 is a conditional reservation seed only when the complete bound fits. Durable numeric-only accounting reserves before transfer, records actual costs even on failure/stale results and retains unresolved holds. No automatic budget resets/increases or assumed zero costs; no key alone enables live use.

Invalidate before cancellation/publication, asynchronously terminate/wait/reap, release pipes/tasks and delete only owned scratch before capacity release. Verify parent loss and leftovers independently. POSIX may escalate SIGTERM to SIGKILL; Windows terminate/kill both use TerminateProcess. Lease is 30 minutes since accepted contact, sweep 30 seconds, five-second release target and deletion within 31 minutes while operating; work cannot renew itself. Native macOS/Windows need independent evidence; Windows requires one API process, Proactor and no backend autoreload; optional non-root Docker with signal forwarding/reaping and ephemeral scratch proves neither native parity nor hard child RSS limits.

## UX & Interaction Patterns

Generate Summary coordinates preparation and the single explicit initial request; extraction completion alone grants no SourceReady or generation. Reuse approved English controls/status/error patterns without new mode/key/password forms or hidden saved fallback. Source inspection, navigation, practice and same-set restart never request generation. Confirmed New session invalidates immediately; opening its dialog does not invalidate pending work, Cancel/Escape preserves state, and confirmation clears it and later startup requires fresh selections/acknowledgement. View source keeps contributing original-language passages separate and restores learning position/focus when closed.

## Cross-Story Dependencies

4.1 builds on 1.1/1.3/1.6 before upload and retained-source acceptance in 4.2–4.3. Later generation requires durable costs and current transfer/context gates from 4.4–4.5, then adapter/validation/settlement in 4.6 and browser integration in 4.7. Full evaluation follows 4.8 pilot/freeze; final handoff distinguishes implementation, synthetic checks, real outcomes, remaining platform/accessibility/observed-use evidence and assignment/rubric/deadline verification. Existing approved saved assets and functional flows remain independent.
