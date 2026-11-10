# reveal-click, numbered: every element with its number

One line per element, in number order. Numbers are stable: an element keeps its number when its text changes, a new element takes the next unused number, and a removed element's number is retired and never reused.

## Groups

- **G1** · EXTERNAL: claude-statusline
- **G8** · TAB: one browser tab, until it closes
- **G9** · PROCESS: link-bridge serve, until it exits (no Ariel frame; a plain group)

## Nodes

- **N1** · 👤 the human
- **N2** · ⚙️ the browser (Chrome, Safari; on the Mac or an iPad)
- **N3** · 📁 public/: the pages [git]
- **N6** · ⚙️ Caddy, the front door: link.localhost :80 to :5465 (root)
- **N12** · ⚙️ Launch Services (macOS: who opens a URL scheme)
- **N13** · 📄 URL-scheme registrations: reveal:// and herdr-jump:// to the two applets @operator:all
- **N14** · 🏠⚙️ Reveal in Finder.app (applet, ~/Applications)
- **N16** · 📄 ~/Library/Logs/reveal-in-finder.log, jump-to-session.log
- **N17** · ⚙️ Finder (open -R)
- **N34** · 🏠⚙️ sightline, the status line (claude-statusline)
- **N41** · 🏠⚙️ a bridge page and its script (public/*.js)
- **N42** · 🏠⚙️ link-bridge serve :5465 (bin/link-bridge)
- **N49** · ⊞ 🛡️ the reveal gate · opens reveal-gate

## Lines

- **E1** · N34 → N1 · 📣 NOTIFIES · a status-line row with a bridge link
- **E4** · N1 → N2 · 🚀 STARTS · a tab, clicking a bridge link
- **E5** · N2 → N6 · ▶️ RUNS · GET /<route> on link.localhost [the fragment never leaves the browser]
- **E6** · N6 → N42 · ▶️ RUNS · the same request, proxied to 127.0.0.1:5465
- **E10** · N3 → N42 · 📖 READS the page
- **E11** · N2 → N41 · 🚀 STARTS · the page and its script, on load
- **E12** · N41 → N12 · [browser]📨 note · reveal://reveal?path=… [Always allow ticked for this host]
- **E15** · N13 → N12 · 📖 READS which app owns the scheme
- **E16** · N12 → N14 · 🚀 STARTS · Reveal in Finder.app, with the URL
- **E22** · N14 → N1 · 📣 NOTIFIES · a notification: the link was refused
- **E23** · N14 → N16 · ✎ WRITES text · one line per link
- **E75** · N14 → N49 · ▶️ RUNS · open -R <path>; continued N49 → N17 · [let through]
- **E76** · N49 → N14 · 📨 denied · the reveal [gate: no such path, or inside a bundle]
