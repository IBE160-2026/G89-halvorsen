---
title: '4.8 Validate conditional local model token control'
type: 'chore'
created: '2026-12-11'
status: 'done'
route: 'oneshot'
story_key: '4-8-pilot-live-study-evaluation-and-freeze-the-original-source-r'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

Validate the owner's conditional approval of google/gemini-3.1-flash-lite locally
before any model activation or generation. Preserve at most4 total provider API
calls (1 already used), US$1.05, no retries, no push, and existing source/validator/
context/cost gates. Use isolated pinned public SDK/tokenizer assets and synthetic
content only; deny outbound while counting and never read .env or private PDFs.
Check actual app candidate schemas and representative union/reference coverage,
not just model-name registration or plain-text counts. Retain a small reproducible
offline diagnostic and safe evidence. If full coverage cannot be confirmed, report
the failed condition and keep the production model/gates unchanged; never drop
schema fields or pretend an estimate is verified. Diagnostic success alone grants
no live authority. Only the known small diagnostic/evidence/log files may change;
no production dependency, model profile, schema, validator or UI change on failure.
No unresolved intent choices or external effects: use BMAD oneshot for this bounded
local compatibility audit, not for completing the unperformed Story4.8 pilot.

</frozen-after-approval>

## Implementation Notes

- Conditional model approval is recorded; activation depends on successful full
  token/context/functional/source/cost checks. The condition failed, so runtime
  remains on3.5 with all existing gates and validators unchanged.
- Public SDK/tokenizer assets were downloaded in isolated
  `/private/tmp/ibe160-model-check`; google-genai3.7.0, transformers5.27.1,
  tokenizers0.23.3. No app dependency or lockfile changed. Exact3.1 tokenizer
  initialization succeeded. Counting ran offline with outbound sockets denied,
  synthetic strings and public app contract schemas; no credential/PDF access.
- Retained `evaluation/epic-4/check_model_tokenizer.py` reproduces the coverage
  diagnostic with an already populated cache. Missing dependency/cache returns2;
  demonstrated coverage failure returns1. A positive delta never proves the full
  OpenRouter/Vertex protocol and cannot authorize admission.
- Targeted command: isolated Python, diagnostic `--cache-dir` pointing at the
  isolated HF cache. Expected exit1: all three native JSON schemas count7 tokens,
  equal to the text/system baseline7. Typed direct description grows8→1508;
  any_of stays7→7; referenced definition stays8→8. Installed counter ignores
  response_json_schema and does not traverse any_of/defs/ref. Strict conversion
  of each actual app schema to Vertex types was also rejected; no fields dropped.
- Public documented structured-output capability and cheaper rates establish a
  candidate, not source quality or full context/cost proof. No quality result is
  claimed. No production change warrants rerunning unrelated application suites.
- Source: [official counter implementation](https://raw.githubusercontent.com/googleapis/python-genai/main/google/genai/local_tokenizer.py).
  Pilot still blocked;1/4 calls used,0 generations,3 remain,US$1.05 unchanged.
  Next technical work is a verified complete-schema/protocol counting method and
  outstanding charge/settlement/service evidence, not another account question.

- Post-review targeted rerun: exit1 with identical coverage failure; all three
  strict conversions report ValidationError. Reports safe failure stage/type,
  dependency versions, public cached asset hashes and installed counter SHA256.
  Tokenizer snapshot: `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`.
  Installed counter SHA256: `f7cf0985af5b1630b45e1ae151720c13976b8b832f9d482e6f885c3cc60cd1ef`.
  The mutable upstream source link is background only; this installed-file digest
  and SDK version identify the tested implementation. No dependency re-resolution
  or asset download is performed by the diagnostic.
- Done means the bounded compatibility audit is finished, not Story4.8 or the pilot.
  Sprint was already review, so sync makes no status downgrade or claim of live pass.

## Review Triage Log

- F1 low / patch: retained reproducer lacked the separately performed strict
  conversion probe. Added per-contract strict conversion result; all three fail
  ValidationError on the final run, confirming the documented finding.
- F2 low / patch: fixed generic unavailable output concealed the failure stage.
  Added fixed stage and exception class only; no exception message/content.
- F3 low / patch: SDK-only identity omitted other version drift. Report all three
  relevant dependency versions; final output matches the recorded environment.
- F4 low / patch: cached asset/implementation identity was absent. Added public
  snapshot revision, asset hashes and installed source hash; retain upstream link
  only as background, with immutable tested source identity above. No deferred work
  from this audit. Full-request proof remains an existing Story4.8 blocker.
