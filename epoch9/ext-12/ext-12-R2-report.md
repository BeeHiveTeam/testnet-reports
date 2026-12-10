Epoch and node name: epoch 9, ext-12

Public pool address: `-1:16324b18f105d73e5c791984c055269a45405bb799d5950b168024a32063e22f`

Election ID and observed UTC interval: `1796601600`; 2026-12-06 12:00–22:00 UTC. Local elections journal observed ext-12 participation during 2026-12-06 12:00:52–21:59:32 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: NOT RUN — cycle-specific pre-election head, wallet balance, disk and memory snapshot were not captured. A graceful validator stop and restart was recorded at approximately 2026-12-06 09:59 UTC.

Stake acceptance (result and public receipt or coordinator reference): PASS — Elector confirmed the stake to the pool at 2026-12-06 12:00:13Z; lt `274070000007`; transaction hash `7xMX8jALflKyBxbg4I6qULmbUNRTef5HCgfmUfD+VAQ=`.

Handover (result, key-block ID, active term and membership): PASS — handover key block `270828`; root hash `cxayge0QNAf+5ODggQjmMqtVEmSi1xt85RIcmFqiE+0=`; ext-12 was in the term-2 validator set.

Previous stake recovery (result and receipt, if due): PASS — term-1 stake recovery of `10352.788203896 TOS` from the Elector at 2026-12-07 12:00:13Z; lt `432908000009`; transaction hash `gjrH+j7Pn5PQ8oI4ov/I6btZBIctVP6NNVjUeiwmM9M=`.

Read check (UTC, successes/20, median/p95, first and last heads): NOT RUN — the approved observer endpoints `127.0.0.1:48081` and `127.0.0.1:48083` were not listening during the 2026-12-10 follow-up check; the validator's separate local RPC endpoint is not a substitute.

Coordinated load window (if any, host observations before and after): NOT RUN — no coordinated load window was recorded.

Incident or unresolved item: The validator underwent a graceful stop and restart at approximately 2026-12-06 09:59 UTC. Shutdown completed successfully; no crash evidence was identified. Cycle-specific pre-election host metrics and read-check results were not retained.

Clock (check-clock.py line and its UTC time): NOT RUN — no contemporaneous term-2 clock-check output was retained. A separate follow-up check passed on 2026-12-10 12:51:05Z: `clock ok: ntpd with 1 selected source, offset +0.020 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes`.
