Epoch and node name: epoch 9, ext-08 (NLZ), term 3

Public pool address: -1:e9c210dbf288f9c7d5c0648f69596b5aeaff6f40f064e8fa67a2c684bc370465

Election ID and observed UTC interval: 1796688000; Dec 7, 12:00–22:00 UTC. Term 3: Dec 8 00:00 to Dec 9 00:00 UTC. Next election: 1796774400, Dec 8 12:00–22:00 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: Pre-election snapshot not retained in the available evidence. Dec 8 20:07:53 UTC: MC head 430641, wallet 4.602911234 TOS (20:08 UTC), 326 GiB free disk, 56 GiB available RAM, database 50 GiB. Both services active, NRestarts=0, head lag 0 s.

Stake acceptance (result and public receipt or coordinator reference): PASS. Term-3 stake confirmed by the coordinator in PR #9 (Dec 7 12:01:20 UTC, LT 433024000007). Term-4 stake of 10002.1788215 TOS confirmed locally in the Elector on Dec 8 at 12:07:20 UTC, election 1796774400.

Handover (result, key-block ID, active term and membership): PASS for term 3; key block 330485, membership confirmed in PR #9. Term-4 local participation observed on Dec 9 at 07:23 UTC, with notarize and finalize votes on both chains in catchain 1495. Term-4 key block 451606, root hash Kk8gRMiGBrHeKCOKHYGUurjNeX+qQvszNJH1YsTU6S4=, verified by local console on Dec 9 at 07:33:30 UTC (node time) (MC head 502655, lag 1 s). Coordinator membership verification: PENDING.

Previous stake recovery (result and receipt, if due): PENDING term-2 receipt. Dec 8 20:08 UTC: frozen and election stakes 10002.1788215 TOS each, liquid pool balance 696.52444945 TOS, total 20700.88209245 TOS, consistent with recovery and re-staking. Local getTransactions returned a timeout. Term-1 recovery was already confirmed in PR #9.

Read check (UTC, successes/20, median/p95, first and last heads): PASS baseline, Dec 8 20:10:48 UTC, 20/20, median 0.93 ms, p95 1.16 ms, heads 430886 -> 430911, no backward movement. PRE Dec 8 23:55:00 UTC: PASS, 20/20, median 0.99 ms, p95 4.19 ms, heads 451187 -> 451207. POST Dec 9 00:05:00 UTC: PASS, 20/20, median 0.98 ms, p95 2.30 ms, heads 452231 -> 452273. No backward movement in either run; both services active at both checkpoints.

Coordinated load window (if any, host observations before and after): NOT RUN; no coordinated load-test results recorded for this term.

Incident or unresolved item: ELECTION_FEE_RUNWAY_LOW on Dec 8, wallet 4.602911234 TOS (threshold 5.2 TOS). Post-cycle balance on Dec 9 approximately 07:16 UTC: 8.09346401 TOS, above threshold. Funding transaction not verified. Dec 8 UDP sample: RcvbufErrors +0/min, SndbufErrors +0/min, QUIC drops 0, rb/tb 33554432. No service restart observed during the reported term. Term-2 recovery receipt remains pending.

Clock (check-clock.py line and its UTC time): 2026-12-08T20:07:53Z: clock ok: ntpd with 1 selected source, offset -0.062 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes. PRE/POST handover checkpoints (Dec 8 23:55 and Dec 9 00:05 UTC): clock ok: ntpd with 1 selected source, offset +0.045 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes at both checks.
