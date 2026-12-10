Epoch and node name: epoch 9, ext-20 (term 2)

Public pool address: -1:7c3228a41cef5e4a5f8b3ac87ebf4ba880e89574a34d719848fa4a89a4ac6aed

Election ID and observed UTC interval: 1796601600; election December 6, 2026, 12:00–22:00 UTC; term 2 from December 7 00:00 UTC to December 8 00:00 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: PENDING. Immediate pre-election snapshot unavailable. Retained post-election observation on December 6 around 17:29 UTC: approximately 546 GiB free disk.

Stake acceptance (result and public receipt or coordinator reference): PASS. December 6 around 17:29 UTC: local election service confirmed stake of 10002.1788215 TOS for election 1796601600.

Handover (result, key-block ID, active term and membership): PASS. Term 2 key block 270828, root hash cxayge0QNAf+5ODggQjmMqtVEmSi1xt85RIcmFqiE+0=, December 7 00:00:01 UTC, coordinator reference. Pool elected.

Previous stake recovery (result and receipt, if due): PASS. The Elector returned 10352.788203896 TOS on 2026-12-07 at 12:00:13 UTC, LT 432908000007, transaction hash c2S7ll2sab4rzlVNHCRWAZ+YGnJCxDvAB0UbwuJpqVE=. Confirmed by the coordinator in PR #17.

Read check (UTC, successes/20, median/p95, first and last heads): NOT RUN. Retained formal 20-request benchmark for this term unavailable.

Coordinated load window (if any, host observations before and after): NOT RUN. No retained evidence of a scheduled performance window.

Incident or unresolved item: Intermittent QUIC connectivity and missed leader slots investigated with the coordinator. December 7 local UDP diagnostic showed no new receive or send buffer errors during the observation window, zero QUIC socket drops, MC heads 315267 -> 315310, approximately 529 GiB free disk and 49 GiB available memory. Coordinator requested higher UDP buffer limits and approved maintenance for the following term.

Clock (check-clock.py line and its UTC time): Historical observation, 2026-12-07 around 16:25 UTC: clock ok: ntpd with 1 selected source, offset +5.356 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes. At report preparation, 2026-12-09 16:51:42 UTC: clock ok: ntpd with 1 selected source, offset +0.028 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes.
