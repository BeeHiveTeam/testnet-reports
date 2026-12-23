Epoch and node name: epoch 9, ext-20 (term 4)

Public pool address: -1:7c3228a41cef5e4a5f8b3ac87ebf4ba880e89574a34d719848fa4a89a4ac6aed

Election ID and observed UTC interval: 1796774400; election December 8, 2026, 12:00–22:00 UTC; term 4 from December 9 00:00 UTC to December 10 00:00 UTC. Next election ID: 1796860800.

Pre-election head, wallet balance, free disk, memory and restarts: PENDING. Immediate pre-election snapshot unavailable. Retained observation on December 9 at 16:51:42 UTC: MC head 560925, free disk 522.76 GiB, validator and elections services active, zero automatic validator restarts.

Stake acceptance (result and public receipt or coordinator reference): PASS by coordinator confirmation of ext-20 membership in term 4. The testnet explorer displayed an active stake of 10002.1788215 TOS. Exact transaction receipt remains pending verification. Election 5 also completed successfully, with ext-20 included in the announced set of 18 validators.

Handover (result, key-block ID, active term and membership): PASS. Term 4 masterchain key block 451606 at 2026-12-09 00:00:01 UTC, root hash Kk8gRMiGBrHeKCOKHYGUurjNeX+qQvszNJH1YsTU6S4=. Membership confirmed by the coordinator and testnet explorer. The subsequent term-5 handover key block was 606551 at 2026-12-10 00:00:01 UTC, root hash QYCOB3W3BHNz1pEZS/PyNRyThPKXK1TyUsMmat7AvUg=. ext-20 membership in term 5 was confirmed by the coordinator.

Previous stake recovery (result and receipt, if due): PENDING. Exact term-3 recovery transaction requires coordinator verification. Successful subsequent election confirmed.

Read check (UTC, successes/20, median/p95, first and last heads): PASS. December 9 at 16:51:42 UTC: 20/20 successful RPC requests, median 0.71 ms, p95 0.90 ms, MC heads 560925 -> 560960. No backward head movement. This was an in-term read check, not a paired pre/post-handover benchmark.

Coordinated load window (if any, host observations before and after): NOT RUN. No scheduled coordinated load-window results recorded for this term.

Incident or unresolved item: The previously documented network-path issue continued during term 4. The coordinator subsequently reported approximately 42% missed leader slots during this term. The validator remained operational and continued participating in elections. No additional configuration changes or validator restarts were performed according to the retained service observations. The incident remains under investigation with the coordinator.

Clock (check-clock.py line and its UTC time): 2026-12-09 16:51:42 UTC: clock ok: ntpd with 1 selected source, offset +0.028 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes.
