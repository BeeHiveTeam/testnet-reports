Epoch and node name: epoch 9, ext-20 (term 3)

Public pool address: -1:7c3228a41cef5e4a5f8b3ac87ebf4ba880e89574a34d719848fa4a89a4ac6aed

Election ID and observed UTC interval: 1796688000; election December 7, 2026, 12:00–22:00 UTC; term 3 from December 8 00:00 UTC to December 9 00:00 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: PENDING. Immediate pre-election snapshot unavailable. December 7 post-election observation: approximately 529 GiB free disk and 49 GiB available memory.

Stake acceptance (result and public receipt or coordinator reference): PASS. December 7 around 16:25 UTC: local election service confirmed stake of 10002.1788215 TOS for election 1796688000.

Handover (result, key-block ID, active term and membership): PASS. Term 3 key block 330485, root hash avcWvxync/93Lppgrg2tPfWw5TYBeGvIZEQxsnqSrfY=, December 8 00:00:11 UTC, coordinator reference. Pool elected.

Previous stake recovery (result and receipt, if due): PASS. The Elector returned 10336.795526299 TOS on 2026-12-08 at 12:00:03 UTC, LT 592703000007, transaction hash /yrjcpozPipLqWrOVo/7G2w5NKaNHmDJK4F/hn613OQ=. Confirmed by the coordinator in PR #17.

Read check (UTC, successes/20, median/p95, first and last heads): NOT RUN. Retained formal 20-request benchmark for this term unavailable.

Coordinated load window (if any, host observations before and after): NOT RUN. No retained evidence of a scheduled performance window.

Incident or unresolved item: December 8 at 08:22:46 UTC, coordinator-approved UDP buffer adjustment to 33554432 bytes and one manual validator restart. Elections service remained active. Post-maintenance MC head 375693 and no new UDP buffer errors during observation.

A controlled CPU workload experiment showed no improvement in leader-slot performance; the coordinator excluded CPU workload as the cause.

Direct QUIC probes returned 12/200 and 10/200 replies. Coordinated short probes at 22:41:54, 22:43:12 and 22:44:29 UTC returned 9/30, 8/30 and 11/30 replies respectively.

Coordinator packet capture confirmed exactly 13 incoming handshake packets per new UDP flow before delivery stopped. The network-path issue was confirmed; the exact filtering location remains unresolved. Both services remained active during diagnostic probes, with zero automatic restarts.

Clock (check-clock.py line and its UTC time): Historical observation, 2026-12-08 around 08:23 UTC: clock ok: ntpd with 1 selected source, offset -2.370 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes. At report preparation, 2026-12-09 16:51:42 UTC: clock ok: ntpd with 1 selected source, offset +0.028 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes.
