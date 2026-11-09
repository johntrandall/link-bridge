# link-bridge, numbered: every element with its number

One line per element, in number order. Numbers are stable: an element keeps its number when its text changes, a new element takes the next unused number, and a removed element's number is retired and never reused.

## Groups

- **G1** · EXTERNAL · on SusanBones, the Mac: lives whether or not an agent is alive
- **G2** · SESSION: the architect’s
- **G3** · SESSION: the verifier’s

## Nodes

- **N1** · LINK-BRIDGE · the whole system, as it runs on 2026-11-08 (0.1.15) / A link the human clicks becomes an app link or an action on the Mac; the architect changes it
- **N2** · 👤 the human (John)
- **N3** · where links are shown: status-line rows, decision cards, _seats.md, calendar events
- **N4** · 🌐 other systems: sightline, watchbill, personal-tracker; their seats ask for routes and use them
- **N5** · 🏠⚙️ a bridge page, on the iPad (another instance)
- **N6** · 🌐 Pushcut, on the human’s iPhone
- **N7** · 🌐 Cloudflare Workers: the public /obsidian host
- **N8** · 🌐 GitHub and the Homebrew tap
- **N9** · the repository: bin/, public/, handler/, test/, README [logo]
- **N10** · 📁 dev-docs/intake/: requests from other systems [logo]
- **N11** · 📄 dev-docs/decisions.md: the human’s words [logo]
- **N12** · GIT HISTORY [logo]
- **N13** · 🏠⚙️ a bridge page (public/*.js), in the browser 🛡️ its allowlist
- **N14** · ⚙️ Caddy, the front door (link.localhost :80)
- **N15** · 🌐 Tailscale Serve (tailnet :5465 http, :5466 https)
- **N16** · 🏠⚙️ 🛡️ the link-bridge server (bin/link-bridge serve :5465): pages and POST /act/…
- **N17** · 🕹️ launchd: brew services, the front door’s LaunchDaemon
- **N18** · 📄 actions.toml: registered commands (0600, the operator’s)
- **N19** · ~/Library/Logs: the server’s and the handlers’ logs
- **N20** · ⚙️ macOS Launch Services: a scheme to its app
- **N21** · 🏠⚙️ the handler apps: Reveal in Finder.app, Jump to Session.app
- **N22** · 🏠⚙️ 🛡️ the gates: reveal_decode.py, reveal_obsidian.py, herdr_jump.py
- **N23** · ⚙️ Finder, Obsidian, obsidian-vault-setup
- **N24** · [herdr] herdr 
- **N25** · 🏠[herdr]🪝 herdr-open-links: link_handlers on Ctrl+click 
- **N26** · 🏗️⚙️ watchbill resume, herdr-lifecycle (the framework’s)
- **N27** · 🌐 a registered command: personal-tracker’s record_tap.py
- **N28** · 🖥️ what is in front: the window, the tab, the note
- **N29** · git [logo]
- **N30** · 🏗️[logo]🪝▸📝 🛡️ watchbill commit-msg hook: guards the trailers 
- **N31** · 💲🤖 💤 link-bridge-architect (lead designer, a seat) · opus
- **N32** · [claude]👁️ an idle notice on the verifier’s session 
- **N33** · 💲🤖 a cold verifier (a member session, one check) · opus

## Lines

- **E1** · N4 → N3 · ✎ WRITES text · a bridge link
- **E2** · N3 → N2 · 📖 READS the link
- **E3** · N2 → N13 · 🚀 STARTS · a click opens the page
- **E4** · N13 → N14 · ▶️ RUNS · GET the page; POST /act/… (X-Link-Bridge: 1)
- **E5** · N14 → N16 · ▶️ RUNS · the request, proxied
- **E6** · N9 → N16 · 📖 READS public/: the pages
- **E7** · N13 → N20 · 🚀 STARTS · reveal://, herdr-jump://, obsidian:// [the fragment passed its allowlist]
- **E8** · N20 → N21 · 🚀 STARTS · the scheme’s handler app
- **E9** · N20 → N23 · 🚀 STARTS · obsidian://, obsidian-vault-setup://
- **E10** · N21 → N22 · ▶️ RUNS · the gate for the link
- **E11** · N22 → N23 · ▶️ RUNS · open -R, the Obsidian CLI
- **E12** · N22 → N24 · ▶️ RUNS · herdr tab focus, workspace focus
- **E13** · N22 → N26 · ▶️ RUNS · herdr-lifecycle owner, siblings
- **E14** · N23 → N28 · ✋ WRITES metadata · the file shown, the note open
- **E15** · N24 → N28 · ✋ WRITES metadata · the tab in front
- **E16** · N28 → N2 · 📖 READS what came to the front
- **E17** · N22 → N19 · ✗ ✎ WRITES [a refused link] · a notification and a log line
- **E18** · N5 → N15 · ▶️ RUNS · POST /act/reveal, /act/herdr-jump [on the Mac button]
- **E19** · N15 → N16 · ▶️ RUNS · the request, with the caller’s login
- **E20** · N16 → N22 · ▶️ RUNS · the same gates as the handler apps
- **E21** · N16 → N26 · ▶️ RUNS · watchbill resume ‹system› --seat ‹seat› [one at a time; once a minute a seat]
- **E22** · N26 → N31 · [herdr]🚀 STARTS · the asleep seat, resumed
- **E23** · N6 → N15 · ▶️ RUNS · POST /act/personal-tracker-tap [token, login]
- **E24** · N18 → N16 · 📖 READS the registration
- **E25** · N16 → N27 · ▶️ RUNS · the fixed argv, the values as --params
- **E26** · N16 → N19 · ✎ WRITES text · one line per action and refusal
- **E27** · N17 → N16 · 🚀 STARTS · link-bridge serve, kept alive
- **E28** · N17 → N14 · 🚀 STARTS · Caddy, as root
- **E29** · N2 → N24 · 🚀 STARTS · a Ctrl+click on a link in a pane
- **E30** · N24 → N25 · ▶️ RUNS · the link_handler for the scheme
- **E31** · N25 → N20 · 🚀 STARTS · open reveal://, obsidian://
- **E32** · N25 → N24 · ▶️ RUNS · herdr tab focus (herdr-jump.py)
- **E33** · N4 → N10 · ✎ WRITES text · an intake note
- **E34** · N4 → N31 · [herdr]🔔 doorbell · pane [if a seat is live]
- **E35** · N10 → N31 · 📖 READS the request
- **E36** · N31 → N2 · [claude]📨 note · AskUserQuestion [outside the standing grant]
- **E37** · N2 → N31 · [herdr]💬 in its tab: the answer
- **E38** · N31 → N11 · ✎ + [logo] WRITES AND COMMITS · the human’s words, verbatim
- **E39** · N31 → N9 · ✎ WRITES text · the route, its tests, the README, on build/‹run›
- **E40** · N31 → N33 · [herdr]🚀 STARTS · a cold verifier with its brief
- **E41** · N9 → N33 · 📖 READS the change, cold
- **E42** · N33 → N9 · ✎ + [logo] WRITES AND COMMITS · its verdict, PASS or FAIL
- **E43** · N33 → N31 · [claude]📨 note · direct: the verdict commit
- **E44** · N31 → N32 · [claude]🚀 STARTS · notify me when the verifier is idle
- **E45** · N32 → N31 · 👁️ the verifier went idle · self-armed
- **E46** · N31 → N29 · ▶️ RUNS · watchbill land: the merge, Watchbill-Approved
- **E47** · N29 → N30 · ▶️ RUNS · ▸📝 on commit-msg
- **E48** · N30 → N9 · ✗ COMMITS [logo] [commit-msg: a trailer missing] ⟳ next try
- **E49** · N31 → N12 · COMMITS [logo] · the landing, with its trailers
- **E50** · N31 → N8 · ▶️ RUNS · git push, the tag, the tap’s formula
- **E51** · N31 → N17 · ▶️ RUNS · brew upgrade, brew services restart
- **E52** · N31 → N7 · ▶️ RUNS · deploy.sh [the human gave the token]
- **E53** · N31 → N4 · [claude]📨 note · direct: the interface changed
