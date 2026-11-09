# lb-wake, numbered: every element with its number

One line per element, in number order. Numbers are stable: an element keeps its number when its text changes, a new element takes the next unused number, and a removed element's number is retired and never reused.

## Groups

- **G1** · EXTERNAL · on the Mac
- **G2** · SESSION: the seat’s, resumed

## Nodes

- **N1** · LINK-BRIDGE · 3. /wake: a link that starts an agent / The button is the gate; watchbill judges the rest
- **N2** · 👤 the human
- **N3** · _seats.md, in the queue vault: a /wake link per asleep seat
- **N4** · 🏗️⚙️ watchbill (the framework’s): writes _seats.md
- **N5** · 🏠⚙️ the /wake page: the command, and one button
- **N6** · 🏠⚙️ 🛡️ the link-bridge server: guards the slugs, one wake at a time
- **N7** · the wake lock, and the last wake per seat (the server’s memory)
- **N8** · 🏗️⚙️ 🛡️ watchbill resume: guards the seat’s state
- **N9** · herdr-lifecycle’s ledger: which seats are asleep
- **N10** · [herdr] herdr 
- **N11** · 💲🤖 💤 an asleep seat (a lead designer or a steward) · opus

## Lines

- **E1** · N4 → N3 · ✎ WRITES text · a row and its /wake link
- **E2** · N3 → N2 · 📖 READS the row, in Obsidian
- **E3** · N2 → N5 · 🚀 STARTS · a click opens /wake + system/seat
- **E4** · N2 → N5 · ▶️ RUNS · presses Wake it on the Mac (once; it then disables)
- **E5** · N5 → N6 · ▶️ RUNS · POST /act/wake {system, seat}, X-Link-Bridge: 1
- **E6** · N7 → N6 · 📖 READS the lock and the seat’s last wake
- **E7** · N6 → N7 · ✋ WRITES metadata · takes the lock; stamps the seat
- **E8** · N6 → N5 · ✗ ▶️ RUNS [a wake is running; this seat woke under a minute ago] · 409
- **E9** · N6 → N8 · ▶️ RUNS · watchbill resume ‹system› --seat ‹seat› [two slugs; a 300 s timeout]
- **E10** · N9 → N8 · 📖 READS the seat’s state
- **E11** · N8 → N5 · ✗ ▶️ RUNS [not asleep, live included; unknown; past its hard line] · 409
- **E12** · N8 → N10 · ▶️ RUNS · herdr-lifecycle spawn, in the seat’s own workspace
- **E13** · N10 → N11 · [herdr]🚀 STARTS (resume) · the seat, with its whole conversation
