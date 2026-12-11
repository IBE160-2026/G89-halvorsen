- source_spec: `/Users/camillathalvorsen/IBE160/G89-halvorsen/_bmad-output/implementation-artifacts/spec-2-1-prepare-reviewed-saved-quiz-sets-with-strict-structure-and-source-acceptance.md`
  summary: Harden the existing shared saved-asset reader against filesystem replacements between path checks and open.
  evidence: Story 2.1 Blind 7 and Edge 2 reproduced a symlink swap using owned temporary files by replacing the path immediately before Path.open; the unchanged pre-existing backend/app/demo_assets.py _read_bytes then read the replacement. A FIFO swap could block before bounded reading. Use descriptor-based regular-file checks and suitable non-following/nonblocking platform behavior, retaining native Windows/macOS support, content-free failures and same-buffer hashing/parsing. No production file was changed; this is a pre-existing local-filesystem race, not a demonstrated remote/browser exploit.

- source_spec: `_bmad-output/implementation-artifacts/spec-4-1-extract-pdf-text-in-a-supervised-bounded-and-cancellable-child-process.md`
  summary: Native Windows extraction execution remains a medium-severity unverified acceptance gate.
  evidence: This macOS host cannot establish Windows Proactor subprocess/pipe/RSS/parent-loss/filesystem behavior. Settle with the committed harness and PDF/session tests on an actual supported Windows installation; loop-factory inspection and Linux container results do not establish native parity.

- source_spec: `spec-4-6-create-source-checked-study-material-with-one-bounded-ai-request.md`
  summary: Medium/unverified — establish the five-second local release target and 31-minute orphan bound under actual native HTTPX-close or filesystem-stall faults.
  evidence: Synthetic held-close tests establish retained ownership and immediate invalidation, not a real production hang; native fault injection and unscaled elapsed/resource evidence would settle whether joined OS cleanup can violate those bounds. Do not free permits before real resources terminate.
