# wake, numbered: every element with its number

One line per element, in number order. Numbers are stable: an element keeps its number when its text changes, a new element takes the next unused number, and a removed element's number is retired and never reused.

## Groups

- **G2** · EXTERNAL: watchbill
- **G6** · EXTERNAL: the system the wake link names
- **G8** · TAB: one browser tab, until it closes
- **G9** · PROCESS: link-bridge serve, until it exits (no Ariel frame; a plain group)
- **G10** · INSTANCE: one per request

## Nodes

- **N1** · 👤 the human
- **N2** · ⚙️ the browser (Chrome, Safari; on the Mac or an iPad)
- **N3** · 📁 public/: the pages [git]
- **N5** · 📄 ~/Library/Logs/link-bridge.log
- **N6** · ⚙️ Caddy, the front door: link.localhost :80 to :5465 (root)
- **N8** · ⚙️ Tailscale Serve: susanbones :5465 http and :5466 https (sets Tailscale-User-Login)
- **N9** · 📄 tailscale serve config (tailscaled) @machine:all
- **N21** · 🏗️⚙️ watchbill resume, then herdr-lifecycle spawn
- **N35** · 📄 _seats.md and decision cards (watchbill's queue vault)
- **N39** · 💲[claude]🤖 💤🗂️ an asleep seat of the system named in the link · opus 
- **N41** · 🏠⚙️ a bridge page and its script (public/*.js)
- **N42** · 🏠⚙️ link-bridge serve :5465 (bin/link-bridge)
- **N43** · 📄 the wake slot: WAKE_LAST, last wake per seat (in memory) 🔒
- **N45** · 🏠⚙️ a request thread of link-bridge serve
- **N51** · 📄 WAKE_LOCK, a threading.Lock (in memory)

## Lines

- **E3** · N35 → N1 · 📖 READS a Wake with or a herdr-owner link
- **E4** · N1 → N2 · 🚀 STARTS · a tab, clicking a bridge link
- **E6** · N6 → N42 · ▶️ RUNS · the same request, proxied to 127.0.0.1:5465
- **E7** · N2 → N8 · ▶️ RUNS · GET /<route> from an iPad [on the tailnet]
- **E8** · N8 → N42 · ▶️ RUNS · the same request, proxied to 127.0.0.1:5465
- **E9** · N9 → N8 · 📖 READS its serve config
- **E10** · N3 → N42 · 📖 READS the page
- **E11** · N2 → N41 · 🚀 STARTS · the page and its script, on load
- **E31** · N1 → N41 · ▶️ RUNS · presses On the Mac, or Wake it on the Mac
- **E32** · N41 → N6 · ▶️ RUNS · POST /act/<name> [X-Link-Bridge: 1; on the Mac]
- **E33** · N41 → N8 · ▶️ RUNS · POST /act/<name> [X-Link-Bridge: 1; from an iPad]
- **E35** · N42 → N45 · 🚀 STARTS · a thread for the request [Host is this bridge, else 403]
- **E41** · N45 → N5 · ✎ WRITES text · who asked, and each refusal
- **E42** · N43 → N45 · 📖 READS the last wake of this seat [under 60 s ago: 409]
- **E43** · N45 → N21 · ▶️ RUNS · watchbill resume <system> --seat <seat> [two slugs; 300 s]
- **E44** · N45 → N43 · ✋ WRITES · the time of this wake [exit 0]
- **E45** · N21 → N39 · [herdr]🚀 STARTS · the seat in its own workspace, its conversation resumed [💤]
- **E83** · N45 → N51 · ✋ WRITES · claims WAKE_LOCK [if free, else 409]
- **E84** · N45 → N51 · ✋ WRITES · releases WAKE_LOCK
