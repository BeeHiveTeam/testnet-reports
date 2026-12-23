Epoch and node name: epoch 9 (term 5) / ext-10
Public pool address: -1:57f5fe631bfb6586141a742519f5154240a5d41ec1f6dd5f2185031668a9a415
Election ID and observed UTC interval: 1796860800 | Term 5: 2026-12-10 00:00Z – 2026-12-11 00:00Z | Observed: 2026-12-09 12:00Z – 2026-12-11 10:17Z
Pre-election head, wallet balance, free disk, memory and restarts: head not captured at 00:00Z (head 748680 at 2026-12-10 23:30Z), details below
  - Timestamp: 2026-12-10 00:00Z (start of term 5, before term-6 election window)
  - Head: not captured in 00:00Z snapshot (head 748680 at 2026-12-10 23:30Z) | Wallet: omitted (vault held by running election task) | Free disk: 3.5T | Memory: 21.4 GB | NRestarts: 0
Stake acceptance (result and public receipt or coordinator reference): PASS, details below
  - PASS | Term 5 (election 1796860800): "stake found in elector" 2026-12-09 12:01:36Z – 21:59Z (10002.1788215 TOS, pubkey 835fc81e…7532, adnl UBy61yFO…9OY=)
  - PASS | Term 6 (election 1796947200): "stake found in elector" 2026-12-10 12:01:36Z – 21:59Z (10002.1788215 TOS, adnl VobUZub6…jEE=)
Handover (result, key-block ID, active term and membership): PASS, key blocks 606551 and 751969, details below
  - PASS | Term 5 handover: key-block seqno 606551 (2026-12-10 00:00:01Z, root_hash QYCOB3W3BHNz1pEZS/PyNRyThPKXK1TyUsMmat7AvUg=, file_hash WgY7oBfGSlG6hcaV5k9ZMMqtikfGDA7T8pqXDUpwtBM=)
  - PASS | Term 6 handover: key-block seqno 751969 (2026-12-11 00:00:00Z, root_hash e9LuugcTByt4h19iBdgWJTkKiwcp4RWrP5altHsPa6g=, file_hash 7Rypalmp1xUoYoX92HotI+WIgcFqvskBrL034y9aYLw=)
  - Active membership: confirmed member of term-5 set; active in term 6 with own votes verified at 2026-12-11 10:13Z in (-1,8000000000000000) and (0,8000000000000000), catchain 2230
Previous stake recovery (result and receipt, if due): PASS, pool tx H413Gi4L…C0mI=, details below
  - PASS | Term-4 stake recovery requested 2026-12-10 12:00:16Z (10756.246525358 TOS); received from Elector (-1:3333…3333) at 12:00:17Z: 10756.442744358 TOS, pool tx H413Gi4LPwCcz7nguZV/KAxxqXZtEyCtsLaCNZAC0mI= (lt 1010367000007, mc block 679650, inbound msg /Q3QneZE93Jo+BLjcTjPdMuVViLl+QY2IQb4sV46dhM=)
Read check (UTC, successes/20, median/p95, first and last heads): PASS, 20/20 across all 3 runs, details below
  - PASS (before term-6 handover) | 2026-12-10 23:30Z | 20/20 | median 0.7 ms, p95 0.9 ms | heads 748680 -> 748721 (monotonic)
  - PASS (after term-6 handover) | 2026-12-11 00:30Z | 20/20 | median 0.7 ms, p95 1.6 ms | heads 754856 -> 754889 (monotonic)
  - PASS (at report time) | 2026-12-11 10:17Z | 20/20 | median 0.6 ms, p95 1.2 ms | heads 813522 -> 813547 (monotonic)
Coordinated load window (if any, host observations before and after): NOT RUN (none scheduled)
Incident or unresolved item: none in term 5, details below
  - Incidents: none in term 5.
  - Post-cycle snapshot (2026-12-11 10:17Z): validator & elections active, NRestarts=0, RAM 23.3 GB, disk 3.5T free, head 813522.
  - Unresolved: none.
Clock (check-clock.py at 2026-12-11T10:17:20Z): 2026-12-11T10:17:20Z clock ok: ntpd with 1 selected source, offset +0.177 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
