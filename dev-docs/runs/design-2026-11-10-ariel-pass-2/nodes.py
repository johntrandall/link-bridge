"""nodes.py: the nodes of the link-bridge model, drawn in Ariel (field trials pass two, run design-2026-11-10-ariel-pass-2).

One line per node, each written once and imported by every drawing of the model, so a node keeps one number in every drawing
(Ariel README section 7 and section 8, Draw your own, the lines module). The model is link-bridge as it runs today on SusanBones
(the Mac): the bridge server, its pages, its two handler apps and their gates, the front door, the tailnet listener, the herdr
plugin, the consumers that show its links, the callers that use its actions, and the seat that changes it.

Each value is the node's whole Mermaid line, `ID[...]` or `ID[(...)]` with its class; NODE[id] gives it by id.
Platforms Ariel's library lacks (a web browser, macOS Launch Services, Caddy, Tailscale Serve, Finder, Homebrew) are drawn as plain
programs with no platform mark and their name in words; see log.md.
"""
import sys
sys.path.insert(0, '/Users/johnrandall/dev/ariel-notation/notation')
from notation import node, aspirational, not_installed

def box(i, label, cls): return f'{i}["{label}"]:::{cls}'
def store(i, label, cls='store'): return f'{i}[("{label}")]:::{cls}'

NODE = {}
def add(i, line): NODE[i] = line; return line

# --- people and the things that show links -------------------------------------------------------------------------------------------
HU = add('HU', box('HU', node('human', 'the human'), 'human'))
# the browser: a platform with no mark in Ariel's library; no owner mark (README section 3: no owner mark for the machine)
BR = add('BR', box('BR', node('program', 'the browser (Chrome, Safari; on the Mac or an iPad)'), 'engine'))
PAGE = add('PAGE', box('PAGE', node('program', 'a bridge page and its script (public/*.js)', owner='project'), 'engine'))

# --- the bridge on the Mac ---------------------------------------------------------------------------------------------------------
PUB = add('PUB', store('PUB', node('folder', 'public/: the pages', git=True)))
SRV = add('SRV', box('SRV', node('program', 'link-bridge serve :5465 (bin/link-bridge)', owner='project'), 'engine'))
REQ = add('REQ', box('REQ', node('program', 'a request thread of link-bridge serve', owner='project'), 'engine'))
WAKEST = add('WAKEST', store('WAKEST', node('file', 'the wake slot: WAKE_LAST, last wake per seat (in memory)', lock=True)))
LOCKST = add('LOCKST', store('LOCKST', node('file', 'WAKE_LOCK, a threading.Lock (in memory)')))  # the lock's own state, expanded: no 🔒, no scope
RATE = add('RATE', store('RATE', node('file', 'rate buckets per action (in memory)')))
ACTS = add('ACTS', store('ACTS', node('file', '~/.config/link-bridge/actions.toml (mode 0600)', scope='operator:all')))
LOG = add('LOG', store('LOG', node('file', '~/Library/Logs/link-bridge.log')))

# --- the doors in: the front door and the tailnet -------------------------------------------------------------------------------------
CADDY = add('CADDY', box('CADDY', node('program', 'Caddy, the front door: link.localhost :80 to :5465 (root)'), 'engine'))
TS = add('TS', box('TS', node('program', 'Tailscale Serve: susanbones :5465 http and :5466 https (sets Tailscale-User-Login)'), 'engine'))
TSCFG = add('TSCFG', store('TSCFG', node('file', 'tailscale serve config (tailscaled)', scope='machine:all')))
KIT = add('KIT', store('KIT', not_installed(node('file', 'frontdoor/com.link-bridge.front-door.plist (the repo kit)', scope=('launchd', 'system'))), 'absent'))

# --- launchd and its jobs -----------------------------------------------------------------------------------------------------------
LD = add('LD', box('LD', node('program', 'launchd', platform='launchd'), 'engine'))
AGPLIST = add('AGPLIST', store('AGPLIST', node('file', '~/Library/LaunchAgents/sh.brew.link-bridge.plist (KeepAlive, RunAtLoad; brew services wrote it)', scope=('launchd', 'per-user'))))
LDBOX = add('LDBOX', box('LDBOX', node('collapsed', 'launchd and its jobs'), 'collapsed'))  # two jobs, two scopes: the box carries none (Scope rule 6)

# --- the handler apps, their gates, and what they open ------------------------------------------------------------------------------
LS = add('LS', box('LS', node('program', 'Launch Services (macOS: who opens a URL scheme)'), 'engine'))
LSREG = add('LSREG', store('LSREG', node('file', 'URL-scheme registrations: reveal:// and herdr-jump:// to the two applets', scope='operator:all')))
RAPP = add('RAPP', box('RAPP', node('program', 'Reveal in Finder.app (applet, ~/Applications)', owner='project'), 'engine'))
JAPP = add('JAPP', box('JAPP', node('program', 'Jump to Session.app (applet, ~/Applications)', owner='project'), 'engine'))
RGATE = add('RGATE', box('RGATE', node('program', 'reveal_decode.py, reveal_obsidian.py (the reveal gate)', owner='project', guard=True), 'engine'))
JGATE = add('JGATE', box('JGATE', node('program', 'herdr_jump.py (the jump gate)', owner='project', guard=True), 'engine'))
RBOX = add('RBOX', box('RBOX', node('collapsed', 'the reveal gate', guard=True), 'collapsed'))
JBOX = add('JBOX', box('JBOX', node('collapsed', 'the jump gate', guard=True), 'collapsed'))
HLOGS = add('HLOGS', store('HLOGS', node('file', '~/Library/Logs/reveal-in-finder.log, jump-to-session.log')))
FINDER = add('FINDER', box('FINDER', node('program', 'Finder (open -R)'), 'engine'))
OBS = add('OBS', box('OBS', node('program', 'Obsidian (with Advanced URI)', platform='obsidian'), 'engine'))
HERDR = add('HERDR', box('HERDR', node('program', 'herdr (the server; tab focus, workspace focus)', platform='herdr'), 'engine'))
PLUGIN = add('PLUGIN', box('PLUGIN', node('hook', 'herdr-open-links: its link handlers on Ctrl+click (~/dev/herdr-open-links)', owner='project', platform='herdr', scope=('herdr', 'operator:all')), 'engine'))
WB = add('WB', box('WB', node('program', 'watchbill resume, then herdr-lifecycle spawn', owner='framework'), 'engine'))

# --- other systems --------------------------------------------------------------------------------------------------------------------
SEAT = add('SEAT', box('SEAT', node('agent', 'an asleep seat of the system named in the link', environment='paid', platform='claude', tab='💤', run='tabbed', model='opus'), 'seat'))
PT = add('PT', box('PT', node('program', 'record_tap.py (the registered action personal-tracker-tap)', owner='project'), 'engine'))
PUSHCUT = add('PUSHCUT', box('PUSHCUT', node('outside', 'Pushcut on the human\'s iPhone'), 'outside'))
SIGHT = add('SIGHT', box('SIGHT', node('program', 'sightline, the status line (claude-statusline)', owner='project'), 'engine'))
SEATS = add('SEATS', store('SEATS', node('file', '_seats.md and decision cards (watchbill\'s queue vault)')))
VSU = add('VSU', box('VSU', node('program', 'obsidian-vault-setup\'s handler app', owner='project'), 'engine'))
CADDYDEF = add('CADDYDEF', store('CADDYDEF', node('file', 'com.johnrandall.local-front-door.plist and its Caddyfile (root, 0644)', scope=('launchd', 'system'))))
CF = add('CF', box('CF', node('outside', 'Cloudflare Workers: the public host of public/'), 'outside'))

# --- the seat that changes link-bridge, and its stores ---------------------------------------------------------------------------------
LDS = add('LDS', box('LDS', node('agent', 'the link-bridge lead designer', environment='paid', platform='claude', tab='💤', run='tabbed', model='opus'), 'seat'))
DAEMON = add('DAEMON', box('DAEMON', node('watcher', 'watchbill\'s board daemon', owner='framework'), 'engine'))
INTAKE = add('INTAKE', store('INTAKE', node('folder', 'dev-docs/intake/', git=True)))
SENDER = add('SENDER', box('SENDER', node('agent', 'another system\'s seat (a requester)', environment='paid', platform='claude'), 'seat'))
WORK = add('WORK', store('WORK', node('folder', 'the repo: bin/, handler/, public/, README, packaging/', git=True)))
HIST = add('HIST', store('HIST', node('store', 'GIT HISTORY · link-bridge')))
UMB = add('UMB', store('UMB', node('store', 'GIT HISTORY · umbridge mirror dev/link-bridge')))
GH = add('GH', box('GH', node('outside', 'GitHub: johntrandall/link-bridge, its release'), 'outside'))
TAP = add('TAP', store('TAP', node('file', 'johntrandall/tap: Formula/link-bridge.rb', git=True)))
BREW = add('BREW', box('BREW', node('program', 'Homebrew: brew upgrade, brew services'), 'engine'))
GIT = add('GIT', box('GIT', node('program', 'git', platform='git'), 'engine'))
GBOX = add('GBOX', box('GBOX', node('collapsed', 'git and its hooks', guard=True, scope=('git', 'local')), 'collapsed'))
WATCHBOX = add('WATCHBOX', box('WATCHBOX', node('collapsed', 'board watch'), 'collapsed'))
GITHOOK = add('GITHOOK', box('GITHOOK', node('hook', 'watchbill commit-msg 0.18', owner='framework', platform='git', event='▸📝', guard=True, scope=('git', 'local')), 'engine'))

# --- the machine (task 4: no Ariel mark; drawn as notes and plain groups) -------------------------------------------------------------
OSMAC = add('OSMAC', box('OSMAC', node('program', 'macOS on SusanBones: boot, login, shutdown'), 'engine'))
# a sibling-drawing variant (README slot 11, the jump mark): the request thread, in a drawing whose wake lock is drawn elsewhere
REQ_JUMP = box('REQ', node('program', 'a request thread of link-bridge serve', owner='project', jump=True), 'engine')
