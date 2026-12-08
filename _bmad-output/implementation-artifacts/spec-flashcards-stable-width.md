---
title: 'Stable Flashcards width and header position'
type: 'bugfix'
created: '2026-12-08'
status: 'done'
route: 'oneshot'
baseline_commit: '07d72b3dd646f23015b5468fe4c7f119ada3bdf2'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

Keep the Flashcards page, front/back card boxes and Set complete at one responsive width and horizontal position, independent of content length. Keep Flashcards heading, document/language/detail information and New session fixed throughout practice. Fix the shared CSS cause, preserving content, behavior, colors, spacing and mobile responsiveness. Verify cards 3, 6, 7 and completion on desktop/mobile.

</frozen-after-approval>

## Implementation Notes

- No intent gaps or irreversible actions; one small CSS correction plus exact packaging hash and evidence/log updates. No new public surface. No story status change.
- Root cause: horizontal auto margins on a flex item with only max-width allow content-dependent shrink-to-fit. Set width:100% on .flashcards-page, retaining its 860px cap, existing border-box and responsive padding.
- Before-change real Chromium measurements: all fronts/backs and completion in nb/en at 1440/1280/390/320px. Desktop Bokmål faces varied from 812px to 558.703/715.141/527.844px on affected states; mobile stayed at 326px (390 viewport) and 256px (320 viewport). Temporary screenshots/geometry stay outside shared app logs. The running key-free demo at port 8001 is preserved.

- After-change Chromium checks: 168 states (ten fronts + ten backs + completion, two languages, four viewports) passed. Faces stay 812px at 1440/1280, 326px at 390 and 256px at 320. Header/info/New session document coordinates remain identical, with no horizontal overflow. Cards 3/6/7 and completion screenshots captured. Frontend lint/build and exact 54-file packaging verification pass; only the CSS manifest digest changed. No new Docker image is claimed.

- Evidence: [sanitized geometry results](flashcards-width-check-2026-12-08.json). Local runner: `/private/tmp/check-flashcard-width.cjs`; execute `PHASE=after node /private/tmp/check-flashcard-width.cjs` against the built app on 8001. Full before/after measurements: `/private/tmp/cards-width-{before,after}.json`; screenshots: `/private/tmp/cards-width-after-{1440,320}-{nb,en}-{3,6,7,complete}.png`. Temporary files are local only.
- Reproduce manually after `npm --prefix frontend run build`: open the local saved demo, choose nb/en + Brief, load Flashcards; traverse all ten fronts/backs and finish at 1440, 1280, 390 and 320px. In DevTools compare `.flashcard-face.getBoundingClientRect()` x/width and header h1, `.document-info div`, `.new-session` x/document-y/width. Document-y is rect.y + scrollY. Every state in a viewport/language must match card 1; document scrollWidth must not exceed innerWidth. Existing 860px cap and responsive padding are unchanged.
- Parent visually inspected desktop completion and mobile card 7 screenshots. No active review layer skipped; the required one-shot Blind Hunter completed. No introduced code finding or deferred issue.

## Review Triage Log

- Evidence references: low / patch — browser results were recorded without direct locations; added durable sanitized geometry, local command/artifact references and manual reproduction above.
- In-progress status: false — review was still running when the reviewer read the file; implementation verification did not mean workflow completion. Finalization now sets done.
