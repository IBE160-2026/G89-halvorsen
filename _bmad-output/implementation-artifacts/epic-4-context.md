# Epic 4 Context: Create reliable study material from an own PDF within verified limits

<!-- Compiled from planning artifacts. Regenerate if planning docs change. -->

## Goal

Support a permitted own PDF through the existing temporary learning journey, with cancellable preparation, reliable retained sources, explicit generation, verified transfer/context/cost gates and unchanged evaluation criteria. The default saved demonstration remains independent and provider-free. Planning approval grants no external transfer or spending authority.

## Stories

- Story 4.1: Supervised bounded PDF extraction.
- Story 4.2: Registered bounded upload and preparation.
- Story 4.3: Retained-text acceptance and omission/stop notices.
- Story 4.4: Durable project spending and reservations.
- Story 4.5: Complete requests and external-transfer gates.
- Story 4.6: Bounded source-checked AI generation.
- Story 4.7: Own-PDF startup and temporary learning journey.
- Story 4.8: Evaluation pilot and frozen review protocol.
- Story 4.9: Complete frozen quality and effort evaluation.
- Story 4.10: Traceable examiner handoff.

## Requirements & Constraints

Reject unsupported, protected/password-required, damaged or fatally undecodable inputs. Source content is untrusted data; no instructions, tool authority, executable rendering or credential exposure. Preserve valid unrelated study content after attempt failures. No OCR, repair, automatic retries, source cutting, parser switching or invented completion guarantees. Missing graphical/table information alone does not disqualify useful reliable text; empty extraction does not establish a scan. Semantic retained-text acceptance is separate from mechanical extraction.

Use-specific PDF/evidence permissions remain explicit. Ordinary logs contain no source text, PDF bytes, credentials or private paths. Deliberately retained evaluation evidence has separate ownership/access/review-deletion records. No private/final-demo material or paid calls are implied by implementation authority.

## Technical Decisions

One authoritative API process owns workspace and attempt identities, leases, admission and publication. One shared upload/PDF-or-generation reservation; at most two reserved/active/awaiting-cleanup workspaces. Reject busy/full without queues or eviction. Hold ownership through actual resource release. Controls remain outside heavy work and long-held locks.

Keep pypdf plain provisional. Verify compatible application parser/monitoring pins before consumers; architecture probe versions are evidence only. One fresh asynchronous Python child per extraction, fixed interpreter/worker, application-owned input and arguments, minimal environment, no shell/pickle/pool or application assembly/secrets import. Pure versioned UTF-8 JSON IPC; accept complete current physical-page maps only.

Independent inclusive bounds: 10 MiB PDF, 50 physical pages including textless slots, 1,000,000 original Unicode code points including whitespace, 2 MiB received IPC before decoding, 30-second child lifetime including launch/transfer. Sample live child RSS every 250 ms; stop at observed 256 MiB. Sampling is a soft watchdog. Monitoring failure on a live child fails closed. Upload has its own 30-second clock; later generation has 120 seconds and 100,000 retained code points.

Invalidate before cancellation/publication. Terminate, wait and reap asynchronously, release pipes/raw/task copies and delete only owned scratch before freeing capacity. Verify parent loss, forced stop and startup leftovers independently. POSIX escalation differs from Windows TerminateProcess. Lease: 30 minutes since accepted contact, 30-second sweep, five-second release target, deletion within 31 minutes while operating; work never renews its own lease.

Native macOS and Windows require independent evidence, including effective asyncio/subprocess/pipe/RSS/filesystem behavior. Windows baseline is one process, Proactor, no backend autoreload. Optional Docker needs non-root execution, forwarded signals, reaping and ephemeral scratch; container limits establish neither hard child RSS bounds nor native parity. Record unavailable evidence as unverified.

## UX & Interaction Patterns

One Generate Summary intent later registers preparation before upload. Worker completion never starts a model or marks SourceReady. Retained-source acceptance and raw/child cleanup precede continuation. No added student action, mode selector, password form or hidden saved fallback. Confirmed New session invalidates immediately; Cancel preserves state.

## Cross-Story Dependencies

4.1 depends on 1.1/1.3/1.6 and establishes contracts/supervision before 4.2 upload. 4.3 owns retained-source policy. Subsequent live integration must satisfy durable costs, acknowledgement, context and provider gates before calls. Existing platform/accessibility evidence gaps remain visible; owner manual review is grouped after Epic 4 implementation.
