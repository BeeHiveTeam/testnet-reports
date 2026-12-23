Epoch and node name: epoch 9 (term 1) / ext-14
Public pool address: -1:f1d12e96a11c00cf3c03b03e7dcf5083efa5182bfa4860623a76f7c1ea19f186
Election ID and observed UTC interval: 1796515200 | Term 1: 2026-12-06 00:00Z – 2026-12-07 00:00Z | Filed late on 2026-12-09 from the pool's chain transactions (testnet explorer)
Pre-election head, wallet balance, free disk, memory and restarts: PENDING (no snapshot was taken before the term-1 window), details below
  - Validator and election services active since 2026-12-05 06:10Z with NRestarts=0, so the node ran without a restart through term 1.
  - Earliest snapshot kept: 2026-12-08 16:53Z, both services active, NRestarts=0, memory 3.7 GB, free disk 298G.
  - Pool funded on 2026-12-05: 2 TOS (01:21:29Z, mc block 12074) and 10008 TOS (01:21:58Z, mc block 12145).
Stake acceptance (result and public receipt or coordinator reference): PASS, details below
  - 2026-12-05 12:00:47Z, mc block 104696: operator order 1.2 TOS in, pool sent 10003.1788215 TOS to the Elector (-1:3333…3333), pool tx ArSbYy4a3iumvUuDPWLya9Lsrb5DgwBE1jp+5oNYiJw= (lt 107798000003).
  - Same block: Elector confirmation of 1 TOS back to the pool, tx PgVYvidkMq2mvVjDEExtuwwZG+O5BPrG1uP4S4m/nvI= (lt 107798000007). Stake held: 10002.1788215 TOS.
Handover (result, key-block ID, active term and membership): PASS, key block 189446, details below
  - Term-1 key block seqno 189446, 2026-12-06 00:00:00Z, root_hash +GAB8noaHMWMpQ6J3nqaD3GAk/e8r3+NolTv0FRYeQM= (from epoch9/STATUS.md).
  - Membership: the term-1 stake stayed frozen until its recovery on 2026-12-07 and came back with a reward (10352.788203896 TOS, see R2), so the pool was in the term-1 set. Coordinator ConfigParam 34 check welcome.
  - Second unit received 2026-12-06 00:40:18Z: 10002 TOS, mc block 192688, tx iGYO+0Tv+CqtNPae+cMtLOgOY8l+Aq85uCas5KZy56k=.
Previous stake recovery (result and receipt, if due): NOT RUN (first cycle, nothing due)
Read check (UTC, successes/20, median/p95, first and last heads): NOT RUN (not run during term 1)
Coordinated load window (if any, host observations before and after): NOT RUN (none scheduled)
Incident or unresolved item: local journal rotated, details below
  - The election service journal before 2026-12-08 08:32Z is gone, so the stake and handover lines above come from the chain. Journal retention is being raised so later terms keep their logs.
  - Unresolved: none.
Clock (check-clock.py at 2026-12-08T16:53:21Z): clock ok: ntpd with 1 selected source, offset -1.019 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
