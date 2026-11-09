"""lbcommon.py: what the link-bridge trial drawings share: Ariel's notation.py imported by path, a node style for outside systems, and the
writer (gen-<name>.py writes <name>.mermaid beside it, as Ariel's own generators do)."""
import os, sys
sys.path.insert(0, '/Users/johnrandall/dev/ariel-notation/notation')
from notation import G, GIT, hybrid, logos_last, init, FRAME, Edges  # noqa: F401
P, WB, PJ, LD, H, FW, PR, GUARD = G['paid'], G['wb'], G['proj'], G['launchd'], G['human'], G['framework'], G['project'], G['guard']
OUTSIDE = '  classDef outside fill:#fff,stroke:#6b7280,color:#111,stroke-width:1px'
SPACER = '  classDef spacer fill:none,stroke:none,color:#ffffff00'
def write(path, o, e, frames, title_link=None):
    name = os.path.basename(path)[len('gen-'):-len('.py')]
    for k, f in frames: o.append(f'  style {k} {FRAME[f]}')
    o += [OUTSIDE, SPACER]
    off = 0
    if title_link: o.append(f'  {title_link}'); off = 1
    o += e.lines(); o.append('')
    o += e.styles(off)
    open(os.path.join(os.path.dirname(os.path.abspath(path)), name + '.mermaid'), 'w').write('\n'.join(logos_last(o)) + '\n')
