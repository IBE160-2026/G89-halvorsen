---
title: 'Fix own-PDF manual review errors and preserve safe recovery'
type: 'bugfix'
created: '2026-12-13'
status: 'done'
route: 'oneshot'
context: []
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

Fix the confirmed manual-review defects without real external API calls: canonical
loopback navigation must prevent localhost-origin rejection without widening API
origin permission; oversize-file errors must stay visible through language/detail
selection and name the10MiB limit. Explain why Continue is disabled when no study
material exists. Preserve accepted content and manual retry after generation errors;
terminal invalid-file preparation requires New session, matching FR-41/43 and SR-2.
Verify upload-ok through Summary/Quiz/Flashcards in nb/en, plus protected, damaged
and oversized inputs with real local preparation and synthetic transport. Keep
source validation, acknowledgement, limits, no automatic retries, backend-only keys,
isolated fixture amounts and inert content unchanged. Never read .env/private PDFs/
real ledger, call real providers, change spending or push. Refresh only affected
build/context/handoff fingerprints, clearly distinguishing a new local snapshot
from historical test evidence. Record actual results and remaining unknowns in the
Epic4 manual review; one local commit including session log.

</frozen-after-approval>

## Implementation Notes

No intent gaps/irreversible operation; small existing-path corrections and focused
regressions, with mechanical generated fingerprint maintenance. Backend nb/en ×
brief/detailed integration already passes4/4. Fresh browser at127.0.0.1 reproduces
successful upload and correct protected/damaged messages. localhost registration
returns403 invalid-request; size selection error disappears on settings update.
Original user's every generic response is not fully attributed by these findings.


Confirmed fixes: safe GET/HEAD UI navigation on localhost redirects to configured
127.0.0.1, while localhost/malicious mutation origins remain rejected and security
headers persist. Oversize-file message survives settings changes; valid reselection
clears it and requires fresh acknowledgement. Empty accepted-content state explains
why Continue is unavailable. Existing successful content/retry ownership unchanged.

Verification: 49 initial targeted bootstrap/journey tests passed; final affected
bootstrap tests41/41 after redirect security assertions. Five final built Chromium
cases passed in7.8s (nb/en full three-function flow; protected/damaged/oversized,
including recovery/reselection through all three functions). Three additional
existing preservation/manual-retry browser cases passed in5.4s. Build/lint pass.
Manual upload-ok bytes equal browser fixture exactly. Context tests52 passed plus
one local-listener test initially sandbox-blocked then passed with socket permission.
Delivery13 synthetic checks pass; integrity116/seven blocks/64 inputs/491 links.
Fingerprints and portable per-file identity refreshed; tree is local diagnostic only.
No external call, private/key/real-ledger read, real cost mutation, push or Docker
image claim. Existing8017/8000 restarted with outbound guards; isolated8027 stopped.

## Review Triage Log

One-Shot's required blind layer completed (finding floor5); no other layer defined.
All findings separately judged and patched, none deferred:
- Medium: unconditional invalid-request reopen advice could discard accepted work;
  hostname-conditional address guidance now leaves canonical-host recovery intact.
- Medium: manual-review log absent at initial review; current dated results and
  remaining unknowns are now recorded and directly linked from delivery docs.
- Medium: standalone tree is not clone-portable; reachable source base and per-file
  hashes now define portable identity; local tree is explicitly diagnostic only.
- Medium: missing oversized-file recovery regression; test proves valid reselection,
  fresh acknowledgement and subsequent Summary/Quiz/Flashcards completion.
- Low: redirect boundary coverage missing HEAD/hostile Origin/direct localhost POST;
  expanded tests prove these boundaries without broadening permission.

Owner manual acceptance and live4.8/4.9 quality/cost/platform evidence remain open.
Every original generic failure is not individually attributed; fresh canonical-host
runs succeed, and the confirmed hostname/message defects are corrected.
