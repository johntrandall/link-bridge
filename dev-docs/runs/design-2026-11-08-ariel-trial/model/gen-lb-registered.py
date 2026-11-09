#!/usr/bin/env python3
"""gen-lb-registered.py: part drawing 4 of link-bridge, a registered action (0.1.12, 0.1.13): the operator writes a fixed command line into
actions.toml; Pushcut on the human's iPhone POSTs named values; the server checks header, token, login, rate, and each value, rereads the file
on every call, and runs the fixed argv with the values as --params; the command (another system's script) records the tap."""
from lbcommon import *
o = init('TB', 35, 50, wrap=240); e = Edges()
o.append('  TITLE["LINK-BRIDGE · 4. A registered action: Pushcut taps on the iPhone<br/>The request brings values; only the operator’s file names the command"]:::note')
o += [f'  HU["{H} the human, as the Mac’s operator"]:::human',
      '  PC["🌐 Pushcut, on the human’s iPhone: a notification button"]:::outside',
      '  subgraph ext["EXTERNAL · on the Mac"]', '    direction TB', '    SPX[__________________________]:::spacer',
      '    TS["🌐 Tailscale Serve: sets Tailscale-User-Login"]:::outside',
      f'    SRV["{PJ} {GUARD} the link-bridge server: guards header, token, login, rate, values"]:::engine',
      '    ACT[("📄 ~/.config/link-bridge/actions.toml (0600): argv, params, token, allow_logins")]:::store',
      '    RATE[("the rate counter per action (the server’s memory)")]:::store',
      '    RT["🌐 personal-tracker’s record_tap.py (another system’s, run here)"]:::outside',
      '    PT[("personal-tracker’s records")]:::store',
      '  end', '']
e('w', 'HU', 'ACT', f'{G["write"]} WRITES text · a registration (link-bridge token)')
e('u', 'PC', 'TS', '▶️ RUNS · POST /act/personal-tracker-tap {date, check, button} [token]')
e('u', 'TS', 'SRV', '▶️ RUNS · the request, with the caller’s login')
e('r', 'ACT', 'SRV', '📖 READS the registration, on every call')
e('w', 'SRV', 'RATE', f'{G["hand"]} WRITES metadata · counts the call')
e('u', 'SRV', 'PC', '✗ ▶️ RUNS [header or token wrong: 403; login not allowed; over the rate: 429; a bad value: 400]', fail=True)
e('u', 'SRV', 'RT', '▶️ RUNS · the fixed argv, each value as --‹param› [no retry; 504 on a timeout]')
e('w', 'RT', 'PT', f'{G["write"]} WRITES text · one tap')
write(__file__, o, e, (('ext', 'ext'),), 'TITLE ~~~ HU')
