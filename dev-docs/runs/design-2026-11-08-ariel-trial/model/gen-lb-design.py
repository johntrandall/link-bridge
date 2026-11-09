#!/usr/bin/env python3
"""gen-lb-design.py: part drawing 5 of link-bridge, a request to a release (the /wake build of 2026-11-05 as the case): another system's seat
files an intake note and rings; the architect reads it, asks the human when it is outside his standing grant, records his words, builds on a
branch, starts a cold verifier as a session of its own and asks Claude Code for an idle notice on it, lands through watchbill's commit-msg
hook, releases (tag, tap, brew), and tells the consumers."""
from lbcommon import *
o = init('TB', 35, 50, wrap=240); e = Edges()
o.append('  TITLE["LINK-BRIDGE · 5. A request, to a release<br/>The 2026-11-05 /wake build as the case"]:::note')
o += [f'  HU["{H} the human"]:::human',
      f'  OS["{P} another system’s seat (watchbill’s lead designer): asks, then uses the route"]:::outside',
      f'  INT[("📁 dev-docs/intake/ {GIT}")]:::store',
      f'  DEC[("📄 dev-docs/decisions.md {GIT}")]:::store',
      f'  CODE[("build/wake: the route, its tests, the README, the run folder {GIT}")]:::store',
      f'  HIST[("{GIT} GIT HISTORY: main")]:::store',
      '  GH["🌐 GitHub, the Homebrew tap"]:::outside',
      '  subgraph sess["SESSION: the architect’s"]', '    direction TB', '    SPS[______________________________]:::spacer',
      f'    AR["{P} link-bridge-architect (lead designer, a seat) · opus"]:::seat',
      f'    IDLE["{hybrid("claude", G["watch"])} the idle notice on the verifier"]:::engine', '  end',
      '  subgraph vsess["SESSION: the verifier’s"]', '    direction TB',
      f'    VF["{P} a cold security verifier (a member session) · opus"]:::crew', '  end',
      '  subgraph ext["EXTERNAL"]', '    direction TB', '    SPX[_______________]:::spacer',
      f'    GT["{GIT} git"]:::engine',
      f'    HK["{FW}{hybrid("git", G["hook"])}▸📝 {GUARD} watchbill commit-msg hook: guards the trailers"]:::engine',
      f'    LA["{LD} launchd (brew services)"]:::engine', '  end', '']
e('w', 'OS', 'INT', f'{G["write"]} WRITES text · an intake note (watchbill intake send)')
e('x', 'OS', 'AR', f'{hybrid("herdr", G["bell"])} doorbell · pane: read the intake note [if the seat is live]')
e('r', 'INT', 'AR', '📖 READS the request')
e('x', 'AR', 'HU', f'{hybrid("claude", G["msg"])} note · AskUserQuestion: build it? [it starts an agent: outside the grant]')
e('x', 'HU', 'AR', f'{hybrid("herdr", G["chat"])} in its tab: Yes, build it as proposed')
e('wc', 'AR', 'DEC', f'{G["write"]} + {GIT} WRITES AND COMMITS · his words, the time, the channel')
e('wc', 'AR', 'CODE', f'{G["write"]} + {GIT} WRITES AND COMMITS · the route and its tests')
e('s', 'AR', 'VF', f'{hybrid("herdr", "🚀")} STARTS · a cold verifier with its brief [the human chose Opus]')
e('s', 'AR', 'IDLE', f'{hybrid("claude", "🚀")} STARTS · notify me when it is idle')
e('r', 'CODE', 'VF', '📖 READS the change, cold')
e('wc', 'VF', 'CODE', f'{G["write"]} + {GIT} WRITES AND COMMITS · security-verdict.md: FAIL, then PASS')
e('x', 'VF', 'AR', f'{hybrid("claude", G["msg"])} note · direct: the verdict commit')
e('x', 'IDLE', 'AR', f'{G["watch"]} the verifier went idle · self-armed')
e('u', 'AR', 'GT', '▶️ RUNS · watchbill land: merge build/wake [PASS on the tip]')
e('u', 'GT', 'HK', '▶️ RUNS · ▸📝 on commit-msg')
e('c', 'HK', 'CODE', f'✗ COMMITS {GIT} [no Watchbill-Approved citing the approval] ⟳ next try', fail=True)
e('c', 'AR', 'HIST', f'COMMITS {GIT} · the landing, Watchbill-Approved: decisions.md')
e('u', 'AR', 'GH', '▶️ RUNS · git push, tag v0.1.15, the tap’s formula and its sha')
e('u', 'AR', 'LA', '▶️ RUNS · brew upgrade, brew services restart link-bridge')
e('x', 'AR', 'OS', f'{hybrid("herdr", G["msg"])} note · pane: /wake shipped, the interface line')
write(__file__, o, e, (('sess', 'sess'), ('vsess', 'sess'), ('ext', 'ext')), 'TITLE ~~~ HU')
