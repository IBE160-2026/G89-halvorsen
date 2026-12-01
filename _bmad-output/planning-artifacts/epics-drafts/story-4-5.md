---
epic: 4
story: "4.5"
status: approved-for-planning
dependsOn: ["1.3", "2.1", "3.1", "4.3", "4.4"]
updated: 2026-12-01
---

### Story 4.5: Prepare complete study requests and block unverified external transfer

As a student using my own PDF,
I want each proposed AI request checked against my current acknowledgement, the accepted source text and verified service and spending limits,
So that my material cannot be sent on the strength of an incomplete prompt, outdated permission or an unsupported safety or cost assumption.

**Acceptance Criteria:**

**Given** an accepted SourceReady snapshot and the existing parent-owned session/attempt contracts,
**When** the backend locally prepares a proposed Summary, Flashcards or Quiz request,
**Then** a strict app-owned request-plan contract binds the exact assembled request, selected function, fixed language/summary level, source snapshot and relevant verified configuration to the current session/attempt without exposing that internal plan to the browser,
**And** the owner checks the lease before access and the active acknowledgement of external processing for this accepted upload, even when the same device file was used in an earlier session; manual retry/function changes in the same valid session reuse that acknowledgement,
**And** missing acknowledgement, ended/expired/unknown identities, a superseded attempt or an unaccepted/replaced snapshot cannot produce an eligible plan; local preparation cannot renew a lease by itself,
**And** PDF/model text, client-supplied flags, filenames or worker/status completion cannot authorise transfer or choose routing, settings, budget, schema or tools,
**And** this local computation performs no external check/model call or automatic generation continuation; eligibility is a necessary precondition, not a transferable browser permission or proof that a later outbound request has been admitted.

**Given** a current accepted immutable original-page map and its separate retained, source-eligible text scope,
**When** the request builder assembles any supported function and language/level variant,
**Then** the complete retained original-language text is included on every attempt with immutable app-owned 1-based physical-page markers and boundaries that preserve exclusions and separate supporting passages; excluded text never becomes eligible merely because it exists in the original map,
**And** app instructions and the canonical untrusted-candidate output schema are separate from document data; source text that imitates instructions, delimiters, page markers or JSON cannot overwrite the authoritative mapping or configuration,
**And** Summary instructions request the chosen Brief/Detailed structure and source-backed explanations, while Flashcards/Quiz use the fixed study language independently of Summary level, normally ten varied grounded items or fewer when justified; Quiz requests four alternatives, one unambiguous key and a source-backed wrong-answer explanation,
**And** each function requires original supporting quotations/pages, with separate references where multiple passages contribute; location is never described as factual verification and the existing strict shape/source acceptance rules remain mandatory later,
**And** no generated Summary replaces PDF text for cards/Quiz; no retrieval, chunk/synthesis, input-selection model/tool, OCR, reconstruction, source translation, page cutting, padding, fallback or extra call is introduced,
**And** only required study text/markers/instructions/schema and app-owned protocol configuration enter the proposed body: no raw PDF, private local path, credential, session identifier or practice/progress record is added as model content.

**Given** the adopted provisional OpenRouter model/route and separately supplied verification evidence,
**When** the local eligibility gate checks the proposed external destination,
**Then** it requires explicit server-owned live configuration and evidence applicable to the actual selected service, upstream endpoint and account settings, covering permitted material use and documented retention, training/sharing, deletion, region/access and payment conditions before real transfer,
**And** `google/gemini-3.5-flash-lite` and proposed `google-vertex/global` remain provisional until verified and evaluated; historical advertisements, an environment key, fixture values or a different endpoint/account do not prove current availability, policies, required parameters or quality,
**And** one fixed model and explicit upstream endpoint, no provider/model fallback, no tools, no transport/application retry and no output repair/refill are required configuration for the later HTTPX/Pydantic adapter; missing/unverifiable required capabilities block eligibility without substitution,
**And** visible external-sharing restrictions/current-upload acknowledgement remain required; any no-storage/no-training/automatic-deletion claim must be supported and upheld for the selected configuration, and local cleanup never implies provider deletion,
**And** evidence records distinguish confirmed, unknown and blocked facts and are rechecked when the relevant service/account/configuration changes; they contain no keys/private source material, cannot masquerade as a new spending authorisation and are not fetched automatically by this local gate,
**And** actual account lookups/settings changes or external checking require their separately applicable authority; planning and owned fixture tests perform none and cannot mark the real configuration verified.

**Given** the exact assembled instructions, full retained text, page markers, schema and protocol representation for an otherwise eligible request,
**When** the backend checks complete-request context and output capacity locally,
**Then** it uses a documented, verified exact count or conservative upper-bound method applicable to the chosen endpoint/tokenisation/protocol, covering all input overhead plus reserved output and any billed/context-consuming reasoning without omitting or double-counting documented dimensions,
**And** all relevant combined and separate input/output/context limits must fit, including the adopted `max_tokens=8192` ceiling per attempt with its actual reasoning/visible-output semantics; neither 8,192 visible tokens nor old advertised context capacity is assumed,
**And** the inclusive 100,000 retained Unicode-code-point limit is independently enforced, but characters, PDF size, a fixed character-to-token ratio or an unverified local tokenizer cannot establish context fit,
**And** unavailable proof, a changed body/schema/route or any exceeded bound gives a safe blocked result before content transfer, without truncating/selecting pages, reducing required content, changing the route/output limit or invoking an external token check to make it fit,
**And** complete request construction and these checks are local stages of the later single 120-second generation deadline from admission through response/source validation; they grant no separate resettable timeout or hidden queue.

**Given** verified context fit and verified maximum rates for every billed dimension of the exact proposed request,
**When** the owner computes its conservative monetary bound for later numeric admission,
**Then** the calculation includes all input/output/reasoning and other applicable billed dimensions, using exact or conservatively upward-rounded amounts and the adopted maximum US$0.30 input/US$2.50 output per million token bounds; unverifiable/higher rates or unsupported charge semantics block without calling the service,
**And** US$0.35 remains only a conditional reservation seed when the complete verified conservative upper bound fits within it, never an automatic per-call charge, input-fit proof or permission to enlarge the seed/project budget,
**And** actual project-key lifetime usage/remaining allowance/no-reset-limit and settlement-delay semantics must be verified separately; the provider-side US$5 lifetime limit and the local US$5 total-project known charges plus held reservations are both required, with no automatic session/restart/key/schedule reset or all-in fees/taxes guarantee,
**And** preparing an eligible plan neither reserves money nor grants transfer permission: the later owning operation must atomically secure capacity and durably reserve the verified bound through Story 4.4 immediately before transfer, while rechecking current session/attempt/acknowledgement, exact body and applicable configuration,
**And** a plan cannot be reused for another function/snapshot/attempt/body or survive ending/configuration invalidation as authority; preflight observations of remaining funds are never a substitute for atomic admission,
**And** the accounting boundary receives numeric data only, without the plan/source/session/provider identities; no real budget file, account query, purchase, provider limit setting or spending authority is created by writing this story.

**Given** failed or successful local eligibility checking, navigation, session ending or default saved-demo operation,
**When** the preparation result is returned to its owning service or discarded,
**Then** failures use the canonical safe typed outcome for missing setup/permission, context/cost limits or ended/stale state, preserving accepted material and practice for a valid active session and offering applicable setup guidance or manual recovery through existing UX when integrated,
**And** no source text, assembled prompt, internal plan, private path, key, raw provider payload or technical policy/schema detail enters ordinary app/error/SDK logs or learner messages; no content-bearing preflight history/cache or financial dashboard is introduced,
**And** ephemeral request content follows the existing attempt/session cleanup rules, cannot retain ended study objects for cost settlement and cannot republish or reconstruct a session; navigation alone does not invalidate current work or force a view change,
**And** read-only status/heartbeats/source inspection/practice/restarts trigger no preflight-driven external call, automatic retry or extra generation, and a local check is never presented as live generation or as a completed Summary,
**And** saved-demo build/start/health/core learning bypass live preparation entirely and require no key, provider/account/token/budget request, cost-file access or initialisation even when the host has a dummy key; failed live eligibility cannot silently substitute demo material,
**And** the story introduces no student mode switch, key form, additional consent screen or separate extraction/generation step; the approved visible startup and English error/status patterns remain the integration contract.

**Given** owned source/configuration/accounting fixtures and an in-process request-plan harness with network access disabled,
**When** the builder and eligibility gate are verified independently of a future transport or browser continuation,
**Then** cases cover all four Summary language/level variants and both languages for cards/Quiz, full text/physical page identity, excluded gaps, multiple passages, hostile instruction/marker/schema-like data and absence of app-added device paths/credentials/session/progress in the model body,
**And** tests cover exact/below/above retained/context/output/cost boundaries, schema/instruction/marker overhead, reasoning/other billed dimensions, unverified counting methods, changed rates/route/account facts and the conditional US$0.35 seed without changing adopted limits,
**And** tests reject missing/reused cross-session acknowledgement, expired/superseded/replaced sources, mutable/mismatched plans, absent policy/permission/parameter/charge evidence and stale monetary observations; a prepared plan alone cannot reserve, publish or send,
**And** tests distinguish valid same-session retry/function acknowledgement reuse from a new upload, and verify inert failure handling, existing-state preservation, end/cleanup, no ordinary content logs and no provider/ledger interaction in saved-demo flows,
**And** fixture values are clearly labelled and never treated as real endpoint availability, account/terms verification, actual cost/context proof or live learning-quality evidence; unresolved real verification remains blocked,
**And** implementation evidence records only permitted contracts/configuration revisions and sanitised outcomes; actual outbound generation/settlement/publication, browser one-shot integration and full T1–T3 evaluation remain later requirements, not prerequisites for these local tests.

**Traceability:** Implements local complete-request assembly and eligibility under AR-8–AR-12/AR-22–AR-23 (AD-5–AD-9/AD-14), consuming accepted scope from AR-2/AR-5–AR-7 and existing contracts AR-1/AR-31. Establishes the local backend gates for FR-44–FR-46 and preserves FR-2/FR-4/FR-5/FR-14/FR-18, FR-38/FR-40–FR-42; actual transfer enforcement and content delivery still require later transport integration. Prompts consume FR-6/FR-8/FR-9/FR-28–FR-30/FR-34–FR-37 without declaring generated output correct. Applies NFR-1/NFR-3/NFR-4/NFR-5, AR-3/AR-4/AR-11/AR-13/AR-17 and AR-29–AR-30 lifecycle/admission constraints; SR-2–SR-4; EV-6–EV-8; UX-DR6/UX-DR14/UX-DR16/UX-DR18–UX-DR19. Existing source/practice UX and NFR-2 inert rendering remain unchanged downstream; no preflight result substitutes for semantic/source-quality evaluation.

**Scope and sequencing:** Depends only on approved 1.3/2.1/3.1/4.3/4.4 and their earlier prerequisites. Deliver one small local request builder/eligibility module consuming existing session/source/candidate schemas, a documented operator verification checklist and fixture-based boundary tests; no parallel verification service, new schema family, frontend redesign or outbound transport is needed. Use supplied verified facts when available and explicit blocked states otherwise; real account/provider investigation or material transfer requires the relevant separate authority. Later transport must recheck this exact plan and durably reserve before its single outbound request, then validate/settle/publish; this story does not implement or declare that chain complete. The final demo PDF still requires Camilla's personal choice/approval before Story 1.2 implementation; native startup works and Docker stays optional. Drafting performs no PDF processing, credential/account access, real ledger creation, endpoint lookup, model/token call, purchase or publication.

**Review status:** Approved by Camilla on 1 December 2026, with all seven acceptance blocks and proposed scope unchanged. The canonical approved story is in [epics.md](../epics.md#story-45-prepare-complete-study-requests-and-block-unverified-external-transfer). Planning approval supplies no implemented gate/tests, actual provider/account/material verification or permission for transfer/spending.
