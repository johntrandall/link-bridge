# lb-click, numbered: every element with its number

One line per element, in number order. Numbers are stable: an element keeps its number when its text changes, a new element takes the next unused number, and a removed element's number is retired and never reused.

## Groups

- **G1** · EXTERNAL · on the Mac

## Nodes

- **N1** · LINK-BRIDGE · 1. A click on a /reveal link, on the Mac / The page and the handler app each check the link; neither runs anything
- **N2** · 👤 the human
- **N3** · 🌐 sightline (the status line’s program, another system)
- **N4** · a status-line row: http://link.localhost/reveal + the path in the fragment
- **N5** · public/reveal.html, reveal.js [logo]
- **N6** · 🏠⚙️ 🛡️ the /reveal page, in the browser: guards the fragment’s shape
- **N7** · ⚙️ Caddy, the front door (link.localhost :80, loopback only)
- **N8** · 🏠⚙️ the link-bridge server (:5465)
- **N9** · ⚙️ macOS Launch Services
- **N10** · 🏠⚙️ Reveal in Finder.app
- **N11** · 🏠⚙️ 🛡️ reveal_decode.py: the path exists, and is not inside an app bundle
- **N12** · ⚙️ Finder
- **N13** · 🖥️ what is in front: a Finder window, the file selected
- **N14** · ~/Library/Logs/reveal-in-finder.log, a notification

## Lines

- **E1** · N3 → N4 · ✎ WRITES text · the link (session-links url)
- **E2** · N4 → N2 · 📖 READS the row
- **E3** · N2 → N6 · 🚀 STARTS · a click opens the page
- **E4** · N6 → N7 · ▶️ RUNS · GET /reveal (the fragment stays in the browser)
- **E5** · N7 → N8 · ▶️ RUNS · the request, proxied to 127.0.0.1:5465
- **E6** · N5 → N8 · 📖 READS the page’s files
- **E7** · N6 → N9 · 🚀 STARTS · reveal://reveal?path=… [the fragment is one path]
- **E8** · N6 → N13 · ✗ 🚀 STARTS [any other fragment] · the page says refused
- **E9** · N9 → N10 · 🚀 STARTS · the app registered for reveal://
- **E10** · N10 → N11 · ▶️ RUNS · the gate, with the link
- **E11** · N11 → N12 · ▶️ RUNS · open -R ‹path› [the path passed]
- **E12** · N11 → N14 · ✗ ▶️ RUNS [missing, or inside a bundle] · nothing opens
- **E13** · N12 → N13 · ✋ WRITES metadata · the file selected, never opened
- **E14** · N13 → N2 · 📖 READS where the file is
