#!/usr/bin/env python3
"""gen-reveal-click.py: a part drawing: the human clicks a /reveal link in the status line on the Mac, and Finder selects the file.
The reveal gate COLLAPSED: one ⊞ box on the applet's act; its ⊞ opens reveal-gate, the gate expanded."""
import lines as L
from drawing import build
build('reveal-click', 'A /REVEAL LINK CLICKED ON THE MAC · from a status-line row to a Finder window<br/>the reveal gate collapsed: one ⊞ box on the applet’s act',
      'HU SIGHT BR CADDY SRV PUB PAGE LS LSREG RAPP RBOX FINDER HLOGS'.split(),
      [L.ROW, L.CLICK, L.GET, L.PROXY, L.SERVE, L.PAGE_START, L.OPEN_REVEAL, L.LS_READ, L.START_R, L.R_GATE, L.R_FINDER, L.R_DENY, L.R_NOTE, L.R_LOG],
      collapsed=('rgate',))
