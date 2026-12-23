Epoch and node name: epoch 9, ext-18 (BeeHiveTeam), term 13.

Public pool address: -1:ba50a1e009009a8f7a39cad584463dc415df076180b4506db9537ab4b30b38e7

Election ID and observed UTC interval: 1797552000. Election window 2026-12-17 12:00–22:00 UTC. Term 13 ran from 2026-12-18 00:00 to 2026-12-19 00:00 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: 2026-12-17 11:59:30 UTC. Historical masterchain block 1758165 (archive lookup). No simultaneous local head sample was available. Estimated operator wallet balance 25.48 test TOS, reconstructed from the current balance and subsequent transactions and fees. Prometheus recorded 768.79 GiB free disk and 76.37 GiB available RAM. We restarted only the elections service after election 13 closed, at 22:05 UTC on Dec 17. Neither service restarted during term 13.

Stake acceptance (result and public receipt or coordinator reference): PASS. On 2026-12-17 at 12:00:52 UTC our pool sent 10003.1788215 test TOS to the Elector (LT 2484482000003). The Elector acknowledged the stake in masterchain block 1758324. Pool receipt ytYrqfulVIRT37vfpX35F6/qmAG7K2gqNEBzj0/TS1o= (LT 2484482000007).

Handover (result, key-block ID, active term and membership): PASS. Term 13 began at masterchain key block (-1,8000000000000000,1842341) on 2026-12-18 at 00:00:00 UTC. Root hash qa2TvtSMJ5NvuyaR8OtqIzeXHQQRIFWwUCOkJmVz9yk=, file hash 2xLMpi3WrD6n3MKGunIW7IMSBRWbz/verD8xUZ06hzQ=. At block 2020804, ConfigParam 32 confirmed ext-18 in the outgoing term-13 set of 18 validators. ConfigParam 34 confirmed that ext-18 was absent from the incoming term-14 set as planned.

Previous stake recovery (result and receipt, if due): PASS. On 2026-12-18 at 12:00:21 UTC the Elector returned 10670.437499574 test TOS to our pool for the term-12 stake. Masterchain block 1925179, pool receipt +11s3kBIqctiOBOUtjBZMBm6VeF7F4T4csnWuPfBXqk= (LT 2695976000007).

Read check (UTC, successes/20, median/p95, first and last heads): PASS. On 2026-12-18 at 03:17:50–03:18:09 UTC, 20/20 local getMasterchainInfo reads succeeded. Median 0.661 ms, p95 11.439 ms, first head 1866009, last head 1866046.

Coordinated load window (if any, host observations before and after): No coordinated term-13 load window for our seat was confirmed in the records available to us. The 20 reads above were a routine RPC check.

Incident or unresolved item: We disabled new stakes at 22:05 UTC on Dec 17 as instructed. At 12:05 UTC on Dec 18 we verified excluded=true during election 14. Local logs show finalize votes on both chains during the last hour of term 13. As of 2026-12-19 01:34 UTC, the term-13 stake recovery was still pending, expected around 12:00 UTC. Both services remain active pending recovery and the coordinator's clearance.

Clock (check-clock.py line and its UTC time): 2026-12-18T03:17:50.173Z — clock ok: ntpd with 1 selected source, offset +0.030 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
