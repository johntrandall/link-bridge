#!/bin/sh
# render-large.sh <name>: a full-size PNG of a numbered drawing (natural size, as Ariel's render.sh large does) cut into tiles of at most
# 1990 x 1990 px, ../png/<name>/rRcC.png, row by row; for a drawing too big to read at one PNG under 1990 px.
set -eu
HERE=$(cd "$(dirname "$0")" && pwd); SET=$(dirname "$HERE"); name=$1
CFG=/Users/johnrandall/dev/ariel-notation/notation/mermaid.config.json
mmdc -q -i "$SET/_numbered/$name.mermaid" -o "$SET/_numbered/$name.svg" -c "$CFG" -b white
SZ=$(python3 -c "import re,math,sys; m=re.search(r'viewBox=\"[^ ]+ [^ ]+ ([0-9.]+) ([0-9.]+)', open(sys.argv[1]).read()); print(math.ceil(max(float(m.group(1)),float(m.group(2)))))" "$SET/_numbered/$name.svg")
mmdc -q -i "$SET/_numbered/$name.mermaid" -o "$SET/png/$name-full.png" -c "$CFG" --size "$SZ" -b white
mkdir -p "$SET/png/$name"; rm -f "$SET/png/$name"/*.png
magick "$SET/png/$name-full.png" -crop 1990x1990 +repage "$SET/png/$name/tile-%02d.png"
magick identify -format "%f %w x %h\n" "$SET/png/$name-full.png" "$SET/png/$name"/*.png
