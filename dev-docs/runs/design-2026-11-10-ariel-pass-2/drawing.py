"""drawing.py: the one function every generator of the link-bridge model calls: it places the shown nodes in their frames, draws the
model's lines at the levels the drawing chooses (Edges.collapse, README section 6), and writes <name>.ariel.mermaid beside this file,
naming the model's one numbers registry, link-bridge.numbers.json (README section 8, `%% registry:`)."""
import os, sys
sys.path.insert(0, '/Users/johnrandall/dev/ariel-notation/notation')
from notation import init, frame, title, logos_last, SPACER_CLASS, Edges
import nodes
from lines import BOXES
HERE = os.path.dirname(os.path.abspath(__file__))

# Where each node lives: a frame key, or None for this system's long-lived nodes (no frame). PROCESS, TAB and MACHINE are plain groups,
# the workaround for lifetimes Ariel has no frame for (log.md, task 4).
HOME = {'SIGHT': 'ext-statusline', 'SEATS': 'ext-watchbill', 'PT': 'ext-tracker', 'VSU': 'ext-vaultsetup', 'CADDYDEF': 'ext-admin',
        'SEAT': 'ext-woken', 'SENDER': 'ext-requester', 'PAGE': 'tab', 'SRV': 'process', 'REQ': 'request', 'WAKEST': 'process',
        'RATE': 'process', 'LOCKST': 'process'}
FRAMES = {  # key: (kind, title, id, parent key)
    'ext-statusline': ('external', 'claude-statusline', 'extsl', None),
    'ext-watchbill': ('external', 'watchbill', 'extwb', None),
    'ext-tracker': ('external', 'personal-tracker', 'extpt', None),
    'ext-vaultsetup': ('external', 'obsidian-vault-setup', 'extvs', None),
    'ext-admin': ('external', 'admin-technical (its front-door kit)', 'extat', None),
    'ext-woken': ('external', 'the system the wake link names', 'extwk', None),
    'ext-requester': ('external', 'a requesting system', 'extrq', None),
    'tab': (None, 'TAB: one browser tab, until it closes', 'tab', None),
    'process': (None, 'PROCESS: link-bridge serve, until it exits (no Ariel frame; a plain group)', 'proc', None),
    'request': ('instance', 'one per request', 'inst', 'process'),
}

def build(name, heading, shown, lines, collapsed=(), glyph=(), extra=(), direction='TB', variants=None, keepers=('daemon',), group_style=None):
    """shown: node ids; lines: the model's line() objects this drawing draws (Edges.collapse picks what each level shows); extra: lines drawn
    as written (the wake lock's, by hand); variants: {id: a node line to use instead of nodes.NODE[id]} (a jump mark)."""
    variants = variants or {}
    o = init(direction, 30, 55, wrap=300)
    o.insert(2, '  %% registry: link-bridge.numbers.json')
    o.append('  ' + title(heading))
    def member(i): return variants.get(i, nodes.NODE[i])
    def frame_lines(key):
        kind, t, fid, _ = FRAMES[key]
        members = [member(i) for i in shown if HOME.get(i) == key]
        members += [frame_lines(k) for k, f in FRAMES.items() if f[3] == key and any(HOME.get(i) == k for i in shown)]
        ghost = 'another request, at the same time' if key == 'request' else None
        return frame(kind, t, *members, id=fid, spacer=24 if kind else 0, ghost=ghost)
    o += ['  ' + member(i) for i in shown if HOME.get(i) is None]
    for key, f in FRAMES.items():
        if f[3] is None and any(HOME.get(i) == key or any(HOME.get(j) == k and FRAMES[k][3] == key for j in shown for k in FRAMES) for i in shown):
            if any(HOME.get(i) == key for i in shown) or any(HOME.get(i) in FRAMES and FRAMES[HOME[i]][3] == key for i in shown):
                o += ['  ' + l for l in frame_lines(key)]
                if f[0] is None: o.append(f'  style {f[2]} fill:#fafaf9,stroke:#a8a29e,stroke-width:1px,stroke-dasharray:1 3')
    o.append('')
    e = Edges(keepers=keepers)
    e.collapse(lines, BOXES, collapsed=collapsed, glyph=glyph)
    for l in extra: e.draw(l)
    o.append('  ' + SPACER_CLASS)
    e.agreement(o)
    o += e.lines(); o.append('')
    o += e.styles(0)
    o += e.view_comments()
    open(os.path.join(HERE, f'{name}.ariel.mermaid'), 'w').write('\n'.join(logos_last(o)) + '\n')
    return e
