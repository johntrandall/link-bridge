#!/usr/bin/env python3
"""gen-reveal-gate.py: the reveal gate's zoomed-in view: the gate EXPANDED, on both its callers, the applet and the bridge's request
thread (POST /act/reveal runs the same scripts). The request thread carries ↗: its wake lock is drawn in a sibling drawing, wake."""
import lines as L, nodes
from drawing import build
build('reveal-gate', 'THE REVEAL GATE, ZOOMED IN · what it checks before Finder or Obsidian opens anything<br/>expanded: the applet and the bridge each run the gate, and act only on its exit 0',
      'LS RAPP REQ RGATE FINDER OBS HU HLOGS'.split(),
      [L.START_R, L.R_GATE, L.R_DENY, L.R_FINDER, L.R_OBS, L.R_NOTE, L.R_LOG, L.REQ_RGATE, L.REQ_REVEAL],
      variants={'REQ': nodes.REQ_JUMP})
