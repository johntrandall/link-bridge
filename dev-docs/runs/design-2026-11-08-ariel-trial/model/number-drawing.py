#!/usr/bin/env python3
"""number-drawing.py <name>: number EVERY element of a drawing, always (John, 2026-11-07: "diagram should always be numbered. Each node,
each line always has a number so we can talk about it"). Writes ../_numbered/<name>.mermaid, the source render.sh renders as the drawing's
one SVG, and ../drawing-<name>-numbered-index.md listing each number with its text.

Three diagram types: a flowchart (groups G = subgraphs, nodes N, lines E), a sequence diagram (participants N, messages E, band notes G;
Mermaid's own autonumber is removed so the two numberings never fight), a state diagram (states N, transitions E). A pseudo-state [*] is not
numbered; the transitions into and out of it are.

Numbers are STABLE: the first run seeds a registry, <name>.numbers.json, in source order. After that an element keeps its number whatever its
label says or wherever it moves; a new element takes the next unused number; a removed element's number is retired, listed in the index, and
never reused. Keys: a group, node, or participant by its id; a line by 'source>target#k' (k counts lines with the same source and target, in
source order); a band note by 'note#k'. Layout aids (an invisible ~~~ link, style, linkStyle, classDef) are not elements and are not numbered."""
import re, sys, os, json

name = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__)); SET = os.path.dirname(HERE)
src = open(os.path.join(HERE, name + '.mermaid'), encoding='utf-8').read()
reg_path = os.path.join(HERE, name + '.numbers.json')
reg = json.load(open(reg_path)) if os.path.exists(reg_path) else {}
for k in ('G', 'N', 'E', 'retired'):
    reg.setdefault(k, {})
first = next((l.strip() for l in src.split('\n') if l.strip() and not l.strip().startswith('%%')), '')
kind = 'sequence' if first.startswith('sequenceDiagram') else ('state' if first.startswith('stateDiagram') else 'flow')

def next_free(k):
    used = [int(v) for v in reg[k].values()] + [int(v) for key, v in reg['retired'].items() if key.startswith(k + ':')]
    return max(used + [0]) + 1
def number(k, key):
    if key not in reg[k]:
        reg[k][key] = next_free(k)
    return reg[k][key]

seen = {'G': {}, 'N': {}, 'E': {}}; pair = {}; out = []
def edge_key(a, b):
    n = pair.get((a, b), 0) + 1; pair[(a, b)] = n; return f'{a}>{b}#{n}'

if kind == 'flow':
    node_re = re.compile(r'^(\s*)([A-Za-z0-9_]+)(\[\(|\(\[|\[)"(.*)("\)\]|"\]\)|"\])(:::\w+)?\s*$')
    edge_re = re.compile(r'^(\s*)([A-Za-z0-9_]+)\s+(--|-\.|==)\s+"(.*)"\s+(-->|\.->|==>|--o|==o|\.-x)\s+([A-Za-z0-9_]+)\s*$')
    plain_re = re.compile(r'^(\s*)([A-Za-z0-9_]+)\s+---\s+([A-Za-z0-9_]+)\["(.*)"\](:::\w+)?\s*$')
    grp_re = re.compile(r'^(\s*)subgraph (\w+)\["(.*)"\]\s*$')
    for L in src.split('\n'):
        m = node_re.match(L)
        if m:
            k = m.group(2); n = number('N', k); seen['N'][k] = (n, m.group(4))
            out.append(f'{m.group(1)}{m.group(2)}{m.group(3)}"N{n} · {m.group(4)}{m.group(5)}{m.group(6) or ""}'); continue
        m = plain_re.match(L)
        if m:
            k = m.group(3); n = number('N', k); seen['N'][k] = (n, m.group(4))
            ek = edge_key(m.group(2), m.group(3)); en = number('E', ek); seen['E'][ek] = (en, '(a plain line, no label)', m.group(2), m.group(3))
            out.append(f'{m.group(1)}{m.group(2)} -- "E{en}" --- {m.group(3)}["N{n} · {m.group(4)}"]{m.group(5) or ""}'); continue
        m = edge_re.match(L)
        if m:
            ek = edge_key(m.group(2), m.group(6)); en = number('E', ek); seen['E'][ek] = (en, m.group(4), m.group(2), m.group(6))
            out.append(f'{m.group(1)}{m.group(2)} {m.group(3)} "E{en} · {m.group(4)}" {m.group(5)} {m.group(6)}'); continue
        m = grp_re.match(L)
        if m:
            k = m.group(2); n = number('G', k); seen['G'][k] = (n, m.group(3))
            out.append(f'{m.group(1)}subgraph {m.group(2)}["G{n} · {m.group(3)}"]'); continue
        out.append(L)

elif kind == 'sequence':
    part_re = re.compile(r'^(\s*)participant (\w+) as (.*)$')
    msg_re = re.compile(r'^(\s*)(\w+)(\s*(?:-->>|->>|--x|-x|--\)|-\))\s*)(\w+)\s*:\s*(.*)$')
    note_re = re.compile(r'^(\s*)note over ([\w,]+)\s*:\s*(.*)$')
    notes = 0
    for L in src.split('\n'):
        if L.strip() == 'autonumber':
            continue
        m = part_re.match(L)
        if m:
            k = m.group(2); n = number('N', k); seen['N'][k] = (n, m.group(3))
            out.append(f'{m.group(1)}participant {m.group(2)} as N{n} · {m.group(3)}'); continue
        m = note_re.match(L)
        if m:
            notes += 1; k = f'note#{notes}'; n = number('G', k); seen['G'][k] = (n, m.group(3))
            out.append(f'{m.group(1)}note over {m.group(2)}: G{n} · {m.group(3)}'); continue
        m = msg_re.match(L)
        if m:
            ek = edge_key(m.group(2), m.group(4)); en = number('E', ek); seen['E'][ek] = (en, m.group(5), m.group(2), m.group(4))
            out.append(f'{m.group(1)}{m.group(2)}{m.group(3)}{m.group(4)}: E{en} · {m.group(5)}'); continue
        out.append(L)

else:  # state diagram
    state_re = re.compile(r'^(\s*)state "(.*)" as (\w+)\s*$')
    trans_re = re.compile(r'^(\s*)(\[\*\]|\w+)\s*-->\s*(\[\*\]|\w+)\s*(?::\s*(.*))?$')
    for L in src.split('\n'):
        m = state_re.match(L)
        if m:
            k = m.group(3); n = number('N', k); seen['N'][k] = (n, m.group(2))
            out.append(f'{m.group(1)}state "N{n} · {m.group(2)}" as {m.group(3)}'); continue
        m = trans_re.match(L)
        if m:
            ek = edge_key(m.group(2), m.group(3)); en = number('E', ek); text = m.group(4) or ''
            seen['E'][ek] = (en, text or '(no label)', m.group(2), m.group(3))
            out.append(f'{m.group(1)}{m.group(2)} --> {m.group(3)} : E{en}' + (f' · {text}' if text else '')); continue
        out.append(L)

for k in ('G', 'N', 'E'):
    for key in list(reg[k]):
        if key not in seen[k]:
            reg['retired'][f'{k}:{key}'] = reg[k].pop(key)
os.makedirs(os.path.join(SET, '_numbered'), exist_ok=True)
open(os.path.join(SET, '_numbered', name + '.mermaid'), 'w', encoding='utf-8').write('\n'.join(out))
json.dump(reg, open(reg_path, 'w', encoding='utf-8'), indent=1, sort_keys=True)

def clean(l):
    l = re.sub(r'<br/>', ' / ', l)
    l = re.sub(r"<img[^>]*data:image/png[^>]*>", '[herdr]', l)
    l = re.sub(r"<img[^>]*data:image/svg\+xml;base64,PHN2ZyB3aWR0aD0iMjQ4[^>]*>", '[claude]', l)
    l = re.sub(r"<img[^>]*>", '[logo]', l)
    l = re.sub(r"<span[^>]*>|</span>", '', l)
    return l.replace('&lt;', '<').replace('&gt;', '>')
tag = {k: f'N{v[0]}' for k, v in seen['N'].items()}
md = [f'# {name}, numbered: every element with its number', '',
      'One line per element, in number order. Numbers are stable: an element keeps its number when its text changes, a new element takes the next unused number, and a removed element\'s number is retired and never reused.', '', '## Groups', '']
md += [f'- **G{n}** · {clean(l)}' for n, l in sorted((v[0], v[1]) for v in seen['G'].values())]
md += ['', '## Nodes', ''] + [f'- **N{n}** · {clean(l)}' for n, l in sorted((v[0], v[1]) for v in seen['N'].values())]
md += ['', '## Lines', ''] + [f'- **E{v[0]}** · {tag.get(v[2], v[2])} → {tag.get(v[3], v[3])} · {clean(v[1])}' for v in sorted(seen['E'].values(), key=lambda x: x[0])]
if reg['retired']:
    md += ['', '## Retired numbers (removed from the drawing, never reused)', ''] + [f'- **{k.split(":")[0]}{v}** · was {k.split(":", 1)[1]}' for k, v in sorted(reg['retired'].items(), key=lambda kv: (kv[0][0], kv[1]))]
open(os.path.join(SET, f'drawing-{name}-numbered-index.md'), 'w', encoding='utf-8').write('\n'.join(md) + '\n')
print(name, kind, len(seen['G']), 'groups', len(seen['N']), 'nodes', len(seen['E']), 'lines', len(reg['retired']), 'retired')
