# machine, numbered: every element with its number

One line per element, in number order. Numbers are stable: an element keeps its number when its text changes, a new element takes the next unused number, and a removed element's number is retired and never reused.

## Groups

- **G5** · EXTERNAL: admin-technical (its front-door kit)
- **G8** · TAB: one browser tab, until it closes
- **G9** · PROCESS: link-bridge serve, until it exits (no Ariel frame; a plain group)

## Nodes

- **N2** · ⚙️ the browser (Chrome, Safari; on the Mac or an iPad)
- **N5** · 📄 ~/Library/Logs/link-bridge.log
- **N6** · ⚙️ Caddy, the front door: link.localhost :80 to :5465 (root)
- **N7** · 📄 frontdoor/com.link-bridge.front-door.plist (the repo kit) 🕹️@system (NOT INSTALLED)
- **N8** · ⚙️ Tailscale Serve: susanbones :5465 http and :5466 https (sets Tailscale-User-Login)
- **N9** · 📄 tailscale serve config (tailscaled) @machine:all
- **N10** · 🕹️ launchd
- **N11** · 📄 ~/Library/LaunchAgents/sh.brew.link-bridge.plist (KeepAlive, RunAtLoad; brew services wrote it) 🕹️@per-user
- **N12** · ⚙️ Launch Services (macOS: who opens a URL scheme)
- **N13** · 📄 URL-scheme registrations: reveal:// and herdr-jump:// to the two applets @operator:all
- **N14** · 🏠⚙️ Reveal in Finder.app (applet, ~/Applications)
- **N23** · ⚙️ macOS on SusanBones: boot, login, shutdown
- **N38** · 📄 com.johnrandall.local-front-door.plist and its Caddyfile (root, 0644) 🕹️@system
- **N41** · 🏠⚙️ a bridge page and its script (public/*.js)
- **N42** · 🏠⚙️ link-bridge serve :5465 (bin/link-bridge)
- **N43** · 📄 the wake slot: WAKE_LAST, last wake per seat (in memory) 🔒
- **N44** · 📄 rate buckets per action (in memory)

## Lines

- **E6** · N6 → N42 · ▶️ RUNS · the same request, proxied to 127.0.0.1:5465
- **E8** · N8 → N42 · ▶️ RUNS · the same request, proxied to 127.0.0.1:5465
- **E9** · N9 → N8 · 📖 READS its serve config
- **E11** · N2 → N41 · 🚀 STARTS · the page and its script, on load
- **E15** · N13 → N12 · 📖 READS which app owns the scheme
- **E16** · N12 → N14 · 🚀 STARTS · Reveal in Finder.app, with the URL
- **E46** · N11 → N10 · 📖 READS the job
- **E47** · N10 → N42 · 🚀 STARTS · at load (at login), kept alive · launchd
- **E48** · N38 → N10 · 📖 READS the job
- **E49** · N38 → N6 · 📖 READS the Caddyfile
- **E50** · N10 → N6 · 🚀 STARTS · at load (at boot), kept alive · launchd
- **E51** · N42 → N5 · ✎ WRITES text · its stderr (the plist sends it here)
- **E52** · N23 → N42 · ⏹️ STOPS · at a reboot or a logout [the in-memory stores go with it]
- **E53** · N23 → N6 · ⏹️ STOPS · at a reboot
- **E54** · N23 → N10 · 🚀 STARTS · at boot; its per-user jobs at login
