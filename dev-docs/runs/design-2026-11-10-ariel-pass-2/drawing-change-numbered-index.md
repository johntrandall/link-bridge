# change, numbered: every element with its number

One line per element, in number order. Numbers are stable: an element keeps its number when its text changes, a new element takes the next unused number, and a removed element's number is retired and never reused.

## Groups

- **G7** · EXTERNAL: a requesting system

## Nodes

- **N1** · 👤 the human
- **N24** · 📁 dev-docs/intake/ [git]
- **N26** · 💲[claude]🤖 💤🗂️ the link-bridge lead designer · opus 
- **N27** · 📁 the repo: bin/, handler/, public/, README, packaging/ [git]
- **N28** · GIT HISTORY · link-bridge
- **N29** · GIT HISTORY · umbridge mirror dev/link-bridge
- **N30** · 🌐 GitHub: johntrandall/link-bridge, its release
- **N31** · 📄 johntrandall/tap: Formula/link-bridge.rb [git]
- **N32** · ⚙️ Homebrew: brew upgrade, brew services
- **N33** · 🌐 Cloudflare Workers: the public host of public/
- **N40** · 💲[claude]🤖 another system's seat (a requester) 
- **N46** · ⊞ board watch
- **N47** · ⊞ 🛡️ git and its hooks [git]@local 
- **N48** · ⊞ launchd and its jobs · opens machine

## Lines

- **E55** · N40 → N24 · ✎ WRITES text · an intake note: a route it needs
- **E58** · N24 → N26 · 📖 READS the note
- **E59** · N26 → N27 · ✎ WRITES text · a route, its gate, its tests (build/<name>)
- **E61** · N28 → N29 · ⬆️ PUSHES · main, by the lead designer
- **E62** · N28 → N30 · ⬆️ PUSHES · main and the tag v0.1.N, by the lead designer
- **E63** · N26 → N31 · ✎ + WRITES AND COMMITS · the tag and its sha256
- **E64** · N31 → N32 · 📖 READS the formula (brew upgrade)
- **E66** · N26 → N33 · ▶️ RUNS · ./deploy.sh: the tests, then wrangler deploy [secrets through op run]
- **E67** · N26 → N1 · 📣 NOTIFIES · in its tab: the release, or what is outside its standing autonomy
- **E70** · N24 → N46 · 📖 READS the intake folder and the board [each pass]
- **E71** · N46 → N26 · [herdr]👁️ an intake note or a card [live; 💤 resumes] · daemon
- **E72** · N47 → N26 · 📨 denied · the commit [commit-msg: a trailer missing] ⟳ next try
- **E73** · N26 → N47 · COMMITS · the change, its trailers [explicit paths]; continued N47 → N28 · [let through]
- **E74** · N32 → N48 · ✎ WRITES text · the plist (brew services start)
