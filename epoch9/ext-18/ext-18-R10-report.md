Epoch and node name: epoch 9, ext-18 (BeeHiveTeam), term 10.

Public pool address: -1:ba50a1e009009a8f7a39cad584463dc415df076180b4506db9537ab4b30b38e7

Election ID and observed UTC interval: 1797292800. Election window 2026-12-14 12:00–22:00 UTC. Term 10 ran from 2026-12-15 00:00 to 2026-12-16 00:00 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: 2026-12-14 11:59:30 UTC. Historical masterchain block 1269934 (archive lookup). No simultaneous local head sample was available. Estimated operator wallet balance 29.82 test TOS, reconstructed from the current balance and subsequent outgoing transactions and fees. Prometheus recorded 774.43 GiB free disk and 76.48 GiB available RAM. Both services restarted during the approved Dec 14 maintenance after the election opened, as reported in R9. Neither service restarted during term 10.

Stake acceptance (result and public receipt or coordinator reference): PASS. On 2026-12-14 at 12:00:57 UTC our pool sent 10003.1788215 test TOS to the Elector (LT 1847853000003). The Elector acknowledged the stake in masterchain block 1270103. Pool receipt PiOAfedttgwq6KDnl+QAywvseELhATWoz5jxrG/d/to= (LT 1847853000007).

Handover (result, key-block ID, active term and membership): PASS. Term 10 began at masterchain key block (-1,8000000000000000,1350587) on 2026-12-15 at 00:00:00 UTC. Root hash bRvX1iTdza94nAJdvrjkrBWEt7i3zWcjYalqH5QFNbw=, file hash vETfRZvbYxdLqmu4ezupFtZzrzzoJZiXVzOldmlSrWM=. ConfigParam 32 at block 1516978 confirmed ext-18 in the outgoing term-10 set of 19 validators. ConfigParam 34 confirmed membership in the incoming term-11 set of 19.

Previous stake recovery (result and receipt, if due): PASS. On 2026-12-15 at 12:00:12 UTC the Elector returned 10626.437231126 test TOS to our pool for the term-9 stake. Masterchain block 1431436, pool receipt AfYinqCOO31EIRnS12ppye6AsDC0yCD/9BnjJXCsEjo= (LT 2059380000009).

Read check (UTC, successes/20, median/p95, first and last heads): MISSED during term 10. Post-handover check on 2026-12-16 at 00:47:35–00:47:54 UTC during term 11: 20/20 local getMasterchainInfo reads succeeded. Median 0.538 ms, p95 0.792 ms, first head 1516879, last head 1516917.

Coordinated load window (if any, host observations before and after): No confirmed term-10 load window for our seat in our records. The post-handover RPC probe was a routine read check.

Incident or unresolved item: Retained logs show local finalize votes on both chains during the last hour of term 10. Both services remained active through the handover. The in-term RPC and clock samples are missing.

Clock (check-clock.py line and its UTC time): Post-handover, 2026-12-16T00:47:34.824Z — clock ok: ntpd with 1 selected source, offset -0.291 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
