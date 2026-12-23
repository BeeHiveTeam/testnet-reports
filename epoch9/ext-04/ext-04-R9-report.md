Epoch and node name: epoch 9, ext-04 (UTSA), term 9

Public pool address: -1:6a0203a0c5fed4b26dc1ee992f84cfb52e9b45b50836e27c015a51abebbc2ed0

Election ID and observed UTC interval: 1797206400; term 9 from 2026-12-14 00:00 UTC to 2026-12-15 00:00 UTC. Next election ID 1797292800, election window 2026-12-14 12:00–22:00 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: Before the term-10 election, the operator wallet balance was 29.843322707 TOS and the liquid pool balance was 3815.678345143 TOS. The remaining pre-election snapshot fields were not retained in the submitted diagnostic output. Dec 15 00:10:01 UTC post-handover snapshot: MC head 1351820, operator wallet 28.39150827 TOS, liquid pool balance 4432.690100252 TOS, 109 GiB available RAM, 3.3 TiB free disk, validator database 66 GiB and swap usage 512 KiB. Both services were active, with NRestarts=0 for the validator and NRestarts=1 for elections, unchanged since the Dec 10 incident.

Stake acceptance (result and public receipt or coordinator reference): PASS by local observation. Term-9 stake of 10002.1788215 TOS was observed in the Elector on Dec 13 at 12:01:47 UTC for election 1797206400. Term-9 active-set membership was subsequently confirmed by the coordinator in PR #62. Term-10 stake of 10002.1788215 TOS was observed in the Elector on Dec 14 at 12:01:47 UTC for election 1797292800.

Handover (result, key-block ID, active term and membership): PASS for term 9, with ext-04 membership in the 19-validator set confirmed by the coordinator at MC block 1204670 in PR #62. Term-9 key block 1186555 at 2026-12-14 00:00:00 UTC, root hash MD/0OFpKsoogG1x1YGJS5CnCFe9uhOlpAj4XrHreGRs=. The term-10 handover key block 1350587 at 2026-12-15 00:00:00 UTC was verified locally, with is_key_block=true, root hash bRvX1iTdza94nAJdvrjkrBWEt7i3zWcjYalqH5QFNbw= and file hash vETfRZvbYxdLqmu4ezupFtZzrzzoJZiXVzOldmlSrWM=. Local MC head subsequently reached 1404898. Term-10 active-set membership is PENDING coordinator verification.

Previous stake recovery (result and receipt, if due): Term-7 recovery PASS, confirmed in PR #62: 10553.430158878 TOS paid by the Elector to the pool on Dec 13 at 12:00:28 UTC, recovery request LT 1636667000003, recovery payment LT 1636667000007. For term 8, the election service sent a recovery request for 10617.832625432 TOS on Dec 14 at 12:00:27 UTC. Subsequent stake acceptance and the increase in liquid pool balance from 3815.678345143 to 4432.690100252 TOS are consistent with recovery and re-staking. Exact term-8 recovery receipt is PENDING coordinator verification.

Read check (UTC, successes/20, median/p95, first and last heads): POST PASS: 2026-12-15 00:05:00–00:05:19 UTC, 20/20 successful reads, median 0.8 ms, p95 1.2 ms, MC head 1351202 -> 1351240, no backward head movement. The scheduled PRE benchmark was executed, but its complete latency, success count and head measurements were not retained in the retrieved diagnostic output. The host-wide UDP counters were unchanged between the PRE and POST snapshots, with 2500 receive buffer errors and 7074711 send buffer errors. All 260 RPC requests with available results across the R3–R9 benchmarks succeeded.

Coordinated load window (if any, host observations before and after): No coordinated load-window measurements recorded by this operator for this cycle.

Incident or unresolved item: No additional service restarts were detected during term 9. Both services remain active with unchanged activation timestamps since Dec 10. The official needrestart override remains installed, and deferred service restarts remain pending in accordance with the coordinator's instructions in PR #51 and PR #62.

Post-cycle incident on Dec 15: the hosting provider performed network maintenance, resulting in an approximately 24-minute connectivity interruption, as reported by the operator. Local election-service logs recorded upstream_unavailable errors between 04:09:47 and 04:33:07 UTC. The validator and elections services remained active, with no additional service restarts detected.

Hourly MC observations showed automatic catch-up following the interruption: head 1374653 at 04:10 UTC, 1385538 at 05:10 UTC and 1399102 at 07:10 UTC. Subsequent local RPC checks showed advancing heads of 1404879, 1404890 and 1404898, with block ages of 1.10, 1.11 and 1.11 seconds respectively. No manual restart or configuration change was required.

UDP socket drop counters were zero on both ADNL and QUIC sockets. Receive buffers remained at 33554432 bytes, with the QUIC send buffer also at 33554432 bytes. Host-wide UDP receive buffer errors remained unchanged at 2500. Send buffer errors increased from 7074686 at the Dec 14 follow-up to 7074798 at the Dec 15 follow-up, an increase of 112. Attribution to TOS remains unverified.

The operator wallet balance remains sufficient at 28.39150827 TOS. The signing and block-production impact of the network interruption remains pending coordinator verification and will be followed up in R10. Hourly monitoring and automated RPC benchmarks continue.

Clock (check-clock.py line and its UTC time): 2026-12-15T00:10:01Z — clock ok: ntpd with 1 selected source, offset -0.226 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes. Post-incident follow-up 2026-12-15T07:57:11Z — clock ok: ntpd with 1 selected source, offset +0.237 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes.
