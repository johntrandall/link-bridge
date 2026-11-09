# lb-onmac, numbered: every element with its number

One line per element, in number order. Numbers are stable: an element keeps its number when its text changes, a new element takes the next unused number, and a removed element's number is retired and never reused.

## Groups

- **G1** · EXTERNAL · on the Mac, reached over the tailnet

## Nodes

- **N1** · LINK-BRIDGE · 2. On the Mac, from the iPad / The same gate as the handler app, behind the header and the Host allowlist
- **N2** · 👤 the human, on the iPad
- **N3** · 🏠⚙️ the /reveal page, on the iPad: the On the Mac button
- **N4** · 🌐 any other web page the iPad visits
- **N5** · 🌐 Tailscale Serve: https :5466, http :5465
- **N6** · 🏠⚙️ 🛡️ the link-bridge server: guards the header, the Host, the body
- **N7** · 🏠⚙️ 🛡️ reveal_decode.py: the path exists, not in a bundle
- **N8** · ⚙️ Finder
- **N9** · 🖥️ what is in front, on the Mac
- **N10** · ~/Library/Logs/link-bridge.log

## Lines

- **E1** · N2 → N3 · 🚀 STARTS · a tap opens the page
- **E2** · N3 → N5 · ▶️ RUNS · POST /act/reveal {path}, X-Link-Bridge: 1 [the On the Mac button]
- **E3** · N5 → N6 · ▶️ RUNS · the request, with Tailscale-User-Login
- **E4** · N6 → N7 · ▶️ RUNS · the gate [header present; Host is one of the bridge’s names]
- **E5** · N7 → N8 · ▶️ RUNS · open -R ‹path›
- **E6** · N8 → N9 · ✋ WRITES metadata · the file selected
- **E7** · N6 → N10 · ✎ WRITES text · the action, the caller’s login
- **E9** · N4 → N6 · ✗ ▶️ RUNS [no X-Link-Bridge: a preflight never answered; a foreign Host: 403]

## Retired numbers (removed from the drawing, never reused)

- **E8** · was EVIL>TS#1
