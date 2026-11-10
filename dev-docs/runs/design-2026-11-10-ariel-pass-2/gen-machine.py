#!/usr/bin/env python3
"""gen-machine.py: a part drawing for task 4: the machine and the lifetimes. What a reboot stops, what launchd starts again at boot and at
login, which stores die with a process or a tab, and the front-door kit that is shipped but not installed. launchd's jobs EXPANDED."""
import lines as L
from drawing import build
build('machine', 'SUSANBONES, THE MAC · what a reboot ends and what comes back<br/>launchd’s jobs expanded; the PROCESS and TAB groups are lifetimes Ariel has no frame for',
      'OSMAC LD AGPLIST CADDYDEF KIT CADDY TS TSCFG SRV WAKEST RATE LOG LS LSREG RAPP BR PAGE'.split(),
      [L.OS_LD, L.REBOOT_SRV, L.REBOOT_CADDY, L.LD_READ, L.LD_SRV, L.LD_READ_CADDY, L.LD_CADDY, L.CADDY_READ, L.PROXY, L.TS_CFG, L.TS_PROXY,
       L.SRV_LOG, L.LS_READ, L.START_R, L.PAGE_START])
