---
epic: 4
story: "4.4"
status: approved-for-planning
dependsOn: ["1.1", "1.6"]
updated: 2026-12-01
---

### Story 4.4: Preserve project spending and pending reservations across restarts

As the project owner,
I want known AI charges and conservative pending reservations to survive session changes and backend restarts without retaining study content,
So that later authorised calls can use the existing project budget without silently forgetting spending or treating unknown charges as free.

**Acceptance Criteria:**

**Given** the adopted architecture and a local accounting module being implemented/tested,
**When** the owner defines the canonical ledger and numeric service contract,
**Then** the parent alone owns `.local/ai-study-buddy-costs/budget.json`, containing only known project cost amounts and pending reservation amounts plus necessary schema/version metadata,
**And** amounts use documented exact units/precision or conservative upward rounding, with strict schema/version/finite-value validation before a caller depends on them,
**And** no PDF/text/excerpts/prompts/generated content/progress, filenames, study/session/user/provider identifiers, IP/timestamps, key fingerprints or credentials enter the file, numeric module inputs or persisted sidecars,
**And** the contract accepts numeric accounting data only from the owning backend operation, never authority supplied by PDF/model text, a browser or worker; it imports no session/content/provider service to derive amounts,
**And** explicit setup accepts only verified initial monetary state outside learning UI; missing expected state is not evidence of zero previous spend, and this story neither verifies real account balances nor creates a live ledger/key/account.

**Given** verified existing ledger state and one live API owner,
**When** a reservation, settlement or permitted reconciliation update is committed,
**Then** the parent serialises admission/update operations and uses tested atomic write/replace/flush/error handling so interruption leaves either the previous valid state or the complete next valid state, never a partly written accepted ledger,
**And** concurrent arrivals cannot both spend the same remaining allowance; only one live API instance may own the project, native or container, with conflicts/lost ownership blocked rather than silently merged,
**And** the whole ledger directory, including locks/temp/atomic sidecars, remains Git-ignored and excluded from Docker context/cache/image inputs before transfer; numeric updates introduce no content-bearing temporary/log files,
**And** missing/corrupt/unreadable/unknown-version/unwritable state or failed durable reservation prevents a live transfer instead of reinitialising zero, resetting a limit or proceeding with only an in-memory counter,
**And** native macOS/Windows filesystem/lock/replace/restart behaviour is verified under chosen pins; atomicity on one platform/container is not assumed to prove another.

**Given** a future authorised backend attempt has a separately verified conservative full monetary upper bound,
**When** it requests budget admission before any model-content transfer,
**Then** known charges plus every held pending reservation plus the new reservation must fit the adopted US$5 project-wide model/API usage total, across all functions, sessions, retries and native/container runs,
**And** the reservation is durably recorded before transfer is permitted; no session/reload/restart/schedule, key replacement, new file or failed answer can automatically reset or enlarge that allowance,
**And** the caller's adopted output ceiling remains max_tokens=8192 per attempt with reasoning/visible-output billing semantics verified later; the local ledger does not itself establish prompt/schema/page-marker/output context fit or exact token counts,
**And** the adopted maximum rate bounds (US$0.30 input/US$2.50 output per million tokens) and every other billed dimension must be independently verified before future live admission; they are not claims of current endpoint availability/pricing made by this local story,
**And** US$0.35 is only the conditional reservation seed if the verified complete conservative upper bound fits within it; unsupported or higher bounds stop for review rather than silently increasing the seed/budget, omitting billed dimensions or adding external checks,
**And** local reservation capacity does not replace the separately required provider-side US$5 lifetime/no-reset usage limit or explicit spending/material authority, and does not promise an all-in cap on purchase fees/taxes.

**Given** a durably reserved authorised attempt and a trustworthy report of actual account charge,
**When** its owning backend operation settles numeric accounting,
**Then** actual account charges are recorded even when generation fails/times out, output structure/sources are invalid, the study response is stale or the session has ended; study relevance cannot discard incurred costs,
**And** documented account charge metadata such as usage.cost must be verified by the later integration owner and distinguished from model text/upstream estimates; this numeric module makes no account/provider request to obtain it,
**And** only reconciled unused reservation amounts are released, with exact/conservative arithmetic and parent-owned ordering/idempotence preventing duplicated charges, mismatched releases or old callbacks settling a newer reservation,
**And** the ledger remains amounts-only: any transient delivery/ordering mechanism cannot persist study/provider identities or keep study tasks/objects/content alive for later settlement; loss of correlation after restart leaves the relevant amounts held,
**And** actual charge above its reserve or the adopted allowance is recorded truthfully and blocks further live admission for reconciliation rather than clipping the charge, inventing credit or silently raising the budget.

**Given** unknown/delayed/missing usage, an interrupted call, stale settlement, process crash or unreadable ledger,
**When** further live use or recovery is considered,
**Then** unresolved reservations survive as held amounts and new calls require conservative remaining capacity or remain paused; no missing response, cancellation or lost process proves the attempt was free,
**And** crash before/after reservation or settlement cannot silently erase known charges/held amounts, and confirmed New session/lease cleanup/reload/backend restart never deletes or resets monetary state,
**And** reconciliation outside learning UI accepts only verified numeric evidence of actual project charges/unused holds, without reducing known spending or releasing uncertain amounts on an unsupported assumption, equal-amount guess or reset account counter,
**And** absent/corrupt/unknown-version state produces safe setup/reconciliation outcomes without exposing raw files/private paths/keys or creating a blank replacement automatically,
**And** existing accepted study material and the key-free demo remain usable through their normal lifecycle even while live accounting is unavailable; a budget/setup problem cannot trigger demo substitution for a failed live result or erase practice.

**Given** native delivery and optional Docker packaging,
**When** later authorised live cost storage is configured or the saved demo starts,
**Then** live native/container operation uses one persistent project cost DIRECTORY outside the image/writable layer, including atomic/lock sidecars, so file replacement and container recreation preserve the same known charges/holds,
**And** the demo build/start/health/core saved flows require no cost directory/mount/read/initialisation, key, paid account or provider-budget request, even if a host environment contains a dummy key,
**And** setup/reconciliation procedures and safe failure handling are documented in contributor/operator instructions, with no new student-facing key form, mode switch, financial dashboard or technical cost-file workflow,
**And** local numeric fixture tests can run in an isolated test directory without touching a real project ledger, importing source/session objects or needing a future model adapter/browser,
**And** this story creates no actual ledger, mount, image, account, key, provider limit setting or spending authority during planning.

**Given** owned numeric fixtures and isolated test directories,
**When** the reservation/settlement/restart/reconciliation module is verified,
**Then** checks cover exact budget boundaries, insufficient allowance, multiple held amounts, concurrent admissions, conservative rounding, zero/negative/nonfinite/malformed inputs, unexpected sensitive fields and schema/version failures,
**And** crash/disk-write/replace/permission/lock failures before and after durable updates prove no unreserved transfer permission, double settlement, premature release, silent zero/reset or unaccounted known charges,
**And** tests cover invalid/stale/ended study outcomes as numeric events, unknown usage across restarts, verified unused-amount release, above-reserve charge, delayed/duplicate delivery and safe blocked reconciliation when evidence/correlation is inadequate,
**And** native macOS/Windows and relevant mounted-directory/container recreation behaviour is measured separately, the ignored directory/sidecars/context exclusions are checked, and unavailable platform evidence stays unverified/blocked,
**And** demo/no-key/no-ledger checks remain provider-free, no fixture is presented as actual account usage or endpoint/cost proof, and evidence contains no study material/identifiers/credentials,
**And** provider terms/account/lifetime-limit verification, full-request context/charge preflight, actual outbound calls and complete live evaluation remain later Epic 4 requirements rather than being declared passed by numeric tests.

**Traceability:** Implements durable numeric reservation/settlement/reconciliation obligations under AR-12, AR-22 and AR-23 (AD-9/AD-14), with native/optional-Docker persistence constraints AR-24–AR-28 and pure ownership/contracts under AR-1/AR-31. Preserves FR-42 key-free demo and accepted-content/practice/session rules under FR-3/FR-15/FR-17/FR-18; supplies future generation failure/setup preservation without claiming FR-45/FR-46 provider/transfer verification. Applies NFR-1/NFR-4/NFR-5 numeric authority/credential/content-retention boundaries and strict NFR-3 ledger validation; SR-2–SR-4; EV-4/EV-6–EV-8; existing safe error/setup treatment UX-DR16/UX-DR18–UX-DR19. No monetary success substitutes for source/learning quality or app-owned full-request context/acknowledgement gates.

**Scope and sequencing:** Depends only on approved 1.1/1.6 and their prerequisites, not on future live account/provider calls or content services. Build the small parent-owned amounts-only module, exact/durable update contract, safe blocked states and isolated numeric tests/instructions. Full conservative bounds and actual trustworthy account reports are supplied only by later verified backend integration; this story grants neither input-fit proof nor permission for external checks. Preserve the adopted US$5/8192/rate ceilings/conditional US$0.35 seed without resets, extra infrastructure, content history or app UX changes. Native startup remains available with Docker optional; Camilla's final-demo-PDF prerequisite is unchanged. No source/PDF processing, account lookup, real budget file, paid API call, purchase or publication occurs by drafting this story.

**Review status:** Approved by Camilla on 1 December 2026, with all seven acceptance blocks and the proposed scope unchanged. The canonical approved story is in [epics.md](../epics.md#story-44-preserve-project-spending-and-pending-reservations-across-restarts). Approval is planning only; no real ledger, implementation, account/provider verification or paid transfer is produced or authorised by this review.
