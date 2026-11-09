#!/usr/bin/env python3
"""gen-lb-onmac.py: part drawing 2 of link-bridge, "On the Mac" from an iPad: the page cannot hand reveal:// to an iPad, so it POSTs
/act/reveal over the tailnet; Tailscale Serve fronts the bridge; the server checks the header and the Host, then runs the same gate the
handler app runs. A page on another origin cannot send the header without a CORS preflight the server never answers."""
from lbcommon import *
o = init('TB', 35, 50, wrap=240); e = Edges()
o.append('  TITLE["LINK-BRIDGE · 2. On the Mac, from the iPad<br/>The same gate as the handler app, behind the header and the Host allowlist"]:::note')
o += [f'  HU["{H} the human, on the iPad"]:::human',
      f'  PAGE["{PJ} the /reveal page, on the iPad: the On the Mac button"]:::engine',
      '  EVIL["🌐 any other web page the iPad visits"]:::outside',
      '  subgraph ext["EXTERNAL · on the Mac, reached over the tailnet"]', '    direction TB', '    SPX[__________________________]:::spacer',
      '    TS["🌐 Tailscale Serve: https :5466, http :5465"]:::outside',
      f'    SRV["{PJ} {GUARD} the link-bridge server: guards the header, the Host, the body"]:::engine',
      f'    GATE["{PJ} {GUARD} reveal_decode.py: the path exists, not in a bundle"]:::engine',
      '    FIN["⚙️ Finder"]:::engine',
      '    SCREEN[("🖥️ what is in front, on the Mac")]:::store',
      '    LOG[("~/Library/Logs/link-bridge.log")]:::store',
      '  end', '']
e('s', 'HU', 'PAGE', '🚀 STARTS · a tap opens the page')
e('u', 'PAGE', 'TS', '▶️ RUNS · POST /act/reveal {path}, X-Link-Bridge: 1 [the On the Mac button]')
e('u', 'TS', 'SRV', '▶️ RUNS · the request, with Tailscale-User-Login')
e('u', 'SRV', 'GATE', '▶️ RUNS · the gate [header present; Host is one of the bridge’s names]')
e('u', 'GATE', 'FIN', '▶️ RUNS · open -R ‹path›')
e('w', 'FIN', 'SCREEN', f'{G["hand"]} WRITES metadata · the file selected')
e('w', 'SRV', 'LOG', f'{G["write"]} WRITES text · the action, the caller’s login')
e('u', 'EVIL', 'SRV', '✗ ▶️ RUNS [no X-Link-Bridge: a preflight never answered; a foreign Host: 403]', fail=True)
write(__file__, o, e, (('ext', 'ext'),), 'TITLE ~~~ HU')
