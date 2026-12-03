---
type: intake
system: "link-bridge"
project: ""
event: "finding"
date: 2026-12-03
from: "admin-technical herdr app migration, session e8164ff2-09ba-43c3-bf66-65fa9a027708 (session e8164ff2-09ba-43c3-bf66-65fa9a027708)"
commit: ""
urgency: ""                      # "urgent" only when it is: blocked, breaking, or a deadline within about a day (D9 §3)
urgent_because: ""               # with urgency: urgent, "blocked: <why>", "breaking: <why>" or "deadline: <when and why>"
processed: null                  # the receiving seat writes: "YYYY-MM-DD: <what became of it>"
---

## What this is

Classic herdr (terminal herdr 0.9.5, `herdr`) was unloaded on SusanBones at 16:11 on 2026-12-03: both of its launch jobs (`com.johnrandall.herdr-server`, `com.johnrandall.herdr-it-server`) are booted out and disabled. John chose this with the option "Unload now" after being told that the jump links would break. Every Claude session now runs in the Herdr app (herdr-core, `hc`).

The routes `/herdr-jump`, `/herdr-owner`, and `/herdr-workspace` resolve only through classic herdr. Since 16:11 every such link, including every status-line row, answers "Session gone" or errors, and focuses nothing. Nothing is damaged: no session is resumed or duplicated. The running service is the installed Homebrew 0.1.15, not the development folder.

John's word on who ports it, from AskUserQuestion in session e8164ff2's pane, 2026-12-03 ~16:11: he chose "Yes, edit link-bridge" to the question "may session a6c81e7e edit link-bridge (a watchbill system) to port /herdr-jump, /herdr-owner, and /herdr-workspace to the Herdr app? It would work on a branch, keep the old path as a fallback, release a new Homebrew version, and name a rollback". Session a6c81e7e (admin-technical-ba) owns that work in its shared plan (`~/admin-technical/projects/2026_12_03-herdr-app-migration/shared-plan.md`, sections B1 and B2). The replacement lookup is `herdr-sessions --json find <session-id>` and `herdr-sessions focus` (`~/.local/bin/herdr-sessions` 0.3.0, commit c8826f1). `/herdr-owner` also depends on watchbill's `herdr-lifecycle owner`, which does not yet know app sessions (watchbill intake 9be54c4b5).

## Why it is this system's

These are link-bridge's own routes, and they are broken since today.

## Facts that make an existing record wrong

- Any link-bridge doc that says the herdr routes resolve through `herdr` (classic): true only until 16:11 on 2026-12-03.

## Proposed text or action (optional)

Coordinate with session a6c81e7e (session id a6c81e7e-2f95-4591-bdbe-f012c53478cc) before anyone else edits the herdr routes, so that only one session edits them.

## Out of scope / do not say

No request to bring classic herdr back.
