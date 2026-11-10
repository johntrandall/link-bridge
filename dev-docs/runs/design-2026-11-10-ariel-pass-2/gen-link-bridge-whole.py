#!/usr/bin/env python3
"""gen-link-bridge-whole.py: the whole-system drawing of link-bridge, read through its numbered index (Ariel README section 1, How to draw).
Levels: the reveal gate, the jump gate, and git's hooks at their glyph level (· via … ⊞); the wake lock at its glyph level (the default);
the board watch and launchd's jobs expanded."""
import lines as L
from drawing import build
SHOWN = ('HU SIGHT SEATS BR PAGE PUB SRV REQ WAKEST RATE ACTS LOG CADDY CADDYDEF KIT TS TSCFG LD AGPLIST LS LSREG RAPP JAPP HLOGS FINDER OBS '
         'HERDR PLUGIN WB SEAT PT PUSHCUT VSU OSMAC SENDER INTAKE DAEMON LDS WORK HIST UMB GH TAP BREW CF').split()
ALL = [v for k, v in vars(L).items() if k.isupper() and hasattr(v, 'label') and not k.startswith(('GLYPH_', 'EXP_'))]
build('link-bridge-whole', 'LINK-BRIDGE, THE WHOLE SYSTEM · read it through its numbered index<br/>gates and git hooks at their glyph level; the wake lock named on its claim',
      SHOWN, ALL, glyph=('rgate', 'jgate', 'githooks'), extra=(L.GLYPH_CLAIM, L.GLYPH_RELEASE))
