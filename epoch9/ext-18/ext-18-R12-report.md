Epoch and node name: epoch 9, ext-18 (BeeHiveTeam), term 12.

Public pool address: -1:ba50a1e009009a8f7a39cad584463dc415df076180b4506db9537ab4b30b38e7

Election ID and observed UTC interval: 1797465600. Election window 2026-12-16 12:00–22:00 UTC. Term 12 ran from 2026-12-17 00:00 to 2026-12-18 00:00 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: 2026-12-16 11:59:30 UTC. Historical masterchain block 1592020 (archive lookup). No simultaneous local head sample was available. Estimated operator wallet balance 26.92 test TOS, reconstructed from the current balance and subsequent transactions and fees. Prometheus recorded 769.87 GiB free disk and 79.11 GiB available RAM. We restarted only the elections service at 22:05 UTC on Dec 17 as instructed. The validator ran without a restart throughout term 12.

Stake acceptance (result and public receipt or coordinator reference): PASS. On 2026-12-16 at 12:00:53 UTC our pool sent 10003.1788215 test TOS to the Elector (LT 2271656000003). The Elector acknowledged the stake in masterchain block 1592179. Pool receipt obR99jwH51kUdO42rb/o4UmBM9Z8aAgLQ0dqZNTNAzg= (LT 2271656000009).

Handover (result, key-block ID, active term and membership): PASS. Term 12 began at masterchain key block (-1,8000000000000000,1670762) on 2026-12-17 at 00:00:00 UTC. Root hash f9n9QTi1fnkO1gAmIY1kJ5kmWueavbZpC0zsrQdXEP8=, file hash r2WE2G5lgSlUykhLclZEqSEe6u00twUV9zhp1QpMPgY=. At block 1865965, ConfigParam 32 confirmed ext-18 in the outgoing term-12 set of 18 validators. ConfigParam 34 confirmed membership in the incoming term-13 set of 18.

Previous stake recovery (result and receipt, if due): PASS. On 2026-12-17 at 12:00:12 UTC the Elector returned 10610.297054939 test TOS to our pool for the term-11 stake. Masterchain block 1758246, pool receipt 88wSrKAY0aOaigDZns1In/Bo9YjLR202Fg/KgBvgKQQ= (LT 2484382000009).

Read check (UTC, successes/20, median/p95, first and last heads): PASS. On 2026-12-17 at 01:16:04–01:16:23 UTC, 20/20 local getMasterchainInfo reads succeeded. Median 0.535 ms, p95 1.016 ms, first head 1680523, last head 1680567.

Coordinated load window (if any, host observations before and after): No coordinated term-12 load window for our seat was confirmed in the records available to us. The 20 reads above were a routine RPC check.

Incident or unresolved item: After election 13 closed, we disabled new stakes for ext-18 at 22:05 UTC on Dec 17 per the coordinator's wrap-up instructions. The elections service reopened the wallet and nominator pool and logged "no active elections" after the restart. We saw no vault errors. Local logs show finalize votes on both chains during the last hour of term 12. Both services remain running for the remaining duties and stake recoveries. The excluded=true check is pending the opening of election 14.

Clock (check-clock.py line and its UTC time): 2026-12-17T01:16:04.397Z — clock ok: ntpd with 1 selected source, offset -0.263 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
