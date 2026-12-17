Epoch and node name: epoch 9, ext-18 (BeeHiveTeam), term 11.

Public pool address: -1:ba50a1e009009a8f7a39cad584463dc415df076180b4506db9537ab4b30b38e7

Election ID and observed UTC interval: 1797379200. Election window 2026-12-15 12:00–22:00 UTC. Term 11 ran from 2026-12-16 00:00 to 2026-12-17 00:00 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: 2026-12-15 11:59:30 UTC. Historical masterchain block 1431356 (archive lookup). No simultaneous local head sample was available. Estimated operator wallet balance 28.37 test TOS, reconstructed from the current balance and subsequent transactions and fees. Prometheus recorded 772.43 GiB free disk and 65.04 GiB available RAM. Neither service restarted during term 11.

Stake acceptance (result and public receipt or coordinator reference): PASS. On 2026-12-15 at 12:00:52 UTC our pool sent 10003.1788215 test TOS to the Elector (LT 2059477000003). The Elector acknowledged the stake in masterchain block 1431499. Pool receipt sNsQgumRlYhHWY1lydypnP1mYCqVhnddWgHJ3CaQc4s= (LT 2059477000007).

Handover (result, key-block ID, active term and membership): PASS. Term 11 began at masterchain key block (-1,8000000000000000,1511201) on 2026-12-16 at 00:00:00 UTC. Root hash N7OFZB3bGypv32s2JKAYiuRd7JrK5XEaUYcHRGg76vU=, file hash j0EKWzgRq+D/39+0viKtLYuBQ4wc1gPSGoYL50Id3AQ=. ConfigParam 32 at block 1680686 confirmed ext-18 in the outgoing term-11 set of 19 validators. ConfigParam 34 confirmed membership in the incoming term-12 set of 18.

Previous stake recovery (result and receipt, if due): PASS. On 2026-12-16 at 12:00:12 UTC the Elector returned 10615.87183093 test TOS to our pool for the term-10 stake. Masterchain block 1592099, pool receipt LbChvuzr8mnLuNNgs6TCKWXdT17QyCE9As6bDBuXcAw= (LT 2271555000009).

Read check (UTC, successes/20, median/p95, first and last heads): PASS. On 2026-12-16 at 00:47:35–00:47:54 UTC, 20/20 local getMasterchainInfo reads succeeded. Median 0.538 ms, p95 0.792 ms, first head 1516879, last head 1516917. This is the same term-11 sample noted in R10 as a post-handover check.

Coordinated load window (if any, host observations before and after): No coordinated term-11 load window for our seat was confirmed in the records available to us. The 20 reads above were a routine RPC check.

Incident or unresolved item: Retained logs show local finalize votes on both chains during the last hour of term 11. Both services remained active through the handover. No errors matched ERROR in the elections journal for the term.

Clock (check-clock.py line and its UTC time): 2026-12-16T00:47:34.824Z — clock ok: ntpd with 1 selected source, offset -0.291 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
