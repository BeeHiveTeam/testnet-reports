Epoch and node name: epoch 9, ext-04 (UTSA), term 12

Public pool address: -1:6a0203a0c5fed4b26dc1ee992f84cfb52e9b45b50836e27c015a51abebbc2ed0

Election ID and observed UTC interval: 1797465600; term 12 from 2026-12-17 00:00 UTC to 2026-12-18 00:00 UTC. Next election ID 1797552000, election window 2026-12-17 12:00–22:00 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: Dec 17 11:10:01 UTC, before the term-13 election: MC head 1752209, operator wallet 25.487877776 TOS, liquid pool balance 5672.964981502 TOS, 106 GiB available RAM, 3.3 TiB free disk and validator database 68 GiB. Dec 18 00:10:01 UTC: MC head 1843544, operator wallet 24.036062664 TOS, liquid pool balance 6282.244946217 TOS, 105 GiB available RAM and 3.3 TiB free disk. Swap usage remained at 1.2 MiB. Both services were active throughout these snapshots, with NRestarts=0 for the validator and NRestarts=1 for elections.

Stake acceptance (result and public receipt or coordinator reference): PASS. Term-12 stake was confirmed by the coordinator in PR #87, transaction LT 2271720000003 on Dec 16 at 12:01:20 UTC. The accepted stake of 10002.1788215 TOS was observed locally in the Elector. For term 13, a stake of 10002.1788215 TOS was found in the Elector on Dec 17 at 12:01:47 UTC for election 1797552000.

Handover (result, key-block ID, active term and membership): PASS. Term-12 membership in the 18-validator set was confirmed by the coordinator in PR #87. Key block 1670762 at 2026-12-17 00:00:00 UTC, root hash f9n9QTi1fnkO1gAmIY1kJ5kmWueavbZpC0zsrQdXEP8= and file hash r2WE2G5lgSlUykhLclZEqSEe6u00twUV9zhp1QpMPgY=. The term-13 handover was verified locally at key block 1842341 on 2026-12-18 at 00:00:00 UTC, with is_key_block=true, root hash qa2TvtSMJ5NvuyaR8OtqIzeXHQQRIFWwUCOkJmVz9yk= and file hash 2xLMpi3WrD6n3MKGunIW7IMSBRWbz/verD8xUZ06hzQ=. The coordinator's election-13 announcement confirmed ext-04 membership in the final 18-validator set. Morning synchronization checks showed advancing MC heads of 1893243, 1893251 and 1893263, with block ages of 1.17, 1.18 and 1.18 seconds respectively.

Previous stake recovery (result and receipt, if due): Term-10 recovery PASS, confirmed by the coordinator in PR #87: 10615.871830930 TOS returned on Dec 16 at 12:00:28 UTC, recovery request LT 2271593000003 and payment LT 2271593000007. For term 11, the election service logged a recovery request for 10610.100835939 TOS on Dec 17 at 12:00:27 UTC. The liquid pool balance subsequently reached 16282.24572312 TOS before the next stake submission and settled at 6282.244946217 TOS after re-staking. These observations are consistent with successful recovery. The exact term-11 recovery receipt and payment amount are PENDING coordinator verification.

Read check (UTC, successes/20, median/p95, first and last heads): PASS. PRE: 2026-12-17 23:55:00–23:55:19 UTC, 20/20 successful reads, median 0.9 ms, p95 2.7 ms, MC head 1841756 -> 1841793. POST: 2026-12-18 00:05:00–00:05:19 UTC, 20/20 successful reads, median 0.9 ms, p95 1.2 ms, MC head 1842938 -> 1842974. No backward head movement. Both services were active during both measurements. UDP receive buffer errors remained unchanged at 2500, while send buffer errors increased by one, from 7074974 to 7074975. All 400 RPC requests across the R3–R12 handover benchmarks succeeded.

Coordinated load window (if any, host observations before and after): NOT RUN; no coordinated load-window measurements recorded by this operator for this cycle.

Incident or unresolved item: No unexpected service restarts were observed during term 12. The validator has remained continuously active since Dec 10 at 06:21:17 UTC.

On Dec 17 at 12:01:07 UTC, the election service logged a validator key not found warning for election 1797552000. The stake was subsequently found in the Elector at 12:01:47 UTC, 40 seconds later. No manual intervention was required.

Both UDP sockets showed zero receive and send queues and zero socket drops during the morning follow-up. Host-wide UDP receive buffer errors remained unchanged at 2500. Send buffer errors increased from 7074932 at the previous morning check to 7075011, an increase of 79. Attribution to TOS remains unverified.

Following the coordinator's Epoch 9 wrap-up instructions, new staking was disabled for ext-04 on Dec 18 at 07:18:59 UTC. Only the elections service was intentionally restarted. The configuration subsequently showed Enable=no and Status=participating. The restarted service logged no active elections, with no vault reopening errors observed. The validator remained uninterrupted.

Both services remain running for final validation duties and automatic stake recovery. Confirmation of exclusion from election 14 and the remaining stake recoveries will be included in the final report.

Clock (check-clock.py line and its UTC time): 2026-12-17T11:10:01Z — clock ok: ntpd with 1 selected source, offset -0.280 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes. Post-handover 2026-12-18T00:10:01Z — clock ok: ntpd with 1 selected source, offset +0.358 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes. Follow-up 2026-12-18T07:10:02Z — clock ok: ntpd with 1 selected source, offset -0.194 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes.
