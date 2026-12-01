---
epic: 4
story: "4.6"
status: approved-for-planning
dependsOn: ["1.3", "2.1", "3.1", "4.5"]
updated: 2026-12-01
---

### Story 4.6: Create source-checked study material with one bounded AI request

As a student using my own PDF,
I want an explicit generation attempt to return complete source-checked study material or a clear recoverable failure,
So that I can use the same Summary, Flashcards and Quiz contracts without hidden calls, lost practice or unaccounted costs.

**Acceptance Criteria:**

**Given** a current SourceReady session and an explicit Summary, Flashcards or Quiz request through the existing typed API/service boundary,
**When** the parent admits that function attempt,
**Then** it validates the current lease, app-owned identity/attempt, fixed settings and upload acknowledgement and acquires the existing one shared upload/PDF-or-generation heavy slot atomically, without another workspace, hidden queue, eviction or a second acquisition of the same permit,
**And** duplicate/replayed admissions for an already admitted attempt cannot start another outbound request; backend rejection or read-only current status/outcome is safe, and a permitted manual Try again creates a distinct current attempt rather than replaying a possibly billed call,
**And** a busy result after preparation preserves the accepted snapshot/ready content and requires manual recovery, not automatic polling admission or a new PDF extraction,
**And** preparation-worker completion, status polling, navigation, source inspection and accepted-set practice/restarts cannot initiate generation; the initial Summary still requires the current browser intent through the later one-shot integration,
**And** the route delegates to the existing state-owning service, which alone composes gates, accounting, the adapter and validators; adapters return untrusted data/charge metadata and never mutate study state or publish results.

**Given** an admitted current attempt and Story 4.5's exact complete request plan,
**When** the service is about to allow external content transfer,
**Then** it verifies actual live configuration/material/spending authority, applicable service/account evidence, whole retained-text/context/output/cost fit and current acknowledgement against that exact body/snapshot/function/configuration, without treating an earlier eligible plan or a browser flag as final authority,
**And** it durably reserves the verified conservative bound through Story 4.4 before transfer, serialising numeric admission so concurrent arrivals cannot reuse remaining funds; failed/missing/corrupt/unknown ledger state blocks sending,
**And** cancellation, expiry, supersession or changed configuration/body while local preparation/reservation is underway is rechecked immediately before dispatch; invalidated work cannot send using its previous permission, and a provably unsent reservation is released only through the existing verified accounting rules,
**And** the adopted US$5 total-project/lifetime-no-reset limits, max_tokens=8192 and verified maximum rates/all billed dimensions remain binding; US$0.35 is only the conditional seed under 4.5, with no silent increase, reset, text cutting, weaker schema or alternative route,
**And** setup/terms/context/accounting problems stop before transfer without an external token/content check; an environment key alone never enables live operation or authorises use.

**Given** all current gates and durable reservation have passed,
**When** the parent-owned HTTPX adapter dispatches the generation request through OpenRouter,
**Then** one explicit admitted attempt makes at most one outbound generation request to the verified fixed model and explicit upstream endpoint, with transport/application retries, provider/model fallback, tools, automatic repair/regeneration/refill and unverified redirect/replay disabled,
**And** the exact checked complete body and required verified parameters are used, with credentials/routing confined to the backend; no orchestration agent, selection model, second content check or partial model stream is introduced,
**And** response receipt/decoding respects contract-owner-defined resource/length limits and does not accumulate unbounded raw payloads; extraction-child JSON/RSS limits are not silently redefined as provider-response limits,
**And** one total 120-second monotonic deadline starts at generation admission and includes local preparation/reservation, connection/receipt, complete decoding and structure/source validation; per-read activity, retry or phase transition cannot restart it,
**And** unavailable service, rate limit, authentication/routing/parameter failure, refusal, truncated/incomplete response or deadline expiry produces the canonical safe failure without publishing fragments or making another request; potentially billed work is not declared free,
**And** heartbeat, status, ending and cleanup remain responsive outside the heavy slot and long-held session locks; expiry/ending/supersession invalidates first and cancels/closes the owned request/task without depending on a UI tab change, while navigation alone leaves valid work relevant,
**And** timeout/local cancellation cannot promise provider cancellation, deletion or stopped billing; permit release follows actual local request/task/content cleanup, using the existing five-second release target and 31-minute orphan-cleanup bound while the service operates.

**Given** a complete timely transport response for the admitted function,
**When** its untrusted candidate is passed through the existing canonical Pydantic and source validators,
**Then** the whole strict required shape is checked first, including fields/types/lengths and Quiz four-option/key requirements; malformed structures reject the whole response before any item filtering, without coercion/repair or salvaging malformed fragments,
**And** every nonempty quotation must verify on its cited physical page in eligible original text, exact first then NFC plus collapsed whitespace only, with backend-resolved original highlight segments and no crossing excluded gaps, fuzzy matching, translation or changed punctuation/case/numbers,
**And** any invalid Summary reference withholds the entire new Summary; for an otherwise structurally valid card/Quiz set, any invalid reference removes its whole item even alongside valid references, with a nonempty usable subset carrying actual count/notice and zero usable items failing,
**And** separate contributing passages remain individually inspectable; app-owned filename, session/attempt, fixed choices, counts and later practice scores/actions cannot be selected or overridden by model output,
**And** accepted typed content, attached original-language sources and observed omission/reduced-set notices use the same contracts as the saved demo, without HTML/Markdown interpretation, remote resources, new source-content fetching or a factual-verification claim,
**And** schema/location acceptance is not semantic correctness or language-quality proof; those unchanged human evaluation obligations remain open, with no automatic model judge or repair call.

**Given** a validated result or a typed generation failure,
**When** the service finalises the attempt for delivery,
**Then** it checks the deadline and current valid session/function attempt again and atomically publishes only the complete accepted result/sources/notices; ended/expired/superseded/cross-session or late output cannot repopulate or mutate another/current result,
**And** relevance belongs to the function attempt rather than the selected tab; successful background completion cannot force navigation or replace unrelated accepted Summary/cards/Quiz or practice,
**And** busy/setup/service/timeout/structure/source/zero-item failures preserve accepted active-session material, quiz draft/locked answers/result and card position, with detected safe reasons and only useful manual retry/setup/another-PDF recovery under existing UX,
**And** processing reports the operation actually running and ends on success/failure; technical keys, provider payloads, schema/policy details and private paths are not learner-facing errors, and no failure silently becomes saved demo material,
**And** accepted practice/review/restart and View source continue to use the attached in-memory records without generation; changed language/detail/PDF still requires confirmed New session rather than new variants in the same session.

**Given** a reserved request that may have incurred cost, regardless of its study outcome,
**When** the operation receives trustworthy documented actual account-charge metadata or ends with uncertainty,
**Then** numeric settlement through Story 4.4 records actual charges even for HTTP/model/validation failure, timeout, stale output or ended sessions, using verified account usage.cost semantics rather than model text or upstream estimates,
**And** only reconciled unused funds are released; missing/delayed/ambiguous usage or lost correlation keeps amounts held or blocks further live use, without automatic metadata lookup, repeat generation, assumed-zero charge or resetting limits,
**And** duplicate/delayed delivery cannot double-charge, settle a different reservation or release a newer hold; above-reserve actual charges are recorded truthfully and block more live admission instead of clipping costs or expanding the allowance,
**And** accounting failure cannot silently report successful settlement or erase a hold; existing accepted practice remains available while safe numeric reconciliation is required, and no new live call bypasses the unresolved failure,
**And** settlement receives numeric data only and cannot keep study task/source/session objects alive; transient source/prompt/response/request copies and handles are released on every local completion/cancel/ending path, without retaining ordinary study history or content-bearing app/SDK/error logs,
**And** local cleanup never resets monetary state, deletes original device files/shared approved demo assets or promises provider retention/deletion behaviour; one live API instance and the existing native/optional-Docker cost-directory rules remain in force.

**Given** owned source/candidate fixtures, isolated numeric test storage and a fake/in-process HTTPX transport with external network disabled,
**When** the complete backend service chain is tested independently of the future browser continuation,
**Then** tests cover all four Summary language/level combinations and both languages for cards/Quiz, successful full source attachment, reduced valid sets/actual counts and strict whole-structure-before-source failure rules, including a bad reference beside a valid one, zero items, excluded gaps and hostile model fields/markup,
**And** instrumented tests prove zero transfers for failed/changed permissions/context/cost/reservation gates, one generation dispatch per admitted attempt, safe duplicate/race/busy handling, no retries/fallback/redirect replay, and a distinct manually requested retry with its own held allowance,
**And** slow/oversized/incomplete receipt, connection/local-validation delays, deadline boundaries, disconnect/cancel/ending/expiry, late/cross-session results and simultaneous control requests verify the total deadline, bounded handling, responsiveness, state preservation and actual local resource release rather than only checking HTTP status codes,
**And** numeric scenarios include successful/invalid/stale/ended potentially billed responses, unknown/delayed/duplicate/above-reserve usage, reservation/settlement write failures and restart holds, without retaining study content or treating mock charges as actual usage,
**And** saved-demo build/start/health/learning remain key/account/provider/token/budget/ledger-free even with a dummy host key; live failure never switches adapters silently, and native macOS/Windows plus affected optional-Docker behaviour have separately recorded evidence or explicit unverified/blocked status,
**And** contributor/operator instructions distinguish local transport fixtures from separately authorised real provider/account/context/charge verification and full T1–T3 quality evaluation; no fixture finalises the candidate, proves real costs/terms or relaxes any PRD threshold.

**Traceability:** Completes the planned backend orchestration boundary for AR-1/AR-8–AR-12/AR-19–AR-23 (AD-5–AD-9/AD-13/AD-14), over the accepted source policy AR-2/AR-5–AR-7 and existing canonical contracts AR-31. Enforces FR-45/FR-46 transfer gates while preserving FR-44 disclosure; delivers through existing FR-6/FR-8/FR-9/FR-28–FR-30/FR-34–FR-38/FR-40 contracts, with FR-2/FR-3/FR-4/FR-5/FR-14/FR-15/FR-17/FR-18/FR-39/FR-42 lifecycle and demo constraints. Applies NFR-1–NFR-5, shared admission/lease/cleanup AR-3/AR-4/AR-13/AR-14/AR-17, AR-24–AR-30 native/Docker/one-shot constraints, SR-1–SR-4 and EV-4/EV-6–EV-8. Reuses UX-DR14/UX-DR16–UX-DR19 error/status/data contracts and preserves UX-DR8–UX-DR13 practice/source rules; full rendered one-shot/accessibility/observed UX and EV-1–EV-3/EV-5/EV-9 live evidence remain later acceptance work.

**Scope and sequencing:** Depends only on approved 1.3/2.1/3.1/4.5 and their earlier prerequisites, including source acceptance and durable accounting. Connect one small backend service/HTTPX adapter to the existing builder, state authority, validators and numeric accounting; reuse the same typed result/source contract instead of another live-only schema/UI or QA framework. The isolated harness can complete this increment without future browser code or real calls; verified real configuration/permissions are required before any separately authorised real transfer, and absent proof remains blocked. No new model selection, OCR/RAG, extra infrastructure, student mode/key/cost controls or automatic continuation is introduced. The personal final-demo-PDF gate before 1.2, native startup and optional Docker remain unchanged. Drafting this story creates no implementation/tests, actual ledger/account/credential access, PDF processing, endpoint/token/model call, purchase or publication.

**Review status:** Approved by Camilla on 1 December 2026 with all seven acceptance blocks and proposed scope unchanged. The canonical approved story is in [epics.md](../epics.md#story-46-create-source-checked-study-material-with-one-bounded-ai-request). This records planning approval, not an implemented adapter/test, verified provider/account/charge facts or authority for external transfer/spending.
