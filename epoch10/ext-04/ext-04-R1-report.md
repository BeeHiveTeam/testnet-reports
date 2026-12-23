Epoch and node name: epoch 10, ext-04 (UTSA)

Public pool address: -1:627a431e919ead2cf2ffeff88135c5134e01267012b856a68490fec328eae60e

Election ID and observed UTC interval: 1797897600; election window 2026-12-21 12:00–22:00 UTC; Term 1 from 2026-12-22 00:00 UTC to 2026-12-23 00:00 UTC. Observed through 2026-12-22 07:28 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: 2026-12-21 11:10:01 UTC; masterchain head 99753; operator wallet 9.994547442 TOS; pool balance 10009.999378392 TOS; free disk 3.3 TiB; available system memory 107 GiB; validator MemoryCurrent 2598404096 bytes; elections MemoryCurrent 8429568 bytes; NRestarts 0/0.

Stake acceptance (result and public receipt or coordinator reference): PASS — 10002.1788215 TOS confirmed by the local election service in the Elector for election 1797897600 before the upgrade and again at 14:06:35 UTC on 2026-12-21 after the upgrade.

Handover (result, key-block ID, active term and membership): PASS — coordinator confirmed that all 17 seats were elected with equal weight and entered Term 1 at 2026-12-22 00:00 UTC. Masterchain block production continued normally. Exact handover key-block ID was not provided in the coordinator's announcement.

Previous stake recovery (result and receipt, if due): NOT RUN: none due in the first term.

Read check (UTC, successes/20, median/p95, first and last heads): PASS — PRE 2026-12-21 23:55:00–23:55:19 UTC: 20/20, 0.8/1.0 ms, 210144 to 210189. POST 2026-12-22 00:05:00–00:05:19 UTC: 20/20, 0.8/1.1 ms, 211503 to 211544. No backward head movement.

Coordinated load window (if any, host observations before and after): NOT RUN: no coordinated load window observed by reporting time.

Incident or unresolved item: Coordinator-approved QUIC fix upgrade (PR #665, commit 59ee9e7ae46a555149181bd5edd7b6f3f1cb98c6) completed on 2026-12-21. Validator resumed at 14:02:50 UTC; elections resumed at 14:05:55 UTC. Custody and stake acceptance verified after the upgrade. Both services remain active with NRestarts 0/0. Cumulative block-download network failures observed: 4814; monitoring continues, with no current synchronization lag.

Clock (check-clock.py line and its UTC time): 2026-12-22 07:28:29 UTC — clock ok: ntpd with 1 selected source, offset +0.159 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes.

Additional observations:

- Masterchain head 255191, head age 1.874 seconds.
- Operator wallet balance 8.754040054 TOS.
- Staking pool balance 10010.984580486 TOS.
- Validator database size 22 GiB.
- Available system memory 106 GiB.
- UDP socket drops: 0 on both validator ports.
- No increase in UDP receive or send buffer error counters across the observed handover interval.
