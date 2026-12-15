Epoch and node name: epoch 9, ext-18 (BeeHiveTeam), term 9.

Public pool address: -1:ba50a1e009009a8f7a39cad584463dc415df076180b4506db9537ab4b30b38e7

Election ID and observed UTC interval: 1797206400. Election window 2026-12-13 12:00–22:00 UTC. Term 9 ran from 2026-12-14 00:00 to 2026-12-15 00:00 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: 2026-12-13 11:59:30 UTC. Historical masterchain block 1107916 (archive lookup). No simultaneous local head sample was recorded. The operator wallet held 31.294952821 test TOS, reconstructed from wallet transactions. Prometheus recorded 775.17 GiB free disk and 74.88 GiB available RAM. Both services had been running since the Dec 13 package update at the time of this snapshot. Both restarted once during term 9, with one additional automatic retry for the elections service.

Stake acceptance (result and public receipt or coordinator reference): PASS. On 2026-12-13 at 12:00:57 UTC our pool sent 10003.1788215 test TOS to the Elector (LT 1636740000003). The Elector acknowledged the stake in masterchain block 1108083. Pool receipt IvPps86pwIA9wQ69k8Po73EeWPIB8WwTJqnC2VgByUs= (LT 1636740000007, opcode 0xf374484c).

Handover (result, key-block ID, active term and membership): PASS. Term 9 began at masterchain key block (-1,8000000000000000,1186555) on 2026-12-14 at 00:00:00 UTC. Root hash MD/0OFpKsoogG1x1YGJS5CnCFe9uhOlpAj4XrHreGRs=, file hash 5SMnY66Fd+7+tmCv0qguxZhWcWeDXRAdKdf/4sbQDTE=. ConfigParam 34 at block 1205268 confirmed ext-18 was one of 19 active validators.

Previous stake recovery (result and receipt, if due): PASS. On 2026-12-14 at 12:00:17 UTC the Elector returned 10618.028844432 test TOS to our pool for the term-8 stake. Masterchain block 1270020, pool receipt fmXpTWORogkCxoSWJd8QfPzi3fgQemcBdI886QwBJOk= (LT 1847753000007, opcode 0xf96f7324).

Read check (UTC, successes/20, median/p95, first and last heads): PASS. On 2026-12-14 at 02:31:13–02:31:32 UTC, 20/20 local getMasterchainInfo reads succeeded. Median 0.51 ms, p95 1.06 ms, first head 1205269, last head 1205307.

Coordinated load window (if any, host observations before and after): NOT RUN. We have no confirmed term-9 load window for our seat. The 20-read check was a routine RPC probe.

Incident or unresolved item: We rebooted the host after system updates during the coordinator-approved window on Dec 14. Both TOS services stopped at 16:16 UTC. The validator started at 16:20:21 UTC. The elections service failed to read ConfigParam 19 on its first start and reopened the wallet and pool on automatic retry at 16:20:52 UTC. Retained logs confirm finalize votes on both chains at 23:30 UTC. The exact time signing resumed is unknown. At block 1353723, ConfigParams 32 and 34 confirmed ext-18 in both the outgoing and incoming sets of 19 validators.

Clock (check-clock.py line and its UTC time): 2026-12-14T02:31:13.262Z — clock ok: ntpd with 1 selected source, offset +0.015 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
