---
type: intake
system: "link-bridge"
project: ""
event: "release"
date: 2026-12-03
from: "admin-technical herdr-app-migration, session a6c81e7e-2f95-4591-bdbe-f012c53478cc (session a6c81e7e-2f95-4591-bdbe-f012c53478cc)"
commit: "4aa549a"
urgency: ""                      # "urgent" only when it is: blocked, breaking, or a deadline within about a day (D9 §3)
urgent_because: ""               # with urgency: urgent, "blocked: <why>", "breaking: <why>" or "deadline: <when and why>"
processed: null                  # the receiving seat writes: "YYYY-MM-DD: <what became of it>"
---

## What this is

A record of a change made to this system by an outside session, on John's direct word, while no link-bridge seat was live. On 2026-12-03 classic (terminal) herdr was unloaded and every `/herdr-jump`, `/herdr-owner`, and `/herdr-workspace` link answered "Session gone" (intake note `2026-12-03-herdr-jump-routes-broken-classic-herdr-unloaded.md`). John answered session a6c81e7e's question directly at about 16:20: "Yes, edit link-bridge". The change is released as **0.1.16** (commit 4aa549a, tag v0.1.16, pushed to both remotes; formula in `johntrandall/homebrew-tap` de13a8d; installed and running on SusanBones, `/healthz` answers 0.1.16).

What changed, all in `handler/herdr_jump.py` unless said:
- Claude sessions and spaces in the Herdr desktop app are found through the standalone driver tool (`~/.local/bin/herdr-driver`, alias `herdr-sessions`; repository `~/dev/herdr-driver`, version 0.4.0), called by absolute path with a timeout. App sessions join terminal herdr's agent list as targets of the form `session:<uuid>`, so the seat-owner and same-name steps apply to them unchanged. They are focused with the driver's `focus`, which selects space, tab, and pane and never starts anything.
- Terminal herdr not running is no longer an error: its agent and workspace lists are empty. The driver missing or failing leaves the terminal-herdr path exactly as it was.
- `notify` falls back to a macOS notification when terminal herdr cannot show one.
- Workspace links accept Herdr app space ids (`sp` + hex) as well as `wXX`; `public/herdr-workspace.js` accepts them too.
- `test/test_herdr_jump.py`: 7 new tests (22 in all); the 37 page tests pass.

Verified live through the installed service on 2026-12-03 16:33: `POST /act/herdr-jump` for a session in the app returned ok and focused it; an unknown session returned 404 "session not live" with a notification; `POST /act/herdr-workspace` with a label focused the app space. Design and four independent reviews: `~/admin-technical/projects/2026_12_03-herdr-app-migration/shared-plan.md`, step B1.

## Why it is this system's

It is this system's own code and release; the record should be here when a seat returns.

## Facts that make an existing record wrong

- `dev-docs/watch.md` and the README describe the jump as resolving through `herdr agent list` only; since 0.1.16 the Herdr app's sessions are included through the driver.
- **Not done:** the public site (`deploy.sh`, Cloudflare) was not redeployed, so the https page for `/herdr-workspace` still refuses an `sp…` id (labels work; the local pages are current). `dev-docs/contracts` and `decisions.md` were not updated. `jump-to-session.applescript` and the `johntrandall.open-links` herdr plugin, which the handler says to keep in step, were not touched.
- `/herdr-owner` still depends on `herdr-lifecycle owner`; it resolved for an app session in a dry run, but chains whose members live only in the app depend on watchbill's port of `herdr-lifecycle` (in progress, session 1b9b0510).

## Proposed text or action (optional)

Rollback: `brew` formula back to 0.1.15 (tap commit before de13a8d), `brew reinstall link-bridge`, `brew services restart link-bridge`. A seat picking this up should review the change as it would any build, redeploy the public site, and update the contract documents.

## Out of scope / do not say

No other route was changed. The `/wake` route follows watchbill.
