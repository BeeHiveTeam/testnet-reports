Epoch and node name: epoch 9, ext-04 (UTSA), term 10

Public pool address: -1:6a0203a0c5fed4b26dc1ee992f84cfb52e9b45b50836e27c015a51abebbc2ed0

Election ID and observed UTC interval: 1797292800; term 10 from 2026-12-15 00:00 UTC to 2026-12-16 00:00 UTC. Next election ID 1797379200, election window 2026-12-15 12:00–22:00 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: Dec 15 11:10:01 UTC, before the term-11 election: MC head 1425664, operator wallet 28.39150827 TOS, liquid pool balance 4432.690100252 TOS, 108 GiB available RAM, 3.3 TiB free disk and validator database 64 GiB. Dec 16 00:10:01 UTC: MC head 1512391, operator wallet 26.939687214 TOS, liquid pool balance 5058.110233233 TOS, 108 GiB available RAM, 3.3 TiB free disk and validator database 65 GiB. Swap usage remained at 768 KiB. Both services were active, with NRestarts=0 for the validator and NRestarts=1 for elections, unchanged since the Dec 10 incident.

Stake acceptance (result and public receipt or coordinator reference): PASS. Term-10 stake acceptance was confirmed by the coordinator in PR #71: pool transaction LT 1847880000003, Elector confirmation LT 1847880000007, accepted stake 10002.1788215 TOS. Term-11 stake of 10002.1788215 TOS was observed in the Elector on 2026-12-15 at 12:02:27 UTC for election 1797379200.

Handover (result, key-block ID, active term and membership): PASS for term 10, with ext-04 membership in the 19-validator set confirmed by the coordinator in PR #71. Term-10 key block 1350587 at 2026-12-15 00:00:00 UTC, root hash bRvX1iTdza94nAJdvrjkrBWEt7i3zWcjYalqH5QFNbw=. The term-11 handover key block 1511201 at 2026-12-16 00:00:00 UTC was verified locally, with is_key_block=true, root hash N7OFZB3bGypv32s2JKAYiuRd7JrK5XEaUYcHRGg76vU= and file hash j0EKWzgRq+D/39+0viKtLYuBQ4wc1gPSGoYL50Id3AQ=. Morning live synchronization checks showed advancing MC heads of 1554056, 1554063 and 1554074, with block ages of 1.36, 1.37 and 1.37 seconds respectively. Term-11 active-set membership is PENDING coordinator verification.

Previous stake recovery (result and receipt, if due): Term-8 recovery PASS, confirmed in PR #71: 10618.028844432 TOS paid by the Elector to the pool on Dec 14 at 12:00:28 UTC, recovery request LT 1847779000003, recovery payment LT 1847779000007. For term 9, the election service logged recovery requests for 10626.241012126 TOS on Dec 15 at 12:00:27 and 12:01:07 UTC. Subsequent stake acceptance and the increase in liquid pool balance from 4432.690100252 to 5058.110233233 TOS are consistent with recovery and re-staking. Exact term-9 recovery receipt is PENDING coordinator verification.

Read check (UTC, successes/20, median/p95, first and last heads): PASS. PRE: 2026-12-15 23:55:00–23:55:19 UTC, 20/20 successful reads, median 0.8 ms, p95 1.3 ms, MC head 1510663 -> 1510698. POST: 2026-12-16 00:05:00–00:05:19 UTC, 20/20 successful reads, median 0.9 ms, p95 1.5 ms, MC head 1511791 -> 1511827. No backward head movement. Both services were active during both measurements. UDP receive and send buffer error counters remained unchanged between the runs at 2500 and 7074829 respectively. Including the supplementary R9 PRE evidence submitted in PR #71, all 320 RPC requests across the R3–R10 handover benchmarks succeeded.

Coordinated load window (if any, host observations before and after): NOT RUN; no coordinated load-window measurements recorded by this operator for this cycle.

Incident or unresolved item: On Dec 15, the hosting provider performed network maintenance, resulting in approximately 24 minutes of connectivity interruption. Local election-service logs recorded upstream_unavailable errors between 04:09:47 and 04:33:07 UTC. The validator recovered automatically without additional service restarts or manual intervention. The coordinator confirmed in PR #71 that ext-04 was not counted in the 04:00 UTC signature sample window and advised that no action was needed.

On Dec 15 at 12:01:47 UTC, the election service logged a validator key not found warning for election 1797379200. The stake was subsequently found in the Elector at 12:02:27 UTC, 40 seconds later. Two recovery request log entries were also observed before successful stake acceptance.

Both services remain active with unchanged activation timestamps since Dec 10. The official needrestart override remains installed, and deferred service restarts remain pending in accordance with coordinator instructions. No additional service restart events were detected.

UDP socket drop counters remain zero on both ADNL and QUIC sockets. Receive buffers remain at 33554432 bytes, with the QUIC send buffer also at 33554432 bytes. Host-wide UDP receive buffer errors remained unchanged at 2500. Send buffer errors increased from 7074798 at the Dec 15 morning follow-up to 7074855 at the Dec 16 morning follow-up, an increase of 57. Attribution to TOS remains unverified.

The operator wallet balance remains sufficient at 26.939687214 TOS. Hourly monitoring and automated daily RPC benchmarks continue. Term-11 membership and the exact term-9 recovery receipt remain pending coordinator verification.

Clock (check-clock.py line and its UTC time): 2026-12-15T11:10:01Z — clock ok: ntpd with 1 selected source, offset -0.292 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes. Post-handover 2026-12-16T00:10:01Z — clock ok: ntpd with 1 selected source, offset +0.414 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes. Follow-up 2026-12-16T06:14:38Z — clock ok: ntpd with 1 selected source, offset -0.020 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes.
