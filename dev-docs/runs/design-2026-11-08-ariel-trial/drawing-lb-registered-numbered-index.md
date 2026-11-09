# lb-registered, numbered: every element with its number

One line per element, in number order. Numbers are stable: an element keeps its number when its text changes, a new element takes the next unused number, and a removed element's number is retired and never reused.

## Groups

- **G1** · EXTERNAL · on the Mac

## Nodes

- **N1** · LINK-BRIDGE · 4. A registered action: Pushcut taps on the iPhone / The request brings values; only the operator’s file names the command
- **N2** · 👤 the human, as the Mac’s operator
- **N3** · 🌐 Pushcut, on the human’s iPhone: a notification button
- **N4** · 🌐 Tailscale Serve: sets Tailscale-User-Login
- **N5** · 🏠⚙️ 🛡️ the link-bridge server: guards header, token, login, rate, values
- **N6** · 📄 ~/.config/link-bridge/actions.toml (0600): argv, params, token, allow_logins
- **N7** · the rate counter per action (the server’s memory)
- **N8** · 🌐 personal-tracker’s record_tap.py (another system’s, run here)
- **N9** · personal-tracker’s records

## Lines

- **E1** · N2 → N6 · ✎ WRITES text · a registration (link-bridge token)
- **E2** · N3 → N4 · ▶️ RUNS · POST /act/personal-tracker-tap {date, check, button} [token]
- **E3** · N4 → N5 · ▶️ RUNS · the request, with the caller’s login
- **E4** · N6 → N5 · 📖 READS the registration, on every call
- **E5** · N5 → N7 · ✋ WRITES metadata · counts the call
- **E6** · N5 → N3 · ✗ ▶️ RUNS [header or token wrong: 403; login not allowed; over the rate: 429; a bad value: 400]
- **E7** · N5 → N8 · ▶️ RUNS · the fixed argv, each value as --‹param› [no retry; 504 on a timeout]
- **E8** · N8 → N9 · ✎ WRITES text · one tap
