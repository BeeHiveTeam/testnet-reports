Epoch and node name: epoch 9, ext-18 (BeeHiveTeam), term 7.

Public pool address: -1:ba50a1e009009a8f7a39cad584463dc415df076180b4506db9537ab4b30b38e7

Election ID and observed UTC interval: 1797033600. Election window 2026-12-11 12:00–22:00 UTC. Term 7 ran from 2026-12-12 00:00 to 2026-12-13 00:00 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: 2026-12-11 11:59:30 UTC. Historical masterchain block 822657 (archive lookup). No simultaneous local head sample was recorded. Operator wallet 34.198581695 test TOS, reconstructed from wallet transactions. Prometheus recorded 777.41 GiB free disk and 73.99 GiB available RAM. Both services had been running since Dec 9, with zero restarts during term 7.

Stake acceptance (result and public receipt or coordinator reference): PASS. The Elector acknowledged our stake on 2026-12-11 at 12:01:10 UTC in masterchain block 822817. Pool receipt wydRGC/y5PLju5Ofrow9fomU+S0JH5AkQhyzQm+rTgQ= (LT 1219099000007, opcode 0xf374484c).

Handover (result, key-block ID, active term and membership): PASS. Term 7 began at masterchain key block (-1,8000000000000000,890409) on 2026-12-12 at 00:00:00 UTC. Root hash Qn8S8j6U22xU5R8x1Pjc5KErXzEvoc1hElLzYQl1nWs=, file hash LbaTzeltC7bubmvOnJRhU7z4wawV/s7YzbMY2ZVo6OY=. ConfigParam 34 at block 978599 confirmed ext-18 was one of 20 active validators.

Previous stake recovery (result and receipt, if due): PASS. The Elector returned 10582.498937869 test TOS to our pool on 2026-12-12 at 12:00:30 UTC. Masterchain block 960805, pool receipt d9kXwczaxdPs0jJ9db52qJD8N/yVosmGrkJLU5Zz15Y= (LT 1427521000007, opcode 0xf96f7324).

Read check (UTC, successes/20, median/p95, first and last heads): PASS. 2026-12-12 15:16:45–15:17:04 UTC, 20/20 local getMasterchainInfo reads, median 0.50 ms, p95 0.77 ms, first head 978574, last head 978603. Separate post-handover check on 2026-12-13 01:03:25–01:03:44 UTC (term 8), 20/20 reads, median 0.49 ms, p95 0.63 ms, first head 1035600, last head 1035643.

Coordinated load window (if any, host observations before and after): NOT RUN. We observed no coordinated load window during term 7.

Incident or unresolved item: The validator and elections service stayed up through the handover. At masterchain block 1035550, ConfigParam 32 confirmed our term-7 membership and ConfigParam 34 showed ext-18 in the new set of 19 validators.

Clock (check-clock.py line and its UTC time): 2026-12-12T15:16:45.002Z — clock ok: ntpd with 1 selected source, offset +0.221 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
