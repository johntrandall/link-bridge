#!/bin/sh
# render-here.sh <name>...: the trial's render, in this run folder (Ariel's render.sh writes only inside Ariel's repository).
# Runs gen-<name>.py, numbers it with the copied number-drawing.py (writes ../_numbered/ and ../drawing-<name>-numbered-index.md),
# renders ../png/<name>.png at natural size times 2, shrunk to at most 1990 px a side, with Ariel's mermaid.config.json, and reports its size.
set -eu
HERE=$(cd "$(dirname "$0")" && pwd); SET=$(dirname "$HERE")
CFG=/Users/johnrandall/dev/ariel-notation/notation/mermaid.config.json
for name in "$@"; do
  python3 "$HERE/gen-$name.py"
  python3 "$HERE/number-drawing.py" "$name" >/dev/null
  mmdc -q -i "$SET/_numbered/$name.mermaid" -o "$SET/_numbered/$name.svg" -c "$CFG" -b white
  # natural size at scale 2 (mmdc's default 800 px page width would shrink a wide drawing), then shrunk to at most 1990 px a side
  WH=$(python3 -c "import re,sys,math; m=re.search(r'viewBox=\"[^ ]+ [^ ]+ ([0-9.]+) ([0-9.]+)', open(sys.argv[1]).read()); print(math.ceil(max(float(m.group(1)), float(m.group(2)))))" "$SET/_numbered/$name.svg")
  mmdc -q -i "$SET/_numbered/$name.mermaid" -o "$SET/png/$name.png" -c "$CFG" -b white --size "$WH" -s 2
  magick "$SET/png/$name.png" -resize '1990x1990>' "$SET/png/$name.png"
  magick identify -format "$name %w x %h\n" "$SET/png/$name.png"
done
