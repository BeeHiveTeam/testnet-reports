Epoch and node name: epoch 9, ext-12

Public pool address: `-1:16324b18f105d73e5c791984c055269a45405bb799d5950b168024a32063e22f`

Term: 3

Election ID and observed UTC interval: `1796688000`; 2026-12-07 12:01:32–21:59:46 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: NOT RUN — a complete term-specific pre-election snapshot was not retained. The host snapshot below is a follow-up from 2026-12-10, not a reconstruction of pre-election conditions. A graceful validator stop and restart was recorded at approximately 2026-12-07 17:48 UTC.

Stake acceptance (result and public receipt or coordinator reference): PASS — Elector confirmed the stake to the pool at 2026-12-07 12:00:53Z; lt `432972000007`; transaction hash `A4niCt0pU8aCok67Nx/eF7108Y2OKp68TRJ5dY8oOw0=`.

Handover (result, key-block ID, active term and membership): PASS — key block `330485`; root hash `avcWvxync/93Lppgrg2tPfWw5TYBeGvIZEQxsnqSrfY=`; ext-12 was in the term-3 validator set.

Previous stake recovery (result and receipt, if due): PASS — term-2 stake recovery of `10336.795526299 TOS` from the Elector at 2026-12-08 12:00:26Z; lt `592758000009`; transaction hash `g8MyJ3uVlpYX3nBcDGYSqvwZhm7Wt8dq53NwTJQ0sdA=`.

Read check (UTC, successes/20, median/p95, first and last heads): NOT RUN — the approved observer endpoints `127.0.0.1:48081` and `127.0.0.1:48083` were not listening during the 2026-12-10 follow-up inspection. The validator's separate local JSON-RPC endpoint on `127.0.0.1:8081` is not a substitute.

Coordinated load window (if any, host observations before and after): NOT RUN — no coordinated load window was recorded for this term.

Incident or unresolved item: A graceful validator stop and restart was recorded at approximately 2026-12-07 17:48 UTC. Shutdown completed successfully; no crash evidence was identified. The chain-confirmed stake, handover and set membership are PASS as recorded above.

Clock (check-clock.py line and its UTC time): NOT RUN for the historical term-3 window — no contemporaneous output was retained. Separate follow-up check at 2026-12-10 12:51:05Z: `clock ok: ntpd with 1 selected source, offset +0.020 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes`.

Current follow-up host snapshot (2026-12-10 12:44:02Z; not historical term-3 evidence):
- CPU: AMD Ryzen 9 5950X, 32 logical CPUs.
- Kernel: `6.8.0-151-generic`.
- RAM: 125 GiB total; 112 GiB available.
- Data volume: 7.0 TB total; 6.6 TB available.
- Validator service: active (running) at inspection.
