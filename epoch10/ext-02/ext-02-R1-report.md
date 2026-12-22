Epoch and node name: epoch 10, ext-02
Public pool address: -1:aad54a7562ce2aa1556792b430480ba0698b141b854773793624536d0962ec15
Election ID and observed UTC interval: election_id=1797897600; window observed 2026-12-21 12:00 to 22:00 UTC; term starts 2026-12-22 00:00 UTC
Pre-election head, wallet balance, free disk, memory and restarts: NOT RUN: not captured before the window opened (12:00 UTC Dec 21). Late reading, 2026-12-22 00:55 UTC: head seqno 217364, free disk 393G, MemoryCurrent 9191370752 B, NRestarts 0; operator wallet 8.7528 TOS (explorer, about 01:02 UTC)
Stake acceptance: PASS: journal "stake found in elector: stake=10002.1788215 TOS ... election_id=1797897600", first seen 2026-12-21 13:10:58 UTC, last 21:59:38 UTC; coordinator confirmation PENDING
Handover: PENDING: waiting for the coordinator's confirmation or key block for the term that started 2026-12-22 00:00 UTC
Previous stake recovery: NOT RUN: none due (first term)
Read check: PASS: 2026-12-22 01:10 UTC, 20/20 reads of getMasterchainInfo on the local node, median 1 ms, p95 1 ms, head seqno 218995 to 219028 (advancing); self-measured script against the node's loopback JSON-RPC
Coordinated load window: NOT RUN: no window announced this term
Incident or unresolved item: stake not seen in the Elector until 13:10:58 UTC although the window opened at 12:00 UTC (106 "stake not found / send stake" retry ticks before that); operator wallet fell 1.24 TOS, consistent with one stake order; cause not determined
Clock: clock ok: ntpd with 1 selected source, offset +0.012 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes (2026-12-22 00:55 UTC)
