Epoch and node name: epoch 10 (term 2) / ext-10 
Public pool address: -1:25a0a9e1134dd29a002c2f156084cfb5971fb36de84aa4b92976a600e73577c8
Election ID and observed UTC interval: 1797984000 | Term 2: 2026-12-23 00:00Z – 2026-12-24 00:00Z | Observed: 2026-12-22 12:00Z – 2026-12-23 17:05Z
Pre-election head, wallet balance, free disk, memory and restarts: head 214758 at 2026-12-22 00:30Z, details below
  - Pre-election head (2026-12-22 00:30Z): 214758
  - Host snapshot (2026-12-22 01:00Z): Free disk: 3.5T | Memory: 6.57 GiB (7058288640 B) | NRestarts: 0 | Operator wallet balance: not captured
Stake acceptance (result and public receipt or coordinator reference): PASS, details below
  - PASS | Term 2 (election 1797984000): stake sent 2026-12-22 12:00:01Z (pool out_msg to Elector, 10003.1788215 TOS, lt 318537000003, tx s9X41ZWwvXQKqY2iZV4BON0Wr7BpEQf9IexSlCqfehk=); 10002.1788215 TOS confirmed in Elector from 12:00:41Z
  - PASS | Term 3 (election 1798070400): stake sent 2026-12-23 12:00:41Z (10003.1788215 TOS, lt 519917000003, tx vCLqK9a8lm1gmmDDm2dVvSuhnYBM8/US72stTr+pafY=); confirmed in Elector from 12:01:21Z
Handover (result, key-block ID, active term and membership): PASS, key block 342578, details below
  - PASS | Term 2 handover: key-block seqno 342578 (2026-12-23 00:00:00Z, root_hash MzvgpEID0PIVfe7rHR3LoepoAqXTLbz0t7bLjWCK4Ho=, file_hash nnDWTzCqhoztDjvEv5RkhF2bMuG48fqs/al4VDGA3pw=)
  - Active membership: election task binding remains validating; own finalize and skip votes signed on masterchain during term 2 (verified at 17:05:00Z and 17:05:04Z, catchain 941)
Previous stake recovery (result and receipt, if due): PASS, pool tx lsxEnouO…hUDs=, details below
  - PASS | Term-1 stake recovery requested without wallet reconfiguration at 2026-12-23 12:00:01Z (10677.712748004 TOS); received from Elector at 12:00:02Z: 10677.908967004 TOS (10002.1788215 TOS stake + ~675.73 TOS reward), lt 519825000009, tx lsxEnouOajpg2rpYkA9EFZAFGUnyyLoPhsy8CYshUDs=, in_msg 7u+3dyTFVATdw18QyKJfB3B1J1kcDF6rA83cVRSPPVM=
Read check (UTC, successes/20, median/p95, first and last heads): PASS, 20/20 across all 3 runs, details below
  - PASS (before term-2 handover) | 2026-12-22 23:30:01Z | 20/20 | median 0.7 ms, p95 0.9 ms | heads 340034 -> 340059 (monotonic)
  - PASS (after term-2 handover) | 2026-12-23 00:30:01Z | 20/20 | median 0.6 ms, p95 0.8 ms | heads 345877 -> 345919 (monotonic)
  - PASS (at report time) | 2026-12-23 17:05:00Z | 20/20 | median 0.7 ms, p95 0.9 ms | heads 448463 -> 448496 (monotonic)
Coordinated load window (if any, host observations before and after): NOT RUN (none announced)
Incident or unresolved item: none in term 2, details below
  - Incidents: none in term 2.
  - Current status (2026-12-23 17:05Z): validator & elections active, NRestarts=0.
  - Unresolved: none.
Clock (check-clock.py at 2026-12-23 17:05:14 UTC): 2026-12-23 17:05:14 UTC — clock ok: ntpd with 1 selected source, offset +0.256 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
