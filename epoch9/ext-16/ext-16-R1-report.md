Epoch and node name: epoch 9, ext-16
Public pool address: -1:82cb3517f331b237f0c7dd1f3e4c38635192bb4ee28e5e637da6587c1824a49d
Election ID and observed UTC interval: 1796515200 (term 1, 2026-12-06 00:00 -> 2026-12-07 00:00 UTC); observed from the election task journal, 2026-12-05 12:12 UTC (task start) to 2026-12-07 00:00 UTC
Pre-election head, wallet balance, free disk, memory and restarts: NOT RUN: not recorded before this election (report filed late from the election task journal). Pool balance before the stake, from the task journal: 10008.999383066 TOS
Stake acceptance (result and public receipt or coordinator reference): PASS: stake sent 2026-12-05 12:12:17 UTC, found in the Elector 2026-12-05 12:12:57 UTC: stake=10002.1788215 TOS, sender=-1:82cb3517f331b237f0c7dd1f3e4c38635192bb4ee28e5e637da6587c1824a49d, election_id=1796515200, validator pubkey 189151f79f98a9e11a32b5b72afba6acdce3c0fa412b735acf32acecde4e45b1. Election closed with 20 participants, total_stake=200043.57643 TOS
Handover (result, key-block ID, active term and membership): PASS: term 1 began 2026-12-06 00:00:00 UTC at masterchain key block 189446, root hash +GAB8noaHMWMpQ6J3nqaD3GAk/e8r3+NolTv0FRYeQM= (the coordinator's chain reference in epoch9/STATUS.md). Membership: the pool's stake for election 1796515200 was in the Elector, the election closed with 20 participants for 20 seats, and the node ran through the whole term; please confirm against ConfigParam 34
Previous stake recovery (result and receipt, if due): NOT RUN: not due, first cycle (this term's stake was recovered on 2026-12-07, see the R2 report)
Read check (UTC, successes/20, median/p95, first and last heads): NOT RUN: not performed during this cycle
Coordinated load window (if any, host observations before and after): NOT RUN: no coordinated load window observed for this seat in this term
Incident or unresolved item: None affecting the seat. At task start (2026-12-05 12:12 UTC) the task logged a WARN that the master wallet is not deployed; it does not concern the operator wallet and staking worked
Clock (check-clock.py line and its UTC time): NOT RUN: not saved during this term; ntpsec was in use on the host
