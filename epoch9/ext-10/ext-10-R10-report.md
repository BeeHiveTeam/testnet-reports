Epoch and node name: epoch 9 (term 10) / ext-10
Public pool address: -1:57f5fe631bfb6586141a742519f5154240a5d41ec1f6dd5f2185031668a9a415
Election ID and observed UTC interval: 1797292800 | Term 10: 2026-12-15 00:00Z – 2026-12-16 00:00Z | Observed: 2026-12-14 12:00Z – 2026-12-16 09:49Z
Pre-election head, wallet balance, free disk, memory and restarts: head 1354268 at 2026-12-15 00:30Z, details below
  - Timestamp: 2026-12-15 00:30Z (term 10, before term-11 election window)
  - Head: 1354268 | Wallet: omitted (vault held by running election task) | Free disk: 3.5T | Memory: 14.8 GB | NRestarts: 0 (validator & elections active)
Stake acceptance (result and public receipt or coordinator reference): PASS, details below
  - PASS | Term 10 (election 1797292800): pool sent 10003.1788215 TOS at 2026-12-14 12:00:57Z (lt 1847853000003, tx /xUKnG7Rpd7LEErYZTyF/ymlYVWJqIsEdlZfYAxpueU=); "stake found in elector" 12:01:36Z – 21:59Z (10002.1788215 TOS, pubkey 835fc81e…7532, adnl uqWJ6ZJ2…/98=)
  - PASS | Term 11 (election 1797379200): pool sent 10003.1788215 TOS at 2026-12-15 12:00:57Z (lt 2059488000003, tx zfK63v/z/ywU3TD12diObq56oLn18jL+RLB/ezO7JUE=); "stake found in elector" 12:01:36Z – 21:59Z (adnl 6XpcWWVX…g6w=)
Handover (result, key-block ID, active term and membership): PASS, key blocks 1350587 and 1511201, details below
  - PASS | Term 10 handover: key-block seqno 1350587 (2026-12-15 00:00:00Z, root_hash bRvX1iTdza94nAJdvrjkrBWEt7i3zWcjYalqH5QFNbw=, file_hash vETfRZvbYxdLqmu4ezupFtZzrzzoJZiXVzOldmlSrWM=)
  - PASS | Term 11 handover: key-block seqno 1511201 (2026-12-16 00:00:00Z, root_hash N7OFZB3bGypv32s2JKAYiuRd7JrK5XEaUYcHRGg76vU=, file_hash j0EKWzgRq+D/39+0viKtLYuBQ4wc1gPSGoYL50Id3AQ=)
  - Active membership: term-10 membership confirmed per coordinator reference; active in term 11 with own votes verified at 2026-12-16 09:49Z in (-1,8000000000000000) and (0,8000000000000000), catchain 3960
Previous stake recovery (result and receipt, if due): PASS, pool tx WP+yxYrV…+8w8=, details below
  - PASS | Term-9 stake recovery requested 2026-12-15 12:00:16Z (10626.241012126 TOS); received from Elector (-1:3333…3333) at 12:00:17Z: 10626.437231126 TOS, pool tx WP+yxYrVS1mKFVVLhTGi4MU1Z/3IxK9zUekoJKj+8w8= (lt 2059391000007, inbound msg b/7oOmbfKCm2EdgJEUNGWrNFC0KDM1XudhHYaFC/DJk=)
Read check (UTC, successes/20, median/p95, first and last heads): PASS, 20/20 across all 4 runs, details below
  - PASS (after term-10 handover) | 2026-12-15 00:30Z | 20/20 | median 0.8 ms, p95 1.9 ms | heads 1354268 -> 1354305 (monotonic)
  - PASS (before term-11 handover) | 2026-12-15 23:30Z | 20/20 | median 0.7 ms, p95 1.1 ms | heads 1507733 -> 1507774 (monotonic)
  - PASS (after term-11 handover) | 2026-12-16 00:30Z | 20/20 | median 0.7 ms, p95 1.0 ms | heads 1514831 -> 1514868 (monotonic)
  - PASS (at report time) | 2026-12-16 09:49Z | 20/20 | median 0.7 ms, p95 0.7 ms | heads 1577729 -> 1577767 (monotonic)
Coordinated load window (if any, host observations before and after): NOT RUN (none scheduled)
Incident or unresolved item: none in term 10, details below
  - Incidents: none in term 10.
  - Post-cycle snapshot (2026-12-16 09:49Z): validator & elections active, NRestarts=0, RAM 19.8 GB, disk 3.5T free, head 1577729.
  - Unresolved: none.
Clock (check-clock.py at 2026-12-16T09:49:12Z): 2026-12-16T09:49:12Z clock ok: ntpd with 1 selected source, offset -0.077 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
