"""lines.py: the lines of the link-bridge model, each written once (Ariel README section 8, Draw your own, the lines module).

A line's words are its identity in the numbers registry, so every drawing draws these objects and never rewrites their words.
Constructions (README section 6) are named by via= (the act passes through it), mechanism= (drawn only expanded), and woken=
(the act a watcher triggers); BOXES gives each construction's ⊞ box, the nodes it holds, its glyph form, and the drawing it opens.
The wake lock has no box (a Lock never has one) and is drawn by hand at its two levels: GLYPH_* reach the 🔒 store, EXPANDED_*
reach the lock's own state.
"""
import sys
sys.path.insert(0, '/Users/johnrandall/dev/ariel-notation/notation')
from notation import G, HYBRIDS, hybrid, line

W, H, MSG, LOCK = G['write'], G['hand'], G['msg'], HYBRIDS['lock-guardrail']
HERDR_START = hybrid('herdr', G['start'])
HERDR_WATCH = hybrid('herdr', G['watch'])
KEEPER = 'daemon'

BOXES = {
    'rgate': ('RBOX', {'RGATE'}, f"{G['guard']} the reveal gate", 'reveal-gate'),
    'jgate': ('JBOX', {'JGATE'}, f"{G['guard']} the jump gate", None),
    'githooks': ('GBOX', {'GIT', 'GITHOOK'}, 'git and its hooks', None),
    'board': ('WATCHBOX', {'DAEMON'}, f"{G['retry']} on an intake note or a card · {KEEPER}", None),
    'launchd': ('LDBOX', {'LD', 'AGPLIST', 'SRV'}, None, 'machine'),
}

# --- where the links are shown, and the click ---------------------------------------------------------------------------------------
ROW = line('n', 'SIGHT', 'HU', f"{G['notify']} NOTIFIES · a status-line row with a bridge link")
HEALTH = line('u', 'SIGHT', 'CADDY', '▶️ RUNS · GET /healthz [is link-bridge answering?]')
READSEATS = line('r', 'SEATS', 'HU', '📖 READS a Wake with or a herdr-owner link')
CLICK = line('s', 'HU', 'BR', '🚀 STARTS · a tab, clicking a bridge link')
GET = line('u', 'BR', 'CADDY', '▶️ RUNS · GET /&lt;route&gt; on link.localhost [the fragment never leaves the browser]')
PROXY = line('u', 'CADDY', 'SRV', '▶️ RUNS · the same request, proxied to 127.0.0.1:5465')
GET_TS = line('u', 'BR', 'TS', '▶️ RUNS · GET /&lt;route&gt; from an iPad [on the tailnet]')
TS_PROXY = line('u', 'TS', 'SRV', '▶️ RUNS · the same request, proxied to 127.0.0.1:5465')
TS_CFG = line('r', 'TSCFG', 'TS', '📖 READS its serve config')
SERVE = line('r', 'PUB', 'SRV', '📖 READS the page')
PAGE_START = line('s', 'BR', 'PAGE', '🚀 STARTS · the page and its script, on load')

# --- a scheme link: the page, Launch Services, the applets ------------------------------------------------------------------------------
OPEN_REVEAL = line('x', 'PAGE', 'LS', f"[browser]{MSG} note · reveal://reveal?path=… [Always allow ticked for this host]")
OPEN_OBS = line('x', 'PAGE', 'LS', f"[browser]{MSG} note · obsidian://advanced-uri?… [the open-a-note parameters only]")
OPEN_JUMP = line('x', 'PAGE', 'LS', f"[browser]{MSG} note · herdr-jump://session/&lt;uuid&gt; or workspace/…")
LS_READ = line('r', 'LSREG', 'LS', '📖 READS which app owns the scheme')
START_R = line('s', 'LS', 'RAPP', '🚀 STARTS · Reveal in Finder.app, with the URL')
START_J = line('s', 'LS', 'JAPP', '🚀 STARTS · Jump to Session.app, with the URL')
OBS_OPEN = line('x', 'LS', 'OBS', f"{MSG} note · obsidian://…: opens the note [launches Obsidian if needed]")
VSU_START = line('s', 'LS', 'VSU', '🚀 STARTS · obsidian-vault-setup://open?path=…')

# the reveal gate: a check gate on the applet's act (README section 6, the levels table's check gate row: three levels, as a guardrail's)
R_FINDER = line('u', 'RAPP', 'FINDER', '▶️ RUNS · open -R &lt;path&gt;', via='rgate')
R_OBS = line('u', 'RAPP', 'OBS', '▶️ RUNS · obsidian vault=… and reveal in navigation [reveal://obsidian]', via='rgate')
R_GATE = line('u', 'RAPP', 'RGATE', '▶️ RUNS · the gate on the URL [exit 0, or refuse]', mechanism='rgate')
R_DENY = line('x', 'RGATE', 'RAPP', f"{MSG} denied · the reveal [gate: no such path, or inside a bundle]")
R_NOTE = line('n', 'RAPP', 'HU', f"{G['notify']} NOTIFIES · a notification: the link was refused")
R_LOG = line('w', 'RAPP', 'HLOGS', f'{W} WRITES text · one line per link')

# the jump gate
J_FOCUS = line('u', 'JAPP', 'HERDR', '▶️ RUNS · herdr tab focus, or workspace focus', via='jgate')
J_GATE = line('u', 'JAPP', 'JGATE', '▶️ RUNS · the gate on the URL [one uuid, or one workspace id or label]', mechanism='jgate')
J_LIST = line('u', 'JGATE', 'HERDR', '▶️ RUNS · herdr agent list, herdr workspace list')
J_OWNER = line('u', 'JGATE', 'WB', '▶️ RUNS · herdr-lifecycle owner &lt;uuid&gt; --json [owner/]')
J_DENY = line('x', 'JGATE', 'JAPP', f"{MSG} denied · the jump [gate: not one uuid, or no live pane holds it]")
J_NOTE = line('n', 'JAPP', 'HU', f"{G['notify']} NOTIFIES · Nobody holds that seat, or the link was refused")
J_LOG = line('w', 'JAPP', 'HLOGS', f'{W} WRITES text · one line per link')

# the same links inside a herdr pane: the plugin (one route, two entry points)
CTRL = line('u', 'HU', 'HERDR', '▶️ RUNS · Ctrl+click on a link in a pane')
P_RUN = line('u', 'HERDR', 'PLUGIN', '▶️ RUNS · its link handler, on obsidian://, file://, reveal://, herdr-jump://')
P_OPEN = line('x', 'PLUGIN', 'LS', f"{MSG} note · open &lt;the link&gt; [obsidian://, file://, reveal://]")
P_FOCUS = line('u', 'PLUGIN', 'HERDR', '▶️ RUNS · herdr tab focus [herdr-jump://, its own herdr-jump.py, in step with the app]')

# --- an action on the Mac: POST /act/<name> ------------------------------------------------------------------------------------------
PRESS = line('u', 'HU', 'PAGE', '▶️ RUNS · presses On the Mac, or Wake it on the Mac')
POST_MAC = line('u', 'PAGE', 'CADDY', '▶️ RUNS · POST /act/&lt;name&gt; [X-Link-Bridge: 1; on the Mac]')
POST_TS = line('u', 'PAGE', 'TS', '▶️ RUNS · POST /act/&lt;name&gt; [X-Link-Bridge: 1; from an iPad]')
PUSHCUT_POST = line('u', 'PUSHCUT', 'TS', '▶️ RUNS · POST /act/personal-tracker-tap [token, header, https :5466]')
THREAD = line('s', 'SRV', 'REQ', '🚀 STARTS · a thread for the request [Host is this bridge, else 403]')
REQ_ACTS = line('r', 'ACTS', 'REQ', '📖 READS the registered action: argv, params, token, logins, rate')
REQ_RATE = line('w', 'REQ', 'RATE', f'{W} WRITES · this call [token, login, then rate, else 429]')
REQ_PT = line('u', 'REQ', 'PT', '▶️ RUNS · record_tap.py --date --check --button [values clean; 20 s]')
REQ_REVEAL = line('u', 'REQ', 'FINDER', '▶️ RUNS · open -R &lt;path&gt; [POST /act/reveal]', via='rgate')
REQ_RGATE = line('u', 'REQ', 'RGATE', '▶️ RUNS · reveal_decode.py, as a subprocess', mechanism='rgate')
REQ_JUMP = line('u', 'REQ', 'HERDR', '▶️ RUNS · herdr tab focus [POST /act/herdr-jump, -owner, -workspace]', via='jgate')
REQ_JGATE = line('u', 'REQ', 'JGATE', '▶️ RUNS · herdr_jump.py, as a subprocess', mechanism='jgate')
REQ_LOG = line('w', 'REQ', 'LOG', f'{W} WRITES text · who asked, and each refusal')

# the wake, and its lock (no ⊞ box: README section 6, Lock). Glyph level: the claim and the release reach the 🔒 store.
GLYPH_CLAIM = line('w', 'REQ', 'WAKEST', f'{H} WRITES · claims the wake slot · via {LOCK} WAKE_LOCK ⊞ [if free, else 409]')
GLYPH_RELEASE = line('w', 'REQ', 'WAKEST', f'{H} WRITES · releases the wake slot · via {LOCK} WAKE_LOCK ⊞')
# expanded: the lock's own state, a store in memory (as a lock file is its own store)
EXP_CLAIM = line('w', 'REQ', 'LOCKST', f'{H} WRITES · claims WAKE_LOCK [if free, else 409]')
EXP_RELEASE = line('w', 'REQ', 'LOCKST', f'{H} WRITES · releases WAKE_LOCK')
COOL = line('r', 'WAKEST', 'REQ', '📖 READS the last wake of this seat [under 60 s ago: 409]')
WAKE = line('u', 'REQ', 'WB', '▶️ RUNS · watchbill resume &lt;system&gt; --seat &lt;seat&gt; [two slugs; 300 s]')
STAMP = line('w', 'REQ', 'WAKEST', f'{H} WRITES · the time of this wake [exit 0]')
SPAWN = line('s', 'WB', 'SEAT', f'{HERDR_START} STARTS · the seat in its own workspace, its conversation resumed [💤]')

# --- launchd and its jobs ------------------------------------------------------------------------------------------------------------
LD_READ = line('r', 'AGPLIST', 'LD', '📖 READS the job')
LD_SRV = line('s', 'LD', 'SRV', '🚀 STARTS · at load (at login), kept alive · launchd')
LD_READ_CADDY = line('r', 'CADDYDEF', 'LD', '📖 READS the job')
CADDY_READ = line('r', 'CADDYDEF', 'CADDY', '📖 READS the Caddyfile')
LD_CADDY = line('s', 'LD', 'CADDY', '🚀 STARTS · at load (at boot), kept alive · launchd')
SRV_LOG = line('w', 'SRV', 'LOG', f'{W} WRITES text · its stderr (the plist sends it here)')
# the machine (task 4): a reboot stops every process, and with them every in-memory store
REBOOT_SRV = line('stop', 'OSMAC', 'SRV', f"{G['stop']} STOPS · at a reboot or a logout [the in-memory stores go with it]")
REBOOT_CADDY = line('stop', 'OSMAC', 'CADDY', f"{G['stop']} STOPS · at a reboot")
OS_LD = line('s', 'OSMAC', 'LD', '🚀 STARTS · at boot; its per-user jobs at login')

# --- who changes link-bridge -----------------------------------------------------------------------------------------------------------
REQUEST = line('w', 'SENDER', 'INTAKE', f'{W} WRITES text · an intake note: a route it needs')
DAEMON_READ = line('r', 'INTAKE', 'DAEMON', '📖 READS the intake folder and the board [each pass]')
DAEMON_WAKE = line('x', 'DAEMON', 'LDS', f'{HERDR_WATCH} an intake note or a card [live; 💤 resumes] · {KEEPER}')
LDS_READ = line('r', 'INTAKE', 'LDS', '📖 READS the note')
LDS_WRITE = line('w', 'LDS', 'WORK', f'{W} WRITES text · a route, its gate, its tests (build/&lt;name&gt;)', woken='board')
LDS_GITRUN = line('u', 'LDS', 'GIT', '▶️ RUNS · watchbill commit (git commit)', mechanism='githooks')
GIT_HOOK = line('u', 'GIT', 'GITHOOK', '▶️ RUNS · ▸📝 on commit-msg')
HOOK_DENY = line('x', 'GITHOOK', 'LDS', f'{MSG} denied · the commit [commit-msg: a trailer missing] ⟳ next try')
COMMIT = line('c', 'LDS', 'HIST', 'COMMITS · the change, its trailers [explicit paths]', via='githooks')
PUSH_UMB = line('p', 'HIST', 'UMB', f"{G['push']} PUSHES · main, by the lead designer")
PUSH_GH = line('p', 'HIST', 'GH', f"{G['push']} PUSHES · main and the tag v0.1.N, by the lead designer")
TAP_WRITE = line('wc', 'LDS', 'TAP', f'{W} + WRITES AND COMMITS · the tag and its sha256')
BREW_READ = line('r', 'TAP', 'BREW', '📖 READS the formula (brew upgrade)')
BREW_PLIST = line('w', 'BREW', 'AGPLIST', f'{W} WRITES text · the plist (brew services start)')
DEPLOY = line('u', 'LDS', 'CF', '▶️ RUNS · ./deploy.sh: the tests, then wrangler deploy [secrets through op run]')
TELL = line('n', 'LDS', 'HU', f"{G['notify']} NOTIFIES · in its tab: the release, or what is outside its standing autonomy")
