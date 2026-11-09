# Field trial: link-bridge

## Start here

This is the report of one Ariel field trial: a helper designer of the watchbill system **link-bridge** (trial-helper-link-bridge, session a2e41323-652e-4609-9950-d99183ad1d26, Opus) drew that system in Ariel, the visual notation for agentic workflows (`/Users/johnrandall/dev/ariel-notation/README.md`), and reports what the notation lacked, confused, or clarified. It answers the brief `/Users/johnrandall/dev/ariel-notation/dev-docs/runs/design-2026-11-08-ariel-field-trials/helper-brief.md`, written by ariel-lead-designer-ho3 on 2026-11-08, under its headings and in their order. The run is `design-2026-11-08-ariel-trial` on link-bridge's ledger; its folder is `/Users/johnrandall/dev/link-bridge/dev-docs/runs/design-2026-11-08-ariel-trial/`, and the hesitation log written while drawing is `log.md` there.

Terms used below: **§n** is Ariel's README section n; **N7, E12, G2** are element numbers stamped by Ariel's own `number-drawing.py` (copied, not edited, into the run folder's `model/`), each in the drawing named before it; **Verified** means read in Ariel's README or code or tested in isolation, **Observed** seen in a render, **Inferred** concluded. link-bridge's terms: a **route** is a URL path the bridge serves (`/reveal`, `/wake`); a **handler app** is a small macOS app that receives a custom scheme (`reveal://`); a **gate** is the Python check that app or the server runs before acting; **`/act/…`** is a POST the bridge performs on the Mac for a browser that is not on it; a **registered action** is an operator-written command the bridge runs for one caller.

## 1. Your system in one paragraph

link-bridge (`~/dev/link-bridge`, with the herdr plugin `~/dev/herdr-open-links`) turns web links into app links and small actions on John's Mac, for places that only make `http(s)` clickable: a terminal status line, Google Calendar, watchbill's decision cards and `_seats.md`. Other systems write links into those places; a click opens a tiny page served by a local Python server behind a Caddy front door; the page checks the fragment (which never reaches a server) and hands a custom scheme to macOS, whose handler apps re-check it and reveal a file, open a note, or focus a herdr tab; from an iPad the page POSTs `/act/…` over the tailnet and the server runs the same gates; `/act/wake` runs `watchbill resume` and so starts an agent; a registered action runs an operator-written command for Pushcut. Its one agent is the architect (lead designer, asleep since 2026-11-07), which takes intake requests from other systems, asks John when a request is outside his standing grant, builds on a branch, has a cold verifier session check it, lands through watchbill's commit-msg hook, releases through Homebrew, and tells the consumers. Most of the system is deterministic; the agentic part is its design loop.

| Drawing | Path (in the run folder) | Kept or spike |
| --- | --- | --- |
| Whole system, 33 nodes, 53 lines | `png/link-bridge/tile-00.png` … `tile-08.png` (nine tiles; full PNG `png/link-bridge-full.png`, 4965 × 4362), generator `model/gen-link-bridge.py` | **spike**: complete and correct as far as I checked, but at nine tiles it is not a picture a reader takes in; about a dozen of the architect's lines converge on one box |
| 1. A click on a /reveal link, on the Mac | `png/lb-click.png`, `model/gen-lb-click.py` | **kept in the run folder, proposed for the README** |
| 2. On the Mac, from the iPad | `png/lb-onmac.png`, `model/gen-lb-onmac.py` | kept, proposed |
| 3. /wake: a link that starts an agent | `png/lb-wake.png`, `model/gen-lb-wake.py` | kept, proposed |
| 4. A registered action: Pushcut taps | `png/lb-registered.png`, `model/gen-lb-registered.py` | kept, proposed |
| 5. A request, to a release | `png/lb-design.png`, `model/gen-lb-design.py` | kept, proposed |

"Proposed": the four route drawings explain link-bridge's security model better than its README's prose does, but linking them from the README is the architect's to land (a helper designer lands nothing, and link-bridge has no board for a card: "make the board" is still unanswered, per its 2026-11-03 handoff). They stay in the run folder; this report and the run record say so.

## 2. Did drawing it flush out latent ambiguities in your own system?

Yes, four, each found because Ariel made me draw a line or a frame I could not fill. None is fixed here; link-bridge has no board, so each is a line in this report and in the run record for its architect.

1. **Who wakes the asleep architect for an intake note?** (whole drawing E34; lb-design E2.) `dev-docs/watch.md` says the seat "wakes for intake notes, messages, and John". Drawing the wake (§6 Wake: "the kind of trigger, the watcher that fires it, the watcher's owner") I found only the doorbell, and `watchbill intake send` rings only a live seat ("note filed, nobody to ring" otherwise; Verified from its `--help`). No watcher in my drawing reaches an asleep architect except John, by chat or by link-bridge's own `/wake` route. Inferred: an intake note to an asleep link-bridge waits until John looks. watch.md's "Scheduled probe" section (a session cron, deadline 2026-10-23) is also stale.
2. **Two copies of every gate.** (whole drawing N22; lb-click N11 versus lb-onmac N7.) I first drew one "gates" node run by both the handler apps and the server. They are two copies: the server runs `handler/*.py` beside its own installed `bin/` (`HANDLER_DIR`, `bin/link-bridge` line 50), and the apps run copies `handler/install.sh` puts in their bundles (lines 39, 41) (Verified, read in the code). After a `brew upgrade` without `link-bridge install-handler` the two can differ; the handoff of 2026-11-03 knows the order ("run `link-bridge install-handler` after"), but README "Security model" speaks of one gate.
3. **The wake cooldown lives in the server's memory.** (lb-wake N7.) Ariel made me draw the lock as a store and place it; it has no frame but the server process. `WAKE_LOCK` and `WAKE_LAST` are module globals (Verified), so a `brew services restart` forgets the last wake per seat and the 60 s per-seat limit the security verifier asked for does not survive a restart. Inferred: low risk (watchbill refuses a seat that is not asleep), worth one sentence in the README.
4. **Whose is the registered command?** (lb-registered N8; whole drawing N27.) Ariel's owner marks (🏗️ framework, 🏠 project, 👤 human) have no "another project's", so I drew personal-tracker's `record_tap.py` as 🌐 outside, though it runs on this Mac as a child of link-bridge's server, with its environment, under its timeout. Who answers for its failures and its logs is not written down in link-bridge's README (Inferred: the operator, by "which only the operator writes").

## 3. Where were you confused about Ariel, as opposed to about your system?

- **Can a Message go to the human?** §2 agreement: a Message's object is "an actor that already exists" (the human is one); §4: a trigger "makes an agent take a turn", and the ⚡ key row's object is "an agent". The architect's AskUserQuestion (lb-design E4) is a message to the human that waits for his answer. I drew 📨 to the human; no sentence resolved it.
- **Where a refused request ends.** §4: ✗ "ends at what the failure leaves". A refused HTTP request leaves an answer (409, 403) on the caller's page, so I drew the ✗ line from the refuser back to the page (lb-wake E8 from the server, E11 from watchbill resume; lb-registered E6), against its own act's direction, so it reads "the server ran the page". For a request that leaves nothing (lb-onmac E9) I first ended it at Tailscale Serve, which is wrong, and moved it to the refuser (its first number, E8, is retired). §6 Hook resolves it for an agent ("each back at the agent, whose turn gets the reason"), not for a program.
- **⟳ for a timeout.** §5 Retry: "⟳ and a time, after a failure's guard". I wrote "⟳ 300 s timeout" on a successful line (lb-wake E9) and "⟳ never" (lb-registered E7) before rereading; both moved into the guard. Not a confusion of the text, a gap it leaves (section 4).
- **"Draw your own" versus not writing in Ariel's repository.** §8: "Copy the first drawing's generator ... to a new name in the same folder"; `render.sh` and `number-drawing.py` work only on files in `notation/` (Verified). Following the README writes into Ariel's repository.

## 4. Was the lexicon sufficient?

No, for a system that is mostly programs talking to programs. What I could not draw, or drew with a workaround:

| What it is in link-bridge | What I did | The mark or rule I would add |
| --- | --- | --- |
| an HTTP request to a running service, the caller waiting for the answer (page to Caddy, Caddy to the server, iPad to Tailscale Serve, Pushcut to the server: whole E4, E5, E18, E19, E23) | ▶️ RUNS with the request as *what*, though §2 gives RUNS "a script or a command" as its object | a **CALLS** verb (caller waits on a service that already runs), or widen RUNS's object to "a running service" |
| the human's click on a link (whole E3; every part drawing's first line) | 🚀 STARTS · a click opens the page | name it: the click is this system's first act, and STARTS fits only because the page lives on after it |
| the human pressing a page's button (lb-wake E4) | ▶️ RUNS · presses Wake it on the Mac | a line for the human's input to a program (not a store, not an agent); 💬 is to an agent only |
| macOS handing a scheme to an app (Launch Services; whole N20, lb-click N9) | a ⚙️ node of its own, two 🚀 STARTS lines through it | a carrier mark for the operating system's dispatch, which `notation.py` refuses as a text tag today (section 6) |
| the effect the system exists for: a file selected in Finder, a note open, a tab in front | a store, "🖥️ what is in front" (whole N28; lb-click N13), ✋ WRITES into it and the human 📖 READS it | a named **screen** store, or a "shows the human" line |
| where things run and who can reach them: the Mac, the iPad, the iPhone, Cloudflare; loopback, tailnet, internet (README "Security model") | EXTERNAL frames titled "on the Mac"; the iPad page as a faded instance outside | a **HOST** frame, and a **reach** boundary (loopback, tailnet, internet) with 🛡️ on it; the frames say how long, never where |
| what does not travel: the fragment never reaches a server | a guard, "[the fragment passed its allowlist]" (lb-click E7) | a mark for data kept on one side of a line (§1 says a drawing does not claim "what the data says"; this is about where it does not go) |
| another project's script run by this system (record_tap.py) | 🌐 | an owner mark for "another project's" |
| a separate verifier session, and Claude Code's idle notice on it (lb-design N10, N11) | its own SESSION frame; a `Claude👁️` watcher box with no store to read, 👁️ `· self-armed` | the idle notice in Appendix A Claude Code "Its watchers", and a Watch on a session's state, not only on a store |
| a lock and a cooldown (lb-wake N7) | a store in the server's memory, 📖 and ✋ | a mark for "exclusive, held" |
| a timeout | moved into the guard | a timeout mark beside ⟳ |
| "these two files must stay in step" (README: `herdr-jump.py` and `handler/herdr_jump.py`) | not drawn | out of Ariel's scope, I think; noted |

Used: all seven lines (READS, WRITES with ✎ and ✋, TRIGGERS, STARTS, RUNS, COMMITS, WRITES AND COMMITS). Triggers: 💬 Chat, 👁️ Watch (`· self-armed` only), 📨 note, 🔔 doorbell. Never needed: ⏰ Clock, ⏭️ Next, ↩️ hand-back, 🤝 relief, the `· launchd` and `· daemon` owner words (launchd here keeps a server alive, it fires no wake), Track Changes, the INSTANCE frame, the lane, ASPIRATIONAL, NOT INSTALLED, 💻. Marks used: ✗, guards, ⟳ (once, rightly, lb-design E16), carrier marks (Claude and herdr; not Obsidian, because the human's click in Obsidian is not a write and §5 gives Obsidian only "the human's WRITES"), 🛡️, the model word, 💤, the faded instance, 🌐, the git event mark ▸📝. Constructions: the drop (intake note plus doorbell, lb-design E1, E2), the hook (commit-msg, lb-design E15, E16), the commit through a hook, a variant of the watcher; not the subagent construction, because link-bridge's verifier was a member session, not an Agent-tool subagent.

## 5. What was difficult to understand?

- §2 "The node label and its slots", the 300-word sentence that defines three prefix slots and five suffix slots at once (Verified: the slots are owner, platform, kind; event mark, 🛡️, tab mark, store marks, model word). I counted the slots twice. A table, one row per slot, would read in one pass.
- §6 Watcher's two tables of watcher boxes, which answer "who keeps the timer" and "whose rule it checks" in columns that look alike; it took the second table to see that the owner word (on the line) and the owner mark (on the box) are different questions.
- §4 "A write through a hook", where the agent's ▶️ RUNS of its tool and its ✎ WRITES are two lines for one act, against the §4 table's "the script is the actor of what it writes". It is resolved by reading both twice.

## 6. What was difficult to use?

- **The check refuses extension carriers the README invites** (Verified, scratch test, 19:49): §5 "A system that travels through another platform adds that platform's mark as an extension", but `Edges` accepts only its own text tags; `[macos]🚀 STARTS`, `[chrome]🚀 STARTS`, and `[tailscale]▶️ RUNS` each fail with "a s line must start with one of ('🚀 STARTS',)". I put the platform's name in words after the verb.
- **The tools work only inside Ariel's repository.** `render.sh` loops over its own folder; `number-drawing.py` reads `HERE/<name>.mermaid` and writes `../_numbered/`. I copied `number-drawing.py` into the run folder's `model/` and wrote two small render scripts (`model/render-here.sh`, `model/render-large.sh`). A `--out DIR` on both, or a path argument, would remove the copy.
- **The brief's render command makes an unreadable picture of a large drawing** (Observed): `mmdc -s 2` scales mmdc's default 800 px page, so the whole drawing came out 1568 × 1378 with text too small to read, and the part drawings 2042 to 3350 px tall, over the 1990 limit. What worked: `--size <the SVG's longer side> -s 2`, then ImageMagick `-resize '1990x1990>'`; the whole drawing at natural size, cut into tiles. This mmdc takes `--size`, not `-w`.
- **No `outside` class** in `notation.py`'s CLASSDEFS, though §3 draws 🌐 as a white box; I added one in `model/lbcommon.py`.
- **herdr's icon on a line renders as a dark blob** at the drawing's text size (Observed: lb-design E2, E5, E20; lb-wake E13). Claude's and Git's marks read well.
- **Lines cross frame titles** unless the generator adds the invisible spacer node the worked example uses (Observed: lb-design G2). The spacer is a trick the README does not mention; I found it in the generators.
- **Concurrent renders** (Observed): other trial helpers rendered on the same Mac; one batch of five took over two minutes. Not Ariel's fault; a note for running many trials at once.

## 7. Other insights

- **Ariel is shaped by agent systems; a mostly deterministic system strains it at the verbs, not the nouns.** Every node of link-bridge had a box; it is the program-to-program lines (request and answer, scheme dispatch, an effect on the screen) that had no verb. A CALLS verb and a screen store would cover most of link-bridge.
- **The frames answer the agent question (how long does it live) and not the security question (where does it run, who can reach it).** For a system whose README's longest section is its security model, the drawing could not show the model. A HOST frame with a reach boundary would make lb-onmac and lb-registered show their whole point.
- **The part drawings were worth more than the whole drawing.** The four route drawings (lb-click, lb-onmac, lb-wake, lb-registered) are 8 to 14 lines each and explain the system's gates at a glance; the whole drawing, at 53 lines, is accurate and unreadable as one picture. Ariel could say so: a whole-system drawing as a map of part drawings (a note per part, linked by name), rather than every line at once.
- **Failure on a request-answer line wants its own direction rule.** Most failures in a service are refusals that return to the caller; §6's "back at the agent" generalises well to "back at the caller".
- **Refusals carry the system's design.** Every part drawing's most informative line is its ✗ line with its guard (lb-wake E8, E11). Ariel's ✗ plus guard is the best part of the lexicon for this system.

## 8. The lead designer's questions

- **(a)** The README read took under a minute of wall clock in one tool call (19:45:03 to 19:45:14 EST, 1,120 lines); I read as an agent does, once, and the "re-reads" were the places I went back to: the node label template (§2), the watcher box's two owners (§6 Watcher), and "A write through a hook" (§4).
- **(b)** §2, the agreement table, most: every program-to-program line sent me back to see which object each verb takes. Then §4's line table and §5's carrier marks.
- **(c)** The agreement table settled doubts by refusing my first choices (a Message from a program, a RUNS to a service); I then decided against its letter for RUNS (an HTTP request to a running service) because nothing else fit. The node-or-line test settled every node doubt: the lock, the screen, the registration file are nodes because they are "still there while nothing is happening".
- **(d)** No. SESSION versus EXTERNAL was obvious for the agents; for the browser page (lives in a tab, not an agent's session) and for the iPad (not on the Mac at all) neither fit, and I used EXTERNAL titled "on the Mac" and a faded instance outside every frame.
- **(e)** Yes: the architect and the verifier are on Opus, and the human chose Opus for the verifier as an exception (decisions.md 2026-11-05); `· opus` served, and the exception itself went in a guard (lb-design E8, "[the human chose Opus]").
- **(f)** A subagent the starter waits for: no; the verifier was a member session in its own SESSION frame, with a 📨 back and Claude Code's idle notice as a self-armed watcher (lb-design N10, N11). A lock on a shared record: yes, the wake lock and per-seat cooldown, drawn as a store in the server's memory (lb-wake N7). An outside system as a data source: Pushcut as a caller and personal-tracker's script and records, 🌐 (lb-registered N3, N8, N9). A permission wait: yes, AskUserQuestion, a 📨 to the human and his 💬 back; the wait itself has no mark (lb-design E4, E5). An agent's context as a store: link-bridge's `/wake` resumes a seat "with its whole conversation" (lb-wake E13); I put that in words on the STARTS line and drew no store.
- **(g)** Yes, three refusals, all of extension carrier tags (`[macos]`, `[chrome]`, `[tailscale]`), and I think the check was wrong by the README's own §5 extension rule. It also refused a Clock with no owner word, rightly.
- **(h)** Add a verb for a call to a running service that answers (CALLS), so a system of programs can be drawn without stretching ▶️ RUNS.

## 9. Time spent

Wall clock, EST, from `date`: reading 19:45 to 19:47 (2 minutes: Ariel's README under 1, link-bridge's README, watch.md, decisions.md, the 2026-11-05 run, and the code 1 to 2); the whole drawing 19:47 to 19:55 (8 minutes, including the numbering copy and the tile script); the part drawings 19:55 to 20:08 (13 minutes, about 4 of them waiting on concurrent renders); the report 20:08 to 20:11. About 26 minutes in all, inside one session; tokens are not shown to me.
