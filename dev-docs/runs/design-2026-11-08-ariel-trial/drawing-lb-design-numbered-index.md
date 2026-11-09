# lb-design, numbered: every element with its number

One line per element, in number order. Numbers are stable: an element keeps its number when its text changes, a new element takes the next unused number, and a removed element's number is retired and never reused.

## Groups

- **G1** · SESSION: the architect’s
- **G2** · SESSION: the verifier’s
- **G3** · EXTERNAL

## Nodes

- **N1** · LINK-BRIDGE · 5. A request, to a release / The 2026-11-05 /wake build as the case
- **N2** · 👤 the human
- **N3** · 💲🤖 another system’s seat (watchbill’s lead designer): asks, then uses the route
- **N4** · 📁 dev-docs/intake/ [logo]
- **N5** · 📄 dev-docs/decisions.md [logo]
- **N6** · build/wake: the route, its tests, the README, the run folder [logo]
- **N7** · GIT HISTORY: main [logo]
- **N8** · 🌐 GitHub, the Homebrew tap
- **N9** · 💲🤖 link-bridge-architect (lead designer, a seat) · opus
- **N10** · [claude]👁️ the idle notice on the verifier 
- **N11** · 💲🤖 a cold security verifier (a member session) · opus
- **N12** · git [logo]
- **N13** · 🏗️[logo]🪝▸📝 🛡️ watchbill commit-msg hook: guards the trailers 
- **N14** · 🕹️ launchd (brew services)

## Lines

- **E1** · N3 → N4 · ✎ WRITES text · an intake note (watchbill intake send)
- **E2** · N3 → N9 · [herdr]🔔 doorbell · pane: read the intake note [if the seat is live]
- **E3** · N4 → N9 · 📖 READS the request
- **E4** · N9 → N2 · [claude]📨 note · AskUserQuestion: build it? [it starts an agent: outside the grant]
- **E5** · N2 → N9 · [herdr]💬 in its tab: Yes, build it as proposed
- **E6** · N9 → N5 · ✎ + [logo] WRITES AND COMMITS · his words, the time, the channel
- **E7** · N9 → N6 · ✎ + [logo] WRITES AND COMMITS · the route and its tests
- **E8** · N9 → N11 · [herdr]🚀 STARTS · a cold verifier with its brief [the human chose Opus]
- **E9** · N9 → N10 · [claude]🚀 STARTS · notify me when it is idle
- **E10** · N6 → N11 · 📖 READS the change, cold
- **E11** · N11 → N6 · ✎ + [logo] WRITES AND COMMITS · security-verdict.md: FAIL, then PASS
- **E12** · N11 → N9 · [claude]📨 note · direct: the verdict commit
- **E13** · N10 → N9 · 👁️ the verifier went idle · self-armed
- **E14** · N9 → N12 · ▶️ RUNS · watchbill land: merge build/wake [PASS on the tip]
- **E15** · N12 → N13 · ▶️ RUNS · ▸📝 on commit-msg
- **E16** · N13 → N6 · ✗ COMMITS [logo] [no Watchbill-Approved citing the approval] ⟳ next try
- **E17** · N9 → N7 · COMMITS [logo] · the landing, Watchbill-Approved: decisions.md
- **E18** · N9 → N8 · ▶️ RUNS · git push, tag v0.1.15, the tap’s formula and its sha
- **E19** · N9 → N14 · ▶️ RUNS · brew upgrade, brew services restart link-bridge
- **E20** · N9 → N3 · [herdr]📨 note · pane: /wake shipped, the interface line
