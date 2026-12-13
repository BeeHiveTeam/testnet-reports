Epoch and node name: epoch 9 (term 7) / ext-10
Public pool address: -1:57f5fe631bfb6586141a742519f5154240a5d41ec1f6dd5f2185031668a9a415
Election ID and observed UTC interval: 1797033600 | Term 7: 2026-12-12 00:00Z – 2026-12-13 00:00Z | Observed: 2026-12-11 12:00Z – 2026-12-13 12:01Z
Pre-election head, wallet balance, free disk, memory and restarts: head 893841 at 2026-12-12 00:30Z, details below
  - Timestamp: 2026-12-12 00:30Z (term 7, before term-8 election window)
  - Head: 893841 | Wallet: omitted (vault held by running election task) | Free disk: 3.5T | Memory: 15.6 GB | NRestarts: 0 (validator & elections active)
Stake acceptance (result and public receipt or coordinator reference): PASS, details below
  - PASS | Term 7 (election 1797033600): pool sent 10003.1788215 TOS at 2026-12-11 12:00:58Z (lt 1219075000003, tx xZUavEcM1Zor1GJ9T9OzTCYFk/M3oLBrFiz14PbNY6Y=); "stake found in elector" 12:01:36Z – 21:59Z (10002.1788215 TOS, pubkey 835fc81e…7532, adnl kGticC++…Cpk=)
  - PASS | Term 8 (election 1797120000): pool sent 10003.1788215 TOS at 2026-12-12 12:00:57Z (lt 1427585000003, tx 45jKQC2xaw1o+4J5OpeAVTH39dWqr+Fbhi5XVi8XUFg=); "stake found in elector" 12:01:36Z – 21:59Z (adnl kNgNoGwK…iGE=)
Handover (result, key-block ID, active term and membership): PASS, key blocks 890409 and 1027552, details below
  - PASS | Term 7 handover: key-block seqno 890409 (2026-12-12 00:00:00Z, root_hash Qn8S8j6U22xU5R8x1Pjc5KErXzEvoc1hElLzYQl1nWs=, file_hash LbaTzeltC7bubmvOnJRhU7z4wawV/s7YzbMY2ZVo6OY=)
  - PASS | Term 8 handover: key-block seqno 1027552 (2026-12-13 00:00:00Z, root_hash Vgr74Vph2ZhZgNqXYV/kUKTuSCT1vkgDCdLYQI70rwI=, file_hash Thh7q7lV5N17nQrYNHTAcQzeCaPPJi0/jWUz9iSI0Mw=)
  - Active membership: term-7 membership confirmed per coordinator reference; active in term 8 with own votes verified at 2026-12-13 12:00Z in (-1,8000000000000000) and (0,8000000000000000), catchain 2950
Previous stake recovery (result and receipt, if due): PASS, pool tx YlB2Vej2…p94/8=, details below
  - PASS | Term-6 stake recovery requested 2026-12-12 12:00:16Z (10582.302718869 TOS); received from Elector (-1:3333…3333) at 12:00:16Z: 10582.498937869 TOS, pool tx YlB2Vej24MVcQy5Eug+K8XMhmJzb40hfaDb1jEp94/8= (lt 1427486000007, inbound msg cEUw0ROPROWdsB/w5d2LdHLro3ozm26OeI6fonSfrzI=)
Read check (UTC, successes/20, median/p95, first and last heads): PASS, 20/20 across all 4 runs, details below
  - PASS (after term-7 handover) | 2026-12-12 00:30Z | 20/20 | median 0.7 ms, p95 0.9 ms | heads 893841 -> 893871 (monotonic)
  - PASS (before term-8 handover) | 2026-12-12 23:30Z | 20/20 | median 0.7 ms, p95 0.8 ms | heads 1024415 -> 1024441 (monotonic)
  - PASS (after term-8 handover) | 2026-12-13 00:30Z | 20/20 | median 0.8 ms, p95 3.6 ms | heads 1031287 -> 1031328 (monotonic)
  - PASS (at report time) | 2026-12-13 12:01Z | 20/20 | median 0.7 ms, p95 0.9 ms | heads 1108108 -> 1108141 (monotonic)
Coordinated load window (if any, host observations before and after): NOT RUN (none scheduled)
Incident or unresolved item: none in term 7, details below
  - Incidents: none in term 7.
  - Post-cycle snapshot (2026-12-13 12:01Z): validator & elections active, NRestarts=0, RAM 21.8 GB, disk 3.5T free, head 1108108.
  - Unresolved: none.
Clock (check-clock.py at 2026-12-13T12:01:13Z): 2026-12-13T12:01:13Z clock ok: ntpd with 1 selected source, offset +0.209 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
