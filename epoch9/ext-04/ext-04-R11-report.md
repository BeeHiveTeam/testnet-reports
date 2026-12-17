Epoch and node name: epoch 9, ext-04 (UTSA), term 11

Public pool address: -1:6a0203a0c5fed4b26dc1ee992f84cfb52e9b45b50836e27c015a51abebbc2ed0

Election ID and observed UTC interval: 1797379200; term 11 from 2026-12-16 00:00 UTC to 2026-12-17 00:00 UTC. Next election ID 1797465600, election window 2026-12-16 12:00–22:00 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: Dec 16 11:10:01 UTC, before the term-12 election: MC head 1586445, operator wallet 26.939687214 TOS, liquid pool balance 5058.110233233 TOS, 108 GiB available RAM, 3.3 TiB free disk and validator database 68 GiB. Dec 17 00:10:01 UTC: MC head 1672057, operator wallet 25.487877776 TOS, liquid pool balance 5672.964981502 TOS, 106 GiB available RAM, 3.3 TiB free disk and validator database 68 GiB. Swap usage increased from 1.0 MiB to 1.2 MiB. Both services were active, with NRestarts=0 for the validator and NRestarts=1 for elections, unchanged since the Dec 10 incident.

Stake acceptance (result and public receipt or coordinator reference): PASS. Term-11 stake acceptance was confirmed by the coordinator in PR #77: pool transaction LT 2059638000003, Elector confirmation LT 2059638000007, accepted stake 10002.1788215 TOS. Term-12 stake of 10002.1788215 TOS was observed in the Elector on 2026-12-16 at 12:01:47 UTC for election 1797465600.

Handover (result, key-block ID, active term and membership): PASS for term 11, with ext-04 membership in the 19-validator set (ConfigParam 34) confirmed by the coordinator in PR #77. Term-11 key block 1511201 at 2026-12-16 00:00:00 UTC, root hash N7OFZB3bGypv32s2JKAYiuRd7JrK5XEaUYcHRGg76vU=. The term-12 handover key block 1670762 at 2026-12-17 00:00:00 UTC was verified locally, with is_key_block=true, root hash f9n9QTi1fnkO1gAmIY1kJ5kmWueavbZpC0zsrQdXEP8= and file hash r2WE2G5lgSlUykhLclZEqSEe6u00twUV9zhp1QpMPgY=. Morning synchronization checks showed advancing MC heads of 1723707, 1723718 and 1723729, with block ages of 1.43, 0.43 and 1.43 seconds respectively. Term-12 active-set membership is PENDING coordinator verification.

Previous stake recovery (result and receipt, if due): Term-9 recovery PASS, confirmed in PR #77: 10626.437231126 TOS paid by the Elector to the pool on Dec 15 at 12:01:16 UTC, recovery request LT 2059537000003, recovery payment LT 2059537000007. The coordinator confirmed that the duplicate recovery request caused no second payment or loss. For term 10, the election service logged a recovery request for 10615.67561193 TOS on Dec 16 at 12:00:27 UTC. Subsequent stake acceptance and the increase in liquid pool balance from 5058.110233233 to 5672.964981502 TOS are consistent with recovery and re-staking. Exact term-10 recovery receipt is PENDING coordinator verification.

Read check (UTC, successes/20, median/p95, first and last heads): PASS. PRE: 2026-12-16 23:55:00–23:55:19 UTC, 20/20 successful reads, median 0.8 ms, p95 1.0 ms, MC head 1670202 -> 1670238. POST: 2026-12-17 00:05:00–00:05:19 UTC, 20/20 successful reads, median 0.7 ms, p95 1.0 ms, MC head 1671407 -> 1671446. No backward head movement. Both services were active during both measurements. UDP receive and send buffer error counters remained unchanged between the runs at 2500 and 7074911 respectively. All 360 RPC requests across the R3–R11 handover benchmarks succeeded.

Coordinated load window (if any, host observations before and after): NOT RUN; no coordinated load-window measurements recorded by this operator for this cycle.

Incident or unresolved item: No additional service restart events were detected during term 11 or the morning follow-up. Both services remain active with unchanged activation timestamps since Dec 10.

On Dec 16 at 12:01:07 UTC, the election service logged a validator key not found warning for election 1797465600. The stake was subsequently found in the Elector at 12:01:47 UTC, 40 seconds later. No manual intervention was required.

The official needrestart override remains installed, and both TOS services remain listed as requiring deferred restarts. Services will remain running in accordance with coordinator instructions.

UDP socket drop counters were zero on both ADNL and QUIC sockets at the morning check. Receive buffers remain at 33554432 bytes, with the QUIC send buffer also at 33554432 bytes. Host-wide UDP receive buffer errors remained unchanged at 2500. Send buffer errors increased from 7074855 at the Dec 16 morning follow-up to 7074932 at the Dec 17 morning follow-up, an increase of 77. Attribution to TOS remains unverified.

Operator wallet balance is 25.487877776 TOS. Hourly monitoring and automated daily RPC benchmarks continue. New staking and validator operation will continue until the coordinator issues the appropriate end-of-round instructions. Term-12 membership and the exact term-10 recovery receipt remain pending coordinator verification.

Clock (check-clock.py line and its UTC time): 2026-12-16T11:10:01Z — clock ok: ntpd with 1 selected source, offset -0.317 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes. Post-handover 2026-12-17T00:10:01Z — clock ok: ntpd with 1 selected source, offset +0.450 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes. Follow-up 2026-12-17T07:15:01Z — clock ok: ntpd with 1 selected source, offset +0.263 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes.
