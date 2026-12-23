Epoch and node name: epoch 10, ext-12 (lazypenguin), host x-desktop

Public pool address: -1:3a1a8e17f0bda0bfaa38c630520f45bffc588682b400452e39774610cc16faa2

Election ID and observed UTC interval: 1797897600; election window 2026-12-21 12:00–22:00 UTC; Term 1 2026-12-22 00:00–2026-12-23 00:00 UTC. Observed from onboarding at 2026-12-21 09:30 UTC through post-term diagnostics at 2026-12-23 04:45 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: onboarding check 2026-12-21 09:30 UTC: local masterchain head 83888; operator wallet 9.994443349 TOS; pool balance 10009.999383785 TOS; operator_state=active, elections_unit=active, standby=false; NTP offset -1.370 ms. A complete pre-election disk/RAM snapshot was not recorded. During-term snapshot 2026-12-22 08:38 UTC: 5.3 TB disk available, 104 GiB host RAM available, validator MemoryCurrent 23,014,764,544 bytes, elections MemoryCurrent 11,608,064 bytes, and NRestarts=0 for both services. No operator-initiated validator or elections service restart was performed during Term 1.

Stake acceptance (result and public receipt or coordinator reference): PASS. The coordinator confirmed on 2026-12-21 17:41:52 UTC that ext-12 had been updated to tos commit 59ee9e7a and that its stake was in the Elector: https://github.com/tosnetwork/testnet-reports/issues/148#issuecomment-7921121721. Onboarding confirmation and pool/operator state: https://github.com/tosnetwork/testnet-reports/issues/148#issuecomment-7907683838. Election 1 stake: 10002.1788215 TOS.

Handover (result, key-block ID, active term and membership): PASS. The Election 1 result announced 17 of 17 seats elected with equal weight and total stake 170,037.04 TOS; ext-12 was one of the election participants, and the coordinator separately confirmed its stake in the Elector. The finalized network-wide masterchain key block #210859 was generated at 2026-12-22 00:00 UTC (03:00 GMT+3), exactly at the start of Term 1. Key-block ID: (-1,8000000000000000,210859):CAD14A5FF327BFC8020F36C8D3F9237A5FBAB512459C5DC0B5008389CD409530:97E6F71112FBC02FC0E6177E9C465D6AA700F1313AED8A8CB204819FE1B49516. Explorer: https://testnet-explorer.tos.network/block/-1/-9223372036854775808/210859. The key block is network-wide handover evidence, not a per-validator block.

Previous stake recovery (result and receipt, if due): NOT RUN: no previous-term stake was due for recovery during the first term.

Read check (UTC, successes/20, median/p95, first and last heads): NOT RUN: no persisted result proving completion of the 20-request read check during Term 1 was found. Individual head queries and later synchronization diagnostics are not treated as a substitute for the 20-request check.

Coordinated load window (if any, host observations before and after): NOT RUN: no coordinated load window was announced or recorded for ext-12 during Term 1.

Incident or unresolved item: Consensus signature participation deteriorated during Term 1 and remained unresolved across the term boundary. In the coordinator's chain observations, ext-12 signatures were present in 3 of 600 finality certificates in the 2026-12-22 16:00 UTC sample, then absent from the 20:00 UTC sample (0/600, blocks 322457–323056), the 2026-12-23 00:00 UTC sample (0/600, blocks 342578–343177), and the 04:00 UTC sample (0/600). The 16:00 and 20:00 UTC samples fall within Term 1; the 00:00 UTC sample is at the Term 1/Term 2 boundary; the 04:00 UTC sample is in Term 2. The coordinator later clarified that ext-12 had signed normally through the 12:00 UTC sample, was in only 3/600 certificates at 16:00, and in none thereafter. Coordinator report: https://github.com/tosnetwork/testnet-reports/issues/148#issuecomment-7973823066. Post-term diagnostics at 2026-12-23 04:41:50 UTC showed both services active, local masterchain head 371929, clock offset -0.072 ms, and zero validator journal matches for error|fail|timeout over the preceding 10 minutes: https://github.com/tosnetwork/testnet-reports/issues/148#issuecomment-7979729564. At 04:45:58 UTC, the coordinator confirmed that block 371929 had been produced at 04:41:49 and received locally at 04:41:50, establishing timely inbound synchronization; the missing direction was outbound vote/signature propagation. Possible causes identified by the coordinator were dropped large UDP packets or delays in local vote processing/disk writes; neither cause has been confirmed. The coordinator requested the following read-only diagnostics; they have not yet been run, and the results are therefore pending:

```sh
ip -o link show | awk '{print $2, $4, $5}'
ping -M do -s 1440 -c 5 "$(getent ahostsv4 example.com | awk 'NR==1 {print $1}')"
nstat -az | grep -E 'UdpRcvbufErrors|UdpSndbufErrors|UdpInErrors'
uptime; nproc
vmstat 1 5
lsblk -d -o NAME,ROTA,TRAN,MODEL,SIZE
sudo journalctl -u tos-testnet-validator --since '-10 min' --no-pager | grep -ciE 'message too long|EMSGSIZE'
```

The coordinator also asked whether any host/network changes occurred between 2026-12-22 16:00 and 20:00 UTC (router/modem restart, VPN/tunnel, firewall rule, or provider change); whether the host is behind a router with port forwarding or directly holds the public address; and whether the node data is on the NVMe device shown by lsblk. These questions remain unanswered in this report. The validator was kept running without restart as instructed: https://github.com/tosnetwork/testnet-reports/issues/148#issuecomment-7979759579. Network-wide context from the coordinator's 2026-12-22 10:19 UTC status report: 17 validators in Term 1, no reported forks, and 0.48 s average masterchain block time over the preceding 24 hours; this is not an ext-12-specific performance measurement.

Clock (check-clock.py line and its UTC time): 2026-12-22 08:38 UTC snapshot: clock ok, ntpd with 1 selected source, offset -0.186 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes. Earlier onboarding check at 2026-12-21 09:30 UTC reported -1.370 ms; post-term follow-up at 2026-12-23 04:41:50 UTC reported -0.072 ms.
