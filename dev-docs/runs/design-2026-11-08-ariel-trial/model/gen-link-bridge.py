#!/usr/bin/env python3
"""gen-link-bridge.py: the whole-system drawing of the watchbill system link-bridge, in Ariel's marks (Ariel field trial, run
design-2026-11-08-ariel-trial). Writes link-bridge.mermaid beside this file. Imports Ariel's notation.py by path, never a copy.
The system, as it runs today (2026-11-08, link-bridge 0.1.15): links written by other systems into the places the human reads (status line,
decision cards, _seats.md, calendar events); a click opens a bridge page, served by the link-bridge server behind a Caddy front door; the page
hands a custom scheme to macOS, whose handler apps run the project's gates and reveal, open, or focus; from an iPad the page POSTs /act/... over
the tailnet and the server runs the same gates; /act/wake runs watchbill resume, which starts an asleep seat; a registered action runs an
operator-written command for Pushcut; inside a herdr pane the herdr-open-links plugin is the second entry point. The design side: other
systems' seats file intake notes; the architect (lead designer, asleep) designs with the human, builds on a branch, has a cold verifier
session check it, lands through watchbill's commit-msg hook, releases, and tells the consumers.
Node ids are the numbering's keys: keep an id when its text changes."""
import os, sys
sys.path.insert(0, '/Users/johnrandall/dev/ariel-notation/notation')
from notation import G, GIT, hybrid, logos_last, init, FRAME, Edges
HERE = os.path.dirname(os.path.abspath(__file__))
P, WB, PJ, LD, H, FW, PR = G['paid'], G['wb'], G['proj'], G['launchd'], G['human'], G['framework'], G['project']
GUARD = G['guard']
o = init('TB', 30, 55, wrap=230)
e = Edges()

o.append('  TITLE["LINK-BRIDGE · the whole system, as it runs on 2026-11-08 (0.1.15)<br/>A link the human clicks becomes an app link or an action on the Mac; the architect changes it"]:::note')
o += [f'  HU["{H} the human (John)"]:::human',
      '  SHOWN[("where links are shown: status-line rows, decision cards, _seats.md, calendar events")]:::store',
      '  OSYS["🌐 other systems: sightline, watchbill, personal-tracker; their seats ask for routes and use them"]:::outside',
      f'  PAGE2["{PJ} a bridge page, on the iPad (another instance)"]:::ghost',
      '  PC["🌐 Pushcut, on the human’s iPhone"]:::outside',
      '  CF["🌐 Cloudflare Workers: the public /obsidian host"]:::outside',
      '  GH["🌐 GitHub and the Homebrew tap"]:::outside',
      f'  CODE[("the repository: bin/, public/, handler/, test/, README {GIT}")]:::store',
      f'  INT[("📁 dev-docs/intake/: requests from other systems {GIT}")]:::store',
      f'  DEC[("📄 dev-docs/decisions.md: the human’s words {GIT}")]:::store',
      f'  HIST[("{GIT} GIT HISTORY")]:::store',
      '  subgraph ext["EXTERNAL · on SusanBones, the Mac: lives whether or not an agent is alive"]', '    direction TB',
      '    SPX[____________________________________________]:::spacer',
      f'    PAGE["{PJ} a bridge page (public/*.js), in the browser {GUARD} its allowlist"]:::engine',
      '    CAD["⚙️ Caddy, the front door (link.localhost :80)"]:::engine',
      '    TS["🌐 Tailscale Serve (tailnet :5465 http, :5466 https)"]:::outside',
      f'    SRV["{PJ} {GUARD} the link-bridge server (bin/link-bridge serve :5465): pages and POST /act/…"]:::engine',
      f'    LA["{LD} launchd: brew services, the front door’s LaunchDaemon"]:::engine',
      '    ACT[("📄 actions.toml: registered commands (0600, the operator’s)")]:::store',
      '    LOG[("~/Library/Logs: the server’s and the handlers’ logs")]:::store',
      '    LS["⚙️ macOS Launch Services: a scheme to its app"]:::engine',
      f'    APPS["{PJ} the handler apps: Reveal in Finder.app, Jump to Session.app"]:::engine',
      f'    GATES["{PJ} {GUARD} the gates: reveal_decode.py, reveal_obsidian.py, herdr_jump.py"]:::engine',
      '    MACAPP["⚙️ Finder, Obsidian, obsidian-vault-setup"]:::engine',
      f'    HD["{hybrid("herdr", "")} herdr"]:::engine',
      f'    PLG["{PR}{hybrid("herdr", G["hook"])} herdr-open-links: link_handlers on Ctrl+click"]:::engine',
      f'    WBR["{WB} watchbill resume, herdr-lifecycle (the framework’s)"]:::engine',
      '    RT["🌐 a registered command: personal-tracker’s record_tap.py"]:::outside',
      '    SCREEN[("🖥️ what is in front: the window, the tab, the note")]:::store',
      f'    GT["{GIT} git"]:::engine',
      f'    HK["{FW}{hybrid("git", G["hook"])}▸📝 {GUARD} watchbill commit-msg hook: guards the trailers"]:::engine',
      '  end',
      '  subgraph sess["SESSION: the architect’s"]', '    direction TB',
      '    SPS[______________________________]:::spacer',
      f'    AR["{P} 💤 link-bridge-architect (lead designer, a seat) · opus"]:::seat',
      f'    IDLE["{hybrid("claude", G["watch"])} an idle notice on the verifier’s session"]:::engine',
      '  end',
      '  subgraph vsess["SESSION: the verifier’s"]', '    direction TB',
      f'    VF["{P} a cold verifier (a member session, one check) · opus"]:::crew',
      '  end', '']
for k, f in (('ext', 'ext'), ('sess', 'sess'), ('vsess', 'sess')): o.append(f'  style {k} {FRAME[f]}')
o.append('  classDef outside fill:#fff,stroke:#6b7280,color:#111,stroke-width:1px')
o.append('')

# The click: links written where the human reads them; a click opens a page; the page hands a scheme to macOS.
e('w', 'OSYS', 'SHOWN', f'{G["write"]} WRITES text · a bridge link')
e('r', 'SHOWN', 'HU', '📖 READS the link')
e('s', 'HU', 'PAGE', '🚀 STARTS · a click opens the page')
e('u', 'PAGE', 'CAD', '▶️ RUNS · GET the page; POST /act/… (X-Link-Bridge: 1)')
e('u', 'CAD', 'SRV', '▶️ RUNS · the request, proxied')
e('r', 'CODE', 'SRV', '📖 READS public/: the pages')
e('s', 'PAGE', 'LS', '🚀 STARTS · reveal://, herdr-jump://, obsidian:// [the fragment passed its allowlist]')
e('s', 'LS', 'APPS', '🚀 STARTS · the scheme’s handler app')
e('s', 'LS', 'MACAPP', '🚀 STARTS · obsidian://, obsidian-vault-setup://')
e('u', 'APPS', 'GATES', '▶️ RUNS · the gate for the link')
e('u', 'GATES', 'MACAPP', '▶️ RUNS · open -R, the Obsidian CLI')
e('u', 'GATES', 'HD', '▶️ RUNS · herdr tab focus, workspace focus')
e('u', 'GATES', 'WBR', '▶️ RUNS · herdr-lifecycle owner, siblings')
e('w', 'MACAPP', 'SCREEN', f'{G["hand"]} WRITES metadata · the file shown, the note open')
e('w', 'HD', 'SCREEN', f'{G["hand"]} WRITES metadata · the tab in front')
e('r', 'SCREEN', 'HU', '📖 READS what came to the front')
e('w', 'GATES', 'LOG', f'✗ {G["write"]} WRITES [a refused link] · a notification and a log line', fail=True)
# From the iPad, over the tailnet: the server runs the same gates.
e('u', 'PAGE2', 'TS', '▶️ RUNS · POST /act/reveal, /act/herdr-jump [on the Mac button]')
e('u', 'TS', 'SRV', '▶️ RUNS · the request, with the caller’s login')
e('u', 'SRV', 'GATES', '▶️ RUNS · the same gates as the handler apps')
# /act/wake: the one built-in action that starts an agent.
e('u', 'SRV', 'WBR', '▶️ RUNS · watchbill resume ‹system› --seat ‹seat› [one at a time; once a minute a seat]')
e('s', 'WBR', 'AR', f'{hybrid("herdr", "🚀")} STARTS · the asleep seat, resumed')
# A registered action.
e('u', 'PC', 'TS', '▶️ RUNS · POST /act/personal-tracker-tap [token, login]')
e('r', 'ACT', 'SRV', '📖 READS the registration')
e('u', 'SRV', 'RT', '▶️ RUNS · the fixed argv, the values as --params')
e('w', 'SRV', 'LOG', f'{G["write"]} WRITES text · one line per action and refusal')
# launchd keeps the server and the front door up.
e('s', 'LA', 'SRV', '🚀 STARTS · link-bridge serve, kept alive')
e('s', 'LA', 'CAD', '🚀 STARTS · Caddy, as root')
# The pane: the plugin is the second entry point.
e('s', 'HU', 'HD', '🚀 STARTS · a Ctrl+click on a link in a pane')
e('u', 'HD', 'PLG', '▶️ RUNS · the link_handler for the scheme')
e('s', 'PLG', 'LS', '🚀 STARTS · open reveal://, obsidian://')
e('u', 'PLG', 'HD', '▶️ RUNS · herdr tab focus (herdr-jump.py)')
# The design side: a request, the human's word, the build, the verifier, the landing, the release.
e('w', 'OSYS', 'INT', f'{G["write"]} WRITES text · an intake note')
e('x', 'OSYS', 'AR', f'{hybrid("herdr", G["bell"])} doorbell · pane [if a seat is live]')
e('r', 'INT', 'AR', '📖 READS the request')
e('x', 'AR', 'HU', f'{hybrid("claude", G["msg"])} note · AskUserQuestion [outside the standing grant]')
e('x', 'HU', 'AR', f'{hybrid("herdr", G["chat"])} in its tab: the answer')
e('wc', 'AR', 'DEC', f'{G["write"]} + {GIT} WRITES AND COMMITS · the human’s words, verbatim')
e('w', 'AR', 'CODE', f'{G["write"]} WRITES text · the route, its tests, the README, on build/‹run›')
e('s', 'AR', 'VF', f'{hybrid("herdr", "🚀")} STARTS · a cold verifier with its brief')
e('r', 'CODE', 'VF', '📖 READS the change, cold')
e('wc', 'VF', 'CODE', f'{G["write"]} + {GIT} WRITES AND COMMITS · its verdict, PASS or FAIL')
e('x', 'VF', 'AR', f'{hybrid("claude", G["msg"])} note · direct: the verdict commit')
e('s', 'AR', 'IDLE', f'{hybrid("claude", "🚀")} STARTS · notify me when the verifier is idle')
e('x', 'IDLE', 'AR', f'{G["watch"]} the verifier went idle · self-armed')
e('u', 'AR', 'GT', '▶️ RUNS · watchbill land: the merge, Watchbill-Approved')
e('u', 'GT', 'HK', '▶️ RUNS · ▸📝 on commit-msg')
e('c', 'HK', 'CODE', f'✗ COMMITS {GIT} [commit-msg: a trailer missing] ⟳ next try', fail=True)
e('c', 'AR', 'HIST', f'COMMITS {GIT} · the landing, with its trailers')
e('u', 'AR', 'GH', '▶️ RUNS · git push, the tag, the tap’s formula')
e('u', 'AR', 'LA', '▶️ RUNS · brew upgrade, brew services restart')
e('u', 'AR', 'CF', '▶️ RUNS · deploy.sh [the human gave the token]')
e('x', 'AR', 'OSYS', f'{hybrid("claude", G["msg"])} note · direct: the interface changed')

o.append('  classDef spacer fill:none,stroke:none,color:#ffffff00')
o.append('  TITLE ~~~ HU')
o += e.lines(); o.append('')
o += e.styles(1)
NAME = os.path.basename(__file__)[len('gen-'):-len('.py')]
open(os.path.join(HERE, NAME + '.mermaid'), 'w').write('\n'.join(logos_last(o)) + '\n')
