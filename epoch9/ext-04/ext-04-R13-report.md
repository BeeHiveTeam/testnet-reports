Epoch and node name: epoch 9, ext-04 (UTSA), term 13

Public pool address: -1:6a0203a0c5fed4b26dc1ee992f84cfb52e9b45b50836e27c015a51abebbc2ed0

Election ID and observed UTC interval: 1797552000; term 13 from 2026-12-18 00:00 UTC to 2026-12-19 00:00 UTC. Election 14 was observed on Dec 18 from 12:00 to 22:00 UTC, with new staking disabled for ext-04.

Pre-election head, wallet balance, free disk, memory and restarts: Dec 18 11:10:01 UTC, before election 14: MC head 1919358, operator wallet 24.036062664 TOS, liquid pool balance 6282.244946217 TOS, 105 GiB available RAM, 3.3 TiB free disk and validator database 70 GiB. Dec 19 00:10:01 UTC: MC head 2010093, operator wallet 23.821179212 TOS, liquid pool balance 16952.666132110 TOS, 105 GiB available RAM, 3.3 TiB free disk and validator database 67 GiB. Both services were active, with NRestarts=0 for both services following the planned elections service restart on Dec 18.

Stake acceptance (result and public receipt or coordinator reference): PASS. Term-13 stake of 10002.1788215 TOS confirmed by the coordinator in PR #98. Pool transaction LT 2484554000003 on Dec 17 at 12:01:25 UTC, Elector confirmation LT 2484554000007. New staking was intentionally disabled for election 14 according to the coordinator's wrap-up instructions. The election service logged excluded=true throughout the observed election window.

Handover (result, key-block ID, active term and membership): PASS. Term-13 membership in the final 18-validator external testing set was confirmed by the coordinator in PR #98. Key block 1842341 on 2026-12-18 at 00:00:00 UTC, root hash qa2TvtSMJ5NvuyaR8OtqIzeXHQQRIFWwUCOkJmVz9yk= and file hash 2xLMpi3WrD6n3MKGunIW7IMSBRWbz/verD8xUZ06hzQ=. The term-14 handover was verified locally at key block 2009037 on 2026-12-19 at 00:00:00 UTC, with is_key_block=true, root hash ZjXPeI4FmrOWQGMupP5k2wHrZIfq290WZJSzC8IUSLA= and file hash xgaogFNIqJJWBgTIuktKo2OBvu7BYZz8RsLoioQZh64=. UTSA completed its scheduled term-13 validation duties and did not submit a new stake for term 14. The morning synchronization check showed advancing MC heads of 2040112, 2040120 and 2040132, with block ages of 1.66 seconds.

Previous stake recovery (result and receipt, if due): Term-11 recovery PASS, confirmed by the coordinator in PR #98: 10610.297054939 TOS returned on Dec 17 at 12:00:30 UTC, request LT 2484426000003 and payment LT 2484426000007. For term 12, the election service logged a recovery request of 10670.241280574 TOS on Dec 18 at 12:00:19 UTC. The liquid pool balance increased from 6282.244946217 TOS to 16952.666132110 TOS. By 12:00:59 UTC the service reported recover_amount=0 TOS. These observations are consistent with successful recovery. The exact term-12 recovery payment and receipt are PENDING coordinator verification. Final term-13 recovery is PENDING, expected on Dec 19 around 12:00 UTC.

Read check (UTC, successes/20, median/p95, first and last heads): PASS. PRE: 2026-12-18 23:55:00–23:55:19 UTC, 20/20 successful reads, median 0.9 ms, p95 1.0 ms, MC head 2008426 -> 2008465. POST: 2026-12-19 00:05:00–00:05:19 UTC, 20/20 successful reads, median 0.9 ms, p95 1.2 ms, MC head 2009433 -> 2009473. No backward head movement. Both services were active during both measurements. UDP receive buffer errors remained unchanged at 2500, while send buffer errors increased by one, from 7075080 to 7075081. All 440 RPC requests across the R3–R13 handover benchmarks succeeded.

Coordinated load window (if any, host observations before and after): NOT RUN; no coordinated load-window measurements recorded by this operator for this cycle.

Incident or unresolved item: No unexpected service restarts were observed during the final cycle. The validator has remained continuously active since Dec 10 at 06:21:17 UTC. The elections service has remained active since its planned restart on Dec 18 at 07:18:59 UTC.

New staking was disabled successfully. The election service reported excluded=true at the opening of election 14 and continued reporting the same status until the election closed. On Dec 19 the configuration showed Enable=no and Status=idle.

No warning-level messages were observed in either service after the planned elections restart. Both UDP sockets showed zero receive and send queues and zero socket drops during the morning follow-up. Host-wide receive buffer errors remained unchanged at 2500. Send buffer errors increased from 7075011 at the previous morning check to 7075082, an increase of 71. Attribution to TOS remains unverified.

Both services remain running for final stake recovery. Host retirement is pending the coordinator's individual approval. No withdrawal or destructive operation has been performed.

Clock (check-clock.py line and its UTC time): 2026-12-18T11:10:01Z — clock ok: ntpd with 1 selected source, offset +0.086 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes. Post-handover 2026-12-19T00:10:01Z — clock ok: ntpd with 1 selected source, offset +0.730 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes. Final morning check 2026-12-19T04:16:42Z — clock ok: ntpd with 1 selected source, offset -0.287 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes.
