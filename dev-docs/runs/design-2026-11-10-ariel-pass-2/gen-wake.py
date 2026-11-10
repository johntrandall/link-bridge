#!/usr/bin/env python3
"""gen-wake.py: a part drawing: the human wakes an asleep seat from an iPad, from a Wake with link in _seats.md.
The wake lock EXPANDED: the claim and the release reach WAKE_LOCK's own state; two requests at once are an INSTANCE frame and its copy."""
import lines as L
from drawing import build
build('wake', 'A SEAT WOKEN FROM AN IPAD · /wake#&lt;system&gt;/&lt;seat&gt;, one wake at a time<br/>the wake lock expanded: WAKE_LOCK is its own store, in the server’s memory',
      'HU SEATS BR TS TSCFG CADDY PUB PAGE SRV REQ WAKEST LOCKST LOG WB SEAT'.split(),
      [L.READSEATS, L.CLICK, L.GET_TS, L.TS_CFG, L.TS_PROXY, L.SERVE, L.PAGE_START, L.PRESS, L.POST_TS, L.POST_MAC, L.PROXY, L.THREAD,
       L.EXP_CLAIM, L.COOL, L.WAKE, L.STAMP, L.EXP_RELEASE, L.SPAWN, L.REQ_LOG])
