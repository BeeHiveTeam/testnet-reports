Epoch and node name: epoch 10, ext-04 (UTSA)

Public pool address: -1:627a431e919ead2cf2ffeff88135c5134e01267012b856a68490fec328eae60e

Election ID and observed UTC interval: 1797984000; election window 2026-12-22 12:00–22:00 UTC; Term 2 scheduled for 2026-12-23 00:00 UTC to 2026-12-24 00:00 UTC. Observed through 2026-12-23 07:15 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: 2026-12-22 11:10:01 UTC; masterchain head 275681; operator wallet 8.754040054 TOS; pool balance 10010.984580486 TOS; free disk 3.3 TiB; available system memory 106 GiB; validator MemoryCurrent 33431482368 bytes; elections MemoryCurrent 11096064 bytes; NRestarts 0/0.

Stake acceptance (result and public receipt or coordinator reference): PASS — 10002.1788215 TOS confirmed in the Elector for election 1797984000 by the local election service, including at 21:59:55 UTC on 2026-12-22 immediately before election closure.

Handover (result, key-block ID, active term and membership): PENDING — masterchain head continued advancing across the scheduled Term 2 handover at 2026-12-23 00:00 UTC. Both services remained active. Exact handover key-block ID and ext-04 membership await confirmation.

Previous stake recovery (result and receipt, if due): PENDING — Term 1 stake recovery has not yet been observed in the pool. Pool balance was 9.974863234 TOS at 07:15:29 UTC. The election task reports no active elections. Recovery will be checked again when Election 3 opens at 12:00 UTC.

Read check (UTC, successes/20, median/p95, first and last heads): PASS — PRE 2026-12-22 23:55:00–23:55:19 UTC: 20/20, 0.7/1.1 ms, 342143 to 342169. POST 2026-12-23 00:05:00–00:05:19 UTC: 20/20, 0.7/1.4 ms, 343094 to 343130. No backward head movement.

Coordinated load window (if any, host observations before and after): NOT RUN: no coordinated load window observed by reporting time.

Incident or unresolved item: No unplanned service restarts observed. Both services remain active since the coordinator-approved upgrade on December 21. Cumulative block-download network failures increased from 4840 to 4883 since the previous evening check. No current synchronization lag observed. Previous stake recovery remains pending.

Clock (check-clock.py line and its UTC time): 2026-12-23 07:15:29 UTC — clock ok: ntpd with 1 selected source, offset -0.364 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes.

Additional observations:

- Masterchain head: 386923.
- Masterchain head age: 2.120 seconds.
- Operator wallet balance: 7.506010669 TOS.
- Staking pool balance: 9.974863234 TOS.
- Validator database size: 55 GiB.
- Available system memory: 105 GiB.
- Free disk: 3.2 TiB.
- UDP socket drops: 0 on both validator ports.
- No increase in UDP receive or send buffer error counters across the observed handover interval.
