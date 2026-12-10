Epoch and node name: epoch 9, ext-12

Term: 3
Election ID: `1796688000`
Observed UTC interval: 2026-12-07 12:01:32–21:59:46 UTC.

Public pool address: `-1:16324b18f105d73e5c791984c055269a45405bb799d5950b168024a32063e22f`

Elector stake confirmation to pool: PASS — 2026-12-07 12:00:53Z; logical time `432972000007`; transaction hash `A4niCt0pU8aCok67Nx/eF7108Y2OKp68TRJ5dY8oOw0=`.

Handover: PASS — key block `330485`; root hash `avcWvxync/93Lppgrg2tPfWw5TYBeGvIZEQxsnqSrfY=`.

Validator set membership: PASS — ext-12 is confirmed in the set for this term.

Previous stake recovery (term 2): PASS — `10336.795526299 TOS` recovered from the Elector on 2026-12-08 12:00:26Z; logical time `592758000009`; transaction hash `g8MyJ3uVlpYX3nBcDGYSqvwZhm7Wt8dq53NwTJQ0sdA=`.

Pre-election head, wallet balance, free disk, memory and restarts: NOT RUN — a complete term-specific pre-election snapshot was not retained. The host snapshot below is a follow-up from 2026-12-10, not a reconstruction of pre-election conditions. A graceful validator stop and restart was recorded at approximately 2026-12-07 17:48 UTC.

20-request read check: NOT RUN — the approved R2 loopback observer endpoints `127.0.0.1:48081` and `127.0.0.1:48083` were not listening during the 2026-12-10 follow-up inspection. The validator's separate local JSON-RPC endpoint on `127.0.0.1:8081` is not a substitute for the approved observer endpoints.

Coordinated load window: NOT RUN — no coordinated load window was recorded for this term.

Incident or unresolved item: A graceful validator stop and restart was recorded at approximately 2026-12-07 17:48 UTC. The shutdown completed successfully; no crash evidence was identified. The chain-confirmed stake, handover and set membership are PASS as recorded above.

Historical term-3 clock check: NOT RUN — no contemporaneous clock-check output was retained.

Current follow-up evidence (2026-12-10; not historical term-3 evidence)

Clock: PASS — check at 2026-12-10 12:51:05Z:
`clock ok: ntpd with 1 selected source, offset +0.020 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes`.

Host resource snapshot at 2026-12-10 12:44:02Z:
- CPU: AMD Ryzen 9 5950X, 32 logical CPUs.
- Kernel: `6.8.0-151-generic`.
- RAM: 125 GiB total; 112 GiB available.
- Data volume: 7.0 TB total; 6.6 TB available.
- Validator service: active (running) at inspection; local validator JSON-RPC listening on `127.0.0.1:8081`.
- `tosctl` local endpoint: listening on `127.0.0.1:8080`.

The 20-request observer read check remains NOT RUN; no PASS is claimed for it.
