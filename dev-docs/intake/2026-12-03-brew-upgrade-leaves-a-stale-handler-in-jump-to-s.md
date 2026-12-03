---
type: intake
system: "link-bridge"
project: ""
event: "finding"
date: 2026-12-03
from: "admin-technical herdr-app-migration, session a6c81e7e-2f95-4591-bdbe-f012c53478cc (session a6c81e7e-2f95-4591-bdbe-f012c53478cc)"
commit: ""
urgency: ""                      # "urgent" only when it is: blocked, breaking, or a deadline within about a day (D9 §3)
urgent_because: ""               # with urgency: urgent, "blocked: <why>", "breaking: <why>" or "deadline: <when and why>"
processed: null                  # the receiving seat writes: "YYYY-MM-DD: <what became of it>"
---

## What this is

Two follow-ups to the 0.1.16 release note (`2026-12-03-0-1-16-released-by-an-outside-session-herdr-jump.md`), from live testing on 2026-12-03 by session a6c81e7e.

1. **A Homebrew upgrade does not update the scheme handler.** `Jump to Session.app` in `~/Applications` carries its own copy of `herdr_jump.py`. After `brew upgrade link-bridge` to 0.1.16 the `/act/herdr-jump` action used the new handler, but a `herdr-jump://` link opened through the app still ran the 0.1.15 copy and failed ("server_not_running"). Running `link-bridge install-handler` rebuilt the app and fixed it (Verified: `open 'herdr-jump://session/<uuid>'` then focused a session in the Herdr app, and a workspace label link focused its space). `link-bridge doctor` reported the handler "ok" both before and after, because it checks registration, not the copy's version.
2. **The public site is now deployed** at 0.1.16 (wrangler version 06274e84, 2026-12-03 17:23): `https://obsidian-link-bridge.johnrandall.com/herdr-workspace.js` serves the id check that accepts Herdr app space ids. That closes the "Not done: public site" line of the release note.

Also verified live through the installed service since that note: `POST /act/herdr-owner` for a session in the app, and `POST /act/herdr-workspace` with an app space id (ok) and with an unknown one (404).

## Why it is this system's

The first is a defect in this system's upgrade path; the second corrects this system's record.

## Facts that make an existing record wrong

- The release note says the public site was not redeployed; it now is.
- The formula's caveats and `doctor` do not tell an operator to re-run `install-handler` after an upgrade.

## Proposed text or action (optional)

Either have the applet call the installed handler by its stable path (`$(brew --prefix)/opt/link-bridge/libexec/handler/herdr_jump.py`) instead of bundling a copy, or have `doctor` compare the bundled copy with the installed one and say "stale handler: run link-bridge install-handler", and add that line to the formula's caveats.

## Out of scope / do not say

Nothing else was changed.
