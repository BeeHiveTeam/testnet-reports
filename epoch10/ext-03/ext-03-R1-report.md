Epoch and node name: epoch 10, ext-03 (term 1)

Public pool address: -1:c5f3b2a7e7fb091ef1360c4b4f921b8eea36fe32b7a7be91f255021e939d3700

Election ID and observed UTC interval: expected 1797897600 (2026-12-22T00:00:00Z), observed 1797897600; observed 2026-12-21T11:50:01Z to 2026-12-23T04:33Z, past the end of term 1 (17 snapshots in the cycle, to 2026-12-22T11:30:01Z, and 5 more to 2026-12-23T00:15:00Z; our monitoring also ran every minute, without a gap, over the whole interval)

Pre-election head, wallet balance, free disk, memory and restarts: 2026-12-21T11:50:01Z: head 105716, wallet 9.994630156 TOS, pool 10,009.999314385 TOS, free disk 407.8 GiB, memory 2.6 GiB, restarts validator 0, elections service 0, services active/active (memory is the validator unit's MemoryCurrent, which includes page cache; of that 0.4 GiB anonymous memory and 2.1 GiB page cache)

Stake acceptance (result and public receipt or coordinator reference): PASS (own node: the elections service logged "stake found in elector" at 2026-12-21T13:11:12Z for election 1797897600, validator key id 031bae1cae45cbb4; the pool sent 10,003.1788215 TOS to the Elector at 2026-12-21T13:10:32Z, lt 118433000003, hash Vw2NfNqXoW2hr2cC2aaCXp/lHHr2NaYFjFuzxzN2i9Y=, and the Elector held 10,002.1788215 TOS of it for our pool; coordinator reference: testnet-reports issue 148, 2026-12-21T13:48:41Z, "your stake is in the Elector", https://github.com/tosnetwork/testnet-reports/issues/148#issuecomment-7914149109)

Handover (result, key-block ID, active term and membership): PASS (own node at 2026-12-22T00:15:00Z: term 2026-12-22T00:00:00Z to 2026-12-23T00:00:00Z, 17 validators, pool is a member; key block 210859 root ytFKX/Mnv8gCDzbI0/kjel+6tRJFnF3AtQCDic1AlTA= file l+b3ERL7wC/A5hd+nEZdaqcA8TE67YqMsgSBn+G0lRY=; coordinator reference: "17 of 17 seats elected", in office since Dec 22, 00:00 UTC (#public-test, 2026-12-22T01:23:19Z), and the review of PR 160 confirms key block 210859 with the same root and file hash)

Previous stake recovery (result and receipt, if due): NOT RUN: none due in the first term (the term-1 stake is recoverable from 2026-12-23T06:00:00Z)

Read check (UTC, successes/20, median/p95, first and last heads): PASS (handover runs PASS; quiet check PASS): 2026-12-21T23:30:00Z (before handover): 20/20, median 0.6 ms, p95 0.8 ms, heads 206559 -> 206603; 2026-12-22T00:30:00Z (after handover): 20/20, median 0.8 ms, p95 1.0 ms, heads 214718 -> 214757; 2026-12-22T09:00:01Z (quiet as far as we know: no load window announced or reported for 2026-12-22 up to 2026-12-23T04:33Z): 20/20, median 0.7 ms, p95 1.0 ms, heads 263327 -> 263355; 10 more runs from 2026-12-22T06:30:01Z to 2026-12-22T11:30:01Z: each 20/20, worst p95 1.0 ms; no backward move of the head in any of these checks; both services active at all 13 runs

Coordinated load window (if any, host observations before and after): NOT RUN: no window this term (none announced or reported up to 2026-12-23T04:33Z in #public-test or in the coordinator's report reviews)

Incident or unresolved item: a late stake in the first election (tos issue 664, all external seats) and an update requested by the coordinator, both on 2026-12-21 and both resolved; nothing is open; details below
  - Late stake: the elections service sent our stake at 2026-12-21T12:00:16Z and kept retrying, but none of the attempts reached the Elector before 13:10:32Z, once the fix for tos issue 664 was on the team validator (coordinator, issue 148, 12:42:56Z and 13:11:02Z). We reported it by direct message at 12:20:13Z. As announced in that message, our watchdog restarted tos-testnet-elections once, at 12:30:32Z (head 111430 at 12:30:01Z); it made no difference, and we reported it at 12:36:58Z.
  - Update to 59ee9e7a, which the coordinator asked of all seats by 2026-12-21 22:00 UTC (#public-test, 13:19:00Z): both services stopped at 13:37:36Z (last head we read: 120915 at 13:37:01Z); validator started again at 13:37:36Z (head 121052 at 13:37:56Z), elections service at 13:38:42Z; reported in issue 148 at 13:46:53Z. No restart of either service since then (journal to 2026-12-23T04:33Z).
  - Uptime in term 1: the public uptime feed of 2026-12-23T04:05Z has ext-03 signed in all 3 assessed samples (2026-12-22 12:00, 16:00 and 20:00 UTC), 0 missed, and the other 4 excused for every seat (exception X2). In our own signer tally (signatures not verified) our signature counted in all 7 samples of the term.
  - Concurrent on the host: two updates of our own monitoring (2026-12-21T17:31Z and 2026-12-22T07:36Z) and Ubuntu package updates (2026-12-22T08:37Z: jq and krb5 libraries); neither TOS service was restarted.

Clock (check-clock.py line and its UTC time): 2026-12-23T04:33:25Z: clock ok: ntpd with 1 selected source, offset -1.409 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
