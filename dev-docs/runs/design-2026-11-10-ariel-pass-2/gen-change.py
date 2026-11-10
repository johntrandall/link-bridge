#!/usr/bin/env python3
"""gen-change.py: a part drawing: who changes link-bridge. A requester's intake note, the board watch that wakes the lead designer, the
commit through git's hooks, the pushes, the tap, Homebrew, and the public host. The board watch, git and its hooks, and launchd and its
jobs COLLAPSED; launchd's box opens machine."""
import lines as L
from drawing import build
build('change', 'WHO CHANGES LINK-BRIDGE · from a requester’s intake note to the formula Homebrew installs<br/>board watch, git and its hooks, and launchd’s jobs collapsed',
      'SENDER INTAKE WATCHBOX LDS WORK GBOX HIST UMB GH TAP BREW LDBOX CF HU'.split(),
      [L.REQUEST, L.DAEMON_READ, L.DAEMON_WAKE, L.LDS_READ, L.LDS_WRITE, L.LDS_GITRUN, L.GIT_HOOK, L.HOOK_DENY, L.COMMIT, L.PUSH_UMB, L.PUSH_GH,
       L.TAP_WRITE, L.BREW_READ, L.BREW_PLIST, L.DEPLOY, L.TELL],
      collapsed=('board', 'githooks', 'launchd'))
