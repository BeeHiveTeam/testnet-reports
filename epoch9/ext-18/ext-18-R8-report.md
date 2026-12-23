Epoch and node name: epoch 9, ext-18 (BeeHiveTeam), term 8.

Public pool address: -1:ba50a1e009009a8f7a39cad584463dc415df076180b4506db9537ab4b30b38e7

Election ID and observed UTC interval: 1797120000. Election window 2026-12-12 12:00–22:00 UTC. Term 8 ran from 2026-12-13 00:00 to 2026-12-14 00:00 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: 2026-12-12 11:59:30 UTC. Historical masterchain block 960708 (archive lookup). No simultaneous local head sample was recorded. The operator wallet held 32.746767258 test TOS, reconstructed from wallet transactions. Prometheus recorded 775.04 GiB free disk and 76.17 GiB available RAM. Both services had been running since Dec 9 at the time of this snapshot. Both restarted once during term 8, with one additional automatic retry for the elections service.

Stake acceptance (result and public receipt or coordinator reference): PASS. On 2026-12-12 at 12:01:10 UTC our pool sent 10003.1788215 test TOS to the Elector (LT 1427614000003). The Elector acknowledged the stake in masterchain block 960860. Pool receipt w0D/zurcchqauhm0z3P4Uz+y0mHbjfQg64Vz36DNjz0= (LT 1427614000007, opcode 0xf374484c).

Handover (result, key-block ID, active term and membership): PASS. Term 8 began at masterchain key block (-1,8000000000000000,1027552) on 2026-12-13 at 00:00:00 UTC. Root hash Vgr74Vph2ZhZgNqXYV/kUKTuSCT1vkgDCdLYQI70rwI=, file hash Thh7q7lV5N17nQrYNHTAcQzeCaPPJi0/jWUz9iSI0Mw=. ConfigParam 34 at block 1036382 confirmed ext-18 was one of 19 active validators.

Previous stake recovery (result and receipt, if due): PASS. On 2026-12-13 at 12:00:17 UTC the Elector returned 10553.430158878 test TOS to our pool for the term-7 stake. Masterchain block 1108007, pool receipt elKsy8s+f5Fzg9I6jD/mcw9X3IvJ2KG/BbGGz9gA9x4= (LT 1636642000007, opcode 0xf96f7324).

Read check (UTC, successes/20, median/p95, first and last heads): PASS. On 2026-12-13 at 01:03:25–01:03:44 UTC, 20/20 local getMasterchainInfo reads succeeded. Median 0.49 ms, p95 0.63 ms, first head 1035600, last head 1035643.

Coordinated load window (if any, host observations before and after): NOT RUN. We have no confirmed term-8 load window for our seat and did not run a dedicated load test. See the separate term-7 measurements below.

Incident or unresolved item: An unattended Ubuntu package update restarted both TOS services on Dec 13 at 05:01:47 UTC. The validator process started immediately. The elections service failed on its first start and reopened the wallet and pool on automatic retry at 05:02:17 UTC. Retained logs confirm votes on both chains later in the term. The exact time signing resumed is unknown. At block 1204670, ConfigParams 32 and 34 confirmed ext-18 in both the outgoing and incoming sets of 19 validators.

Clock (check-clock.py line and its UTC time): 2026-12-13T01:03:24.954Z — clock ok: ntpd with 1 selected source, offset -0.231 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes

### Term 7 follow-up — coordinated load tests on Dec 12, 2026

Thanks for identifying the three windows in [the R7 review](https://github.com/tosnetwork/testnet-reports/pull/48#issuecomment-7663349481). We retrieved the following host-wide measurements from Prometheus. All times are UTC. CPU is the non-idle percentage averaged over two minutes. RAM is available memory in GiB. The in-window columns show the highest CPU and lowest available RAM sampled at one-minute intervals.

| Load window | Before (time, CPU, RAM) | Peak CPU | Min RAM | After (time, CPU, RAM) |
|---|---|---:|---:|---|
| 08:36–09:35 | 08:35, 62.13%, 76.69 GiB | 78.59% | 76.19 GiB | 09:38, 65.12%, 76.84 GiB |
| 13:04–14:08 | 13:03, 61.13%, 76.09 GiB | 66.88% | 75.79 GiB | 14:11, 63.41%, 76.19 GiB |
| 14:33–15:35 | 14:32, 64.36%, 76.68 GiB | 79.97% | 75.59 GiB | 15:38, 64.66%, 76.78 GiB |

Our R7 read check ran during the third window, 15:16:45–15:17:04 UTC. All 20 reads succeeded, with a median of 0.50 ms and p95 of 0.77 ms. The masterchain head advanced from 978574 to 978603. At 15:16 UTC the host recorded 65.79% non-idle CPU and 76.79 GiB available RAM. These figures include other workloads on the host.
