Epoch and node name: epoch 10 (term 1) / ext-10 
Public pool address: -1:25a0a9e1134dd29a002c2f156084cfb5971fb36de84aa4b92976a600e73577c8
Election ID and observed UTC interval: 1797897600 | Term 1: 2026-12-22 00:00Z – 2026-12-23 00:00Z | Observed: 2026-12-21 12:00Z – 2026-12-22 20:02Z
Pre-election head, wallet balance, free disk, memory and restarts: head 206562 at 2026-12-21 23:30Z (pre-election host values not captured), details below
  - Pool snapshot (2026-12-21 19:28Z): 10010.169799074 TOS total (7.990977574 TOS free in pool, 10002.1788215 TOS staked)
  - Host snapshot (2026-12-21 23:30Z): Head 206562 | Free disk: 3.5T | Memory: 1.56 GiB (1680314368 B) | NRestarts: 0
Stake acceptance (result and public receipt or coordinator reference): PASS, details below
  - PASS | Term 1 (election 1797897600): stake sent 2026-12-21 13:10:30Z (pool out_msg to Elector, 10003.1788215 TOS, lt 118427000003, tx +EQt98iVXqLRb+AbduGrV56NUCsxYGQff9Y8JqC4W3k=); 10002.1788215 TOS confirmed in Elector from 13:11:09Z (earlier sends from 12:00Z did not land due to tos#664)
  - PASS | Term 2 (election 1797984000): stake sent 2026-12-22 12:00:01Z, confirmed in Elector from 12:00:41Z
Handover (result, key-block ID, active term and membership): PASS, key block 210859, details below
  - PASS | Term 1 handover: key-block seqno 210859 (2026-12-22 00:00:00Z, root_hash ytFKX/Mnv8gCDzbI0/kjel+6tRJFnF3AtQCDic1AlTA=, file_hash l+b3ERL7wC/A5hd+nEZdaqcA8TE67YqMsgSBn+G0lRY=)
  - Active membership: binding status participating -> validating at 00:00:41Z; active in 17-validator set (per coordinator 10:19Z status); own votes signed on masterchain and basechain (verified at 19:58:23Z and 19:59:13Z, catchain 636)
Previous stake recovery (result and receipt, if due): NOT RUN (first cycle, first recovery due after 2026-12-23 06:00Z)
Read check (UTC, successes/20, median/p95, first and last heads): PASS, 20/20 across all 3 runs, details below
  - PASS (before term-1 handover) | 2026-12-21 23:30:01Z | 20/20 | median 0.7 ms, p95 0.8 ms | heads 206562 -> 206605 (monotonic)
  - PASS (after term-1 handover) | 2026-12-22 00:30:01Z | 20/20 | median 0.7 ms, p95 1.3 ms | heads 214720 -> 214758 (monotonic)
  - PASS (at report time) | 2026-12-22 20:02:00Z | 20/20 | median 0.8 ms, p95 1.0 ms | heads 322638 -> 322667 (monotonic)
Coordinated load window (if any, host observations before and after): NOT RUN (none announced)
Incident or unresolved item: planned upgrade applied on 2026-12-21, no unresolved incidents, details below
  - Upgrade (R6): updated to commit 59ee9e7ae46a555149181bd5edd7b6f3f1cb98c6 on 2026-12-21 as requested; validator restarted at 19:13Z (custody confirmed pool at 19:13:48Z), elections service started at 19:27Z, stake for 1797897600 confirmed in Elector post-restart.
  - Current status (2026-12-22 20:02Z): validator & elections active, NRestarts=0.
  - Unresolved: none.
Clock (check-clock.py at 2026-12-22 20:02:11 UTC): 2026-12-22 20:02:11 UTC — clock ok: ntpd with 1 selected source, offset -0.115 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
