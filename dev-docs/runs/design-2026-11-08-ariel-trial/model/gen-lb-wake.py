#!/usr/bin/env python3
"""gen-lb-wake.py: part drawing 3 of link-bridge, /wake: the one built-in action that starts an agent (0.1.15). watchbill writes _seats.md
with a /wake link per asleep seat; the human clicks it in Obsidian and presses the page's one button; the server takes its wake lock, checks
the per-seat cooldown, and runs `watchbill resume <system> --seat <seat>`; watchbill refuses a seat that is not asleep, an unknown system, or
a session past its hard line, else spawns the seat through herdr with its whole conversation."""
from lbcommon import *
o = init('TB', 35, 50, wrap=240); e = Edges()
o.append('  TITLE["LINK-BRIDGE · 3. /wake: a link that starts an agent<br/>The button is the gate; watchbill judges the rest"]:::note')
o += [f'  HU["{H} the human"]:::human',
      f'  SEATS[("_seats.md, in the queue vault: a /wake link per asleep seat")]:::store',
      '  subgraph ext["EXTERNAL · on the Mac"]', '    direction TB', '    SPX[__________________________]:::spacer',
      f'    WBD["{WB} watchbill (the framework’s): writes _seats.md"]:::engine',
      f'    PAGE["{PJ} the /wake page: the command, and one button"]:::engine',
      f'    SRV["{PJ} {GUARD} the link-bridge server: guards the slugs, one wake at a time"]:::engine',
      '    LOCK[("the wake lock, and the last wake per seat (the server’s memory)")]:::store',
      f'    WBR["{WB} {GUARD} watchbill resume: guards the seat’s state"]:::engine',
      '    LED[("herdr-lifecycle’s ledger: which seats are asleep")]:::store',
      f'    HD["{hybrid("herdr", "")} herdr"]:::engine',
      '  end',
      '  subgraph sess["SESSION: the seat’s, resumed"]', '    direction TB', '    SPS[____________________]:::spacer',
      f'    SEAT["{P} 💤 an asleep seat (a lead designer or a steward) · opus"]:::seat', '  end', '']
e('w', 'WBD', 'SEATS', f'{G["write"]} WRITES text · a row and its /wake link')
e('r', 'SEATS', 'HU', '📖 READS the row, in Obsidian')
e('s', 'HU', 'PAGE', '🚀 STARTS · a click opens /wake + system/seat')
e('u', 'HU', 'PAGE', '▶️ RUNS · presses Wake it on the Mac (once; it then disables)')
e('u', 'PAGE', 'SRV', '▶️ RUNS · POST /act/wake {system, seat}, X-Link-Bridge: 1')
e('r', 'LOCK', 'SRV', '📖 READS the lock and the seat’s last wake')
e('w', 'SRV', 'LOCK', f'{G["hand"]} WRITES metadata · takes the lock; stamps the seat')
e('u', 'SRV', 'PAGE', '✗ ▶️ RUNS [a wake is running; this seat woke under a minute ago] · 409', fail=True)
e('u', 'SRV', 'WBR', '▶️ RUNS · watchbill resume ‹system› --seat ‹seat› [two slugs; a 300 s timeout]')
e('r', 'LED', 'WBR', '📖 READS the seat’s state')
e('u', 'WBR', 'PAGE', '✗ ▶️ RUNS [not asleep, live included; unknown; past its hard line] · 409', fail=True)
e('u', 'WBR', 'HD', '▶️ RUNS · herdr-lifecycle spawn, in the seat’s own workspace')
e('s', 'HD', 'SEAT', f'{hybrid("herdr", "🚀")} STARTS (resume) · the seat, with its whole conversation')
write(__file__, o, e, (('ext', 'ext'), ('sess', 'sess')), 'TITLE ~~~ HU')
