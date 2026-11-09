#!/usr/bin/env python3
"""gen-lb-click.py: part drawing 1 of link-bridge, a click on a /reveal link on the Mac: sightline writes the link into a status-line row; the
human clicks it; the page, served by the bridge behind the Caddy front door, checks the fragment and hands reveal:// to macOS; Reveal in
Finder.app runs its gate (reveal_decode.py) and `open -R`; Finder selects the file. Two refusals: the page's allowlist, and the gate's."""
from lbcommon import *
o = init('TB', 35, 50, wrap=240); e = Edges()
o.append('  TITLE["LINK-BRIDGE · 1. A click on a /reveal link, on the Mac<br/>The page and the handler app each check the link; neither runs anything"]:::note')
o += [f'  HU["{H} the human"]:::human',
      '  SL["🌐 sightline (the status line’s program, another system)"]:::outside',
      '  ROW[("a status-line row: http://link.localhost/reveal + the path in the fragment")]:::store',
      f'  CODE[("public/reveal.html, reveal.js {GIT}")]:::store',
      '  subgraph ext["EXTERNAL · on the Mac"]', '    direction TB', '    SPX[__________________________]:::spacer',
      f'    PAGE["{PJ} {GUARD} the /reveal page, in the browser: guards the fragment’s shape"]:::engine',
      '    CAD["⚙️ Caddy, the front door (link.localhost :80, loopback only)"]:::engine',
      f'    SRV["{PJ} the link-bridge server (:5465)"]:::engine',
      '    LS["⚙️ macOS Launch Services"]:::engine',
      f'    APP["{PJ} Reveal in Finder.app"]:::engine',
      f'    GATE["{PJ} {GUARD} reveal_decode.py: the path exists, and is not inside an app bundle"]:::engine',
      '    FIN["⚙️ Finder"]:::engine',
      '    SCREEN[("🖥️ what is in front: a Finder window, the file selected")]:::store',
      '    LOG[("~/Library/Logs/reveal-in-finder.log, a notification")]:::store',
      '  end', '']
e('w', 'SL', 'ROW', f'{G["write"]} WRITES text · the link (session-links url)')
e('r', 'ROW', 'HU', '📖 READS the row')
e('s', 'HU', 'PAGE', '🚀 STARTS · a click opens the page')
e('u', 'PAGE', 'CAD', '▶️ RUNS · GET /reveal (the fragment stays in the browser)')
e('u', 'CAD', 'SRV', '▶️ RUNS · the request, proxied to 127.0.0.1:5465')
e('r', 'CODE', 'SRV', '📖 READS the page’s files')
e('s', 'PAGE', 'LS', '🚀 STARTS · reveal://reveal?path=… [the fragment is one path]')
e('s', 'PAGE', 'SCREEN', '✗ 🚀 STARTS [any other fragment] · the page says refused', fail=True)
e('s', 'LS', 'APP', '🚀 STARTS · the app registered for reveal://')
e('u', 'APP', 'GATE', '▶️ RUNS · the gate, with the link')
e('u', 'GATE', 'FIN', '▶️ RUNS · open -R ‹path› [the path passed]')
e('u', 'GATE', 'LOG', '✗ ▶️ RUNS [missing, or inside a bundle] · nothing opens', fail=True)
e('w', 'FIN', 'SCREEN', f'{G["hand"]} WRITES metadata · the file selected, never opened')
e('r', 'SCREEN', 'HU', '📖 READS where the file is')
write(__file__, o, e, (('ext', 'ext'),), 'TITLE ~~~ HU')
