# reveal-gate, numbered: every element with its number

One line per element, in number order. Numbers are stable: an element keeps its number when its text changes, a new element takes the next unused number, and a removed element's number is retired and never reused.

## Groups

- **G9** · PROCESS: link-bridge serve, until it exits (no Ariel frame; a plain group)
- **G10** · INSTANCE: one per request

## Nodes

- **N1** · 👤 the human
- **N12** · ⚙️ Launch Services (macOS: who opens a URL scheme)
- **N14** · 🏠⚙️ Reveal in Finder.app (applet, ~/Applications)
- **N16** · 📄 ~/Library/Logs/reveal-in-finder.log, jump-to-session.log
- **N17** · ⚙️ Finder (open -R)
- **N18** · Obsidian (with Advanced URI) [obsidian]
- **N45** · 🏠⚙️ a request thread of link-bridge serve ↗
- **N50** · 🏠⚙️ 🛡️ reveal_decode.py, reveal_obsidian.py (the reveal gate)

## Lines

- **E16** · N12 → N14 · 🚀 STARTS · Reveal in Finder.app, with the URL
- **E22** · N14 → N1 · 📣 NOTIFIES · a notification: the link was refused
- **E23** · N14 → N16 · ✎ WRITES text · one line per link
- **E77** · N14 → N50 · ▶️ RUNS · the gate on the URL [exit 0, or refuse]
- **E78** · N50 → N14 · 📨 denied · the reveal [gate: no such path, or inside a bundle]
- **E79** · N14 → N17 · ▶️ RUNS · open -R <path>
- **E80** · N14 → N18 · ▶️ RUNS · obsidian vault=… and reveal in navigation [reveal://obsidian]
- **E81** · N45 → N50 · ▶️ RUNS · reveal_decode.py, as a subprocess
- **E82** · N45 → N17 · ▶️ RUNS · open -R <path> [POST /act/reveal]
