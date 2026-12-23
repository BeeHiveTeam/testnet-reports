Epoch and node name: epoch 9 (term 3) / ext-14
Public pool address: -1:f1d12e96a11c00cf3c03b03e7dcf5083efa5182bfa4860623a76f7c1ea19f186
Election ID and observed UTC interval: 1796688000; election window 2026-12-07 12:00–22:00Z; term 3 from 2026-12-08 00:00Z to 2026-12-09 00:00Z; observed 2026-12-08 16:53Z to 2026-12-09 07:22Z
Pre-election head, wallet balance, free disk, memory and restarts: PENDING (no snapshot before the term-3 election; the local elections journal from that time is no longer retained), readings during and after the term below
  - 2026-12-08 16:53Z (during term 3): both services active, NRestarts=0, memory 3.7 GB, free disk 298G. The elections service has run unchanged since 2026-12-05 06:10Z.
  - 2026-12-08 20:04Z (during term 3): wallet balance 4.602555212 TOS (elections service log).
  - 2026-12-09 07:22Z (after the term): both services active, NRestarts=0, memory 5.9 GB (MemoryCurrent=5853339648), free disk 297G of 881G.
Stake acceptance (result and public receipt or coordinator reference): PASS: 2026-12-07 12:00:48Z, pool sent 10003.1788215 TOS to the Elector, tx TBTgsTzi0fhOZex9Sk2+EZRFUxY8xCxCmd+U2ekKBew= (lt 432961000003); Elector confirmation 1 TOS, tx T3bpHBLx2SL1ez1UPxezA/4ZC1yPQPcVjCWoecBB9Bc= (lt 432961000007)
Handover (result, key-block ID, active term and membership): PASS: term-3 key block 330485, 2026-12-08 00:00:11Z, root hash avcWvxync/93Lppgrg2tPfWw5TYBeGvIZEQxsnqSrfY=; pool in the term-3 set (ConfigParam 34, confirmed by the coordinator in PR #7)
Previous stake recovery (result and receipt, if due): PASS, term-2 stake, details below
  - Recovery requested 2026-12-08 12:00:09Z (pool sent 0.196219 TOS to the Elector, tx n6z4j6S1EXjuntfMcZUojvf2LGnFJEdJwK+zUfygh/k=, lt 592718000003).
  - The Elector paid the pool 10336.795526299 TOS in the same block, tx yzkzbLMYy/U7dmrr/U3hSkJhwTQMtbMtn6a/8xE3+20= (lt 592718000007): the 10003.1788215 TOS term-2 stake plus 333.616704799 TOS reward. No wallet reconfiguration.
Read check (UTC, successes/20, median/p95, first and last heads): PASS, before and after the 2026-12-09 00:00Z handover at the end of term 3, details below
  - 2026-12-08T23:30:01Z: 20/20, median 0.9 ms, p95 2.2 ms, head 448836 -> 448870, never moved backward.
  - 2026-12-09T00:30:01Z: 20/20, median 0.9 ms, p95 1.3 ms, head 455473 -> 455515, never moved backward.
Coordinated load window (if any, host observations before and after): NOT RUN (none scheduled)
Incident or unresolved item: No incident in term 3. ELECTION_FEE_RUNWAY_LOW logged by the elections service from 2026-12-08 20:04Z, the oldest retained entry (balance_nanotos=4602555212, warning_threshold_nanotos=5200000000, next_stake_fee_nanotos=1400000000, advisory_stake_cycles=3); advisory only, the wallet needs a top-up.
Clock (check-clock.py line and its UTC time): 2026-12-09T07:22:57Z: clock ok: ntpd with 1 selected source, offset -0.076 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
