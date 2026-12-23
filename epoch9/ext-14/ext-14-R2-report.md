Epoch and node name: epoch 9 (term 2) / ext-14
Public pool address: -1:f1d12e96a11c00cf3c03b03e7dcf5083efa5182bfa4860623a76f7c1ea19f186
Election ID and observed UTC interval: 1796601600 | Term 2: 2026-12-07 00:00Z – 2026-12-08 00:00Z | Filed late on 2026-12-09 from the pool's chain transactions (testnet explorer)
Pre-election head, wallet balance, free disk, memory and restarts: PENDING (no snapshot was taken during term 2), details below
  - Services active since 2026-12-05 06:10Z with NRestarts=0: no restart in term 2.
  - Earliest snapshot kept: 2026-12-08 16:53Z, both services active, NRestarts=0, memory 3.7 GB, free disk 298G.
Stake acceptance (result and public receipt or coordinator reference): PASS, details below
  - Term 2 (election 1796601600): 2026-12-06 12:00:08Z, mc block 238356, pool sent 10003.1788215 TOS to the Elector, tx 0JRILQs4wHCKfDdRwhRwdBUh7zVd9i0NHSsWelaL+Kc= (lt 274061000003); Elector confirmation 1 TOS, tx JlP8ANSUQ4w6Qn+m04KrgkPv5ZUDFiuSH/f9Vhne3Hg= (lt 274061000007).
Handover (result, key-block ID, active term and membership): PASS, key block 270828, details below
  - Term-2 key block seqno 270828, 2026-12-07 00:00:01Z, root_hash cxayge0QNAf+5ODggQjmMqtVEmSi1xt85RIcmFqiE+0= (from epoch9/STATUS.md).
  - Membership: the term-2 stake stayed frozen until 2026-12-08 and came back with a reward (10336.795526299 TOS, see R3), so the pool was in the term-2 set. Coordinator ConfigParam 34 check welcome.
Previous stake recovery (result and receipt, if due): PASS, pool tx UlqQNE0H…i8E=, details below
  - Term-1 stake recovery requested 2026-12-07 12:00:13Z (pool sent 0.196219 TOS to the Elector, tx ZHtdX7uTt19SLE262HpNLrwfocMEA/E1RuuxkdKIcBA=, lt 432908000003).
  - Received from the Elector in the same block, mc block 305764: 10352.788203896 TOS, tx UlqQNE0HNysFmCyPD9bFVDjXjqtw/i8LrKG8oAb8i8E= (lt 432908000013). No wallet reconfiguration.
Read check (UTC, successes/20, median/p95, first and last heads): NOT RUN (not run during term 2)
Coordinated load window (if any, host observations before and after): NOT RUN (none scheduled)
Incident or unresolved item: local journal rotated, details below
  - Election service journal before 2026-12-08 08:32Z is gone; the lines above come from the chain. Retention is being raised.
  - Unresolved: none.
Clock (check-clock.py at 2026-12-08T16:53:21Z): clock ok: ntpd with 1 selected source, offset -1.019 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
