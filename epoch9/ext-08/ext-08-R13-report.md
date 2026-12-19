Epoch and node name: epoch 9, ext-08 (NLZ), term 13.
Public pool address: -1:e9c210dbf288f9c7d5c0648f69596b5aeaff6f40f064e8fa67a2c684bc370465
Election ID and observed UTC interval: 1797552000, Dec 17 12:00–22:00 UTC. Final term: Dec 18 00:00 to Dec 19 00:00 UTC.
Pre-election head, wallet balance, free disk, memory and restarts: Dec 18 11:52 UTC: head 1924215, wallet 24.036176893 TOS, pool 6282.245089398 TOS, free disk 313 GiB, available RAM 56 GiB, DB 64 GiB. Both services active.
Stake acceptance (result and public receipt or coordinator reference): PASS. Term-13 stake confirmed in PR #100, LT 2484474000003. Election 14 skipped as instructed, excluded=true.
Handover (result, key-block ID, active term and membership): PASS. Term-13 membership and key block 1842341 confirmed in PR #100. Both chains signed before the final handover. Term-14 key block observed: 2009037, root hash 6635CF788E059AB39640632EA4FE64DB01EB6487EADBDD166494B30BC21448B0.
Previous stake recovery (result and receipt, if due): Term-11 recovery confirmed in PR #100. Term-12 recovery observed: pool balance increased to 16952.666269890 TOS, last pool transaction LT 2695999000007. Receipt verification PENDING. Final term-13 recovery not yet due at reporting time.
Read check (UTC, successes/20, median/p95, first and last heads): PASS. PRE Dec 18 23:52: 20/20, 1.03/1.96 ms, heads 2008055 -> 2008094. POST Dec 19 00:08: 20/20, 0.89/1.12 ms, heads 2009825 -> 2009864. No backward movement.
Coordinated load window (if any, host observations before and after): NOT RUN; none scheduled.
Incident or unresolved item: No unplanned restarts. PRE/POST handshake timeouts: 2577/2464; stream size limit errors: 8980/9010 in retained logs. UDP buffer error counters unchanged across handover; QUIC socket drops 0. Both services remain running pending final stake recovery and coordinator release.
Clock (check-clock.py line and its UTC time): 2026-12-18T11:52:01Z — clock ok: ntpd with 1 selected source, offset -0.018 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes. PRE/POST: +0.036/+0.036 ms.
