Epoch and node name: epoch 10, ext-02
Public pool address: -1:aad54a7562ce2aa1556792b430480ba0698b141b854773793624536d0962ec15
Election ID and observed UTC interval: election_id=1797984000; window observed 2026-12-22 12:00 to 22:00 UTC; term starts 2026-12-23 00:00 UTC
Pre-election head, wallet balance, free disk, memory and restarts: NOT RUN: not captured before the window opened (12:00 UTC Dec 22). Late reading 2026-12-23 14:24 UTC: head seqno 430987; pool balance 686.8667 TOS (explorer, about 14:23 UTC); operator wallet 6.053 TOS (explorer, about 14:28 UTC); free disk, memory and restarts not captured
Stake acceptance: PASS: journal "stake found in elector: stake=10002.1788215 TOS ... election_id=1797984000", first seen 2026-12-22 12:00:58 UTC, last 21:59:38 UTC; coordinator confirmation PENDING
Handover: PENDING: waiting for the coordinator's confirmation for the term that started 2026-12-23 00:00 UTC
Previous stake recovery: PASS: journal "send recover stake: amount=10677.712748004 TOS" at 2026-12-23 12:00:18 UTC; the pool then funded the new stake order (10003.18 TOS at 12:00:58 UTC) and its balance was 686.8667 TOS at about 14:23 UTC
Read check: PASS: 2026-12-23 14:24 UTC, 20/20 reads of getMasterchainInfo on the local node, median 1 ms, p95 22 ms, head seqno 430952 to 430987 (advancing); self-measured script against the node's loopback JSON-RPC
Coordinated load window: NOT RUN: no window announced this term
Incident or unresolved item: none. One WARN "validator key not found: election_id=1797984000" at 2026-12-22 12:00:18 UTC, the first tick of the window; the stake was found in the Elector at 12:00:58 UTC; no other WARN or ERROR in the window
Clock: clock ok: ntpd with 1 selected source, offset +0.046 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes (2026-12-23 about 14:28 UTC)
