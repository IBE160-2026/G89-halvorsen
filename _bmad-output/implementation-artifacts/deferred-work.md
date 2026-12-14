- source_spec: `/Users/camillathalvorsen/IBE160/G89-halvorsen/_bmad-output/implementation-artifacts/spec-2-1-prepare-reviewed-saved-quiz-sets-with-strict-structure-and-source-acceptance.md`
  summary: Harden the existing shared saved-asset reader against filesystem replacements between path checks and open.
  evidence: Story 2.1 Blind 7 and Edge 2 reproduced a symlink swap using owned temporary files by replacing the path immediately before Path.open; the unchanged pre-existing backend/app/demo_assets.py _read_bytes then read the replacement. A FIFO swap could block before bounded reading. Use descriptor-based regular-file checks and suitable non-following/nonblocking platform behavior, retaining native Windows/macOS support, content-free failures and same-buffer hashing/parsing. No production file was changed; this is a pre-existing local-filesystem race, not a demonstrated remote/browser exploit.

- source_spec: `_bmad-output/implementation-artifacts/spec-4-1-extract-pdf-text-in-a-supervised-bounded-and-cancellable-child-process.md`
  summary: Native Windows extraction execution remains a medium-severity unverified acceptance gate.
  evidence: This macOS host cannot establish Windows Proactor subprocess/pipe/RSS/parent-loss/filesystem behavior. Settle with the committed harness and PDF/session tests on an actual supported Windows installation; loop-factory inspection and Linux container results do not establish native parity.

- source_spec: `spec-4-6-create-source-checked-study-material-with-one-bounded-ai-request.md`
  summary: Medium/unverified — establish the five-second local release target and 31-minute orphan bound under actual native HTTPX-close or filesystem-stall faults.
  evidence: Synthetic held-close tests establish retained ownership and immediate invalidation, not a real production hang; native fault injection and unscaled elapsed/resource evidence would settle whether joined OS cleanup can violate those bounds. Do not free permits before real resources terminate.


- source_spec: `_bmad-output/implementation-artifacts/spec-4-8-simplify-quiz-array-schema.md`
  summary: Correct the pre-existing delivery link validator's handling of explicit HTML anchors in README.
  evidence: delivery/check_integrity.py markdown_anchors scans Markdown headings only, so validate_link rejects delivery/README.md's ../README.md#locked-setup-and-native-demonstration although the explicit HTML id exists. The same anchor is present in baseline 998bc3fcd0ada28cf3cc4403e368b9956ce7c715 and README was not edited in the Quiz repair. Source/config/built/evidence checks complete before this link failure; do not report a full integrity PASS or silently loosen path checks.

- source_spec: `_bmad-output/implementation-artifacts/spec-4-8-browser-live-mode.md`
  summary: Fix the pre-existing HTTP test polling helper so source assessment is treated as nonterminal.
  evidence: In the final 1581-case backend run, test_native_http_truncated_length_and_extra_framed_request observed phase assessing where source-ready was expected. backend/tests/test_preparation_transport.py terminal_http_status checks registered/checking/extracting only, although assessing is a real intermediate phase; it can return early. The identical test passed alone. This helper and production PDF pipeline were not changed by the live wiring. Preserve actual terminal-state assertions; do not hide the race with retries or timing-only sleeps.
