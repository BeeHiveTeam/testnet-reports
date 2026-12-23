Epoch and node name: epoch 9, ext-05 (ANODE.TEAM), term 10.

Public pool address: -1:2174fa39657ed2d3533f8f598e834ddc4cf4d1d8cb37aab43295838ab1d25e45

Election ID and observed UTC interval: Election 1797292800 on Dec 14, 12:00–22:00 UTC. Term 10 ran from Dec 15 00:00 to Dec 16 00:00 UTC. Election 1797379200 for term 11 ran on Dec 15, 12:00–22:00 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: Dec 14 08:06:49 UTC, before election 1797292800: masterchain head 1243842, operator wallet 29.844774541 TOS, 3.4 TiB free, validator MemoryCurrent 57.84 GiB. After the term, on Dec 16 10:24:11 UTC, both services were active, 3.4 TiB free, validator MemoryCurrent 58.76 GiB. Validator NRestarts=0 and elections NRestarts=1 at both snapshots.

Stake acceptance (result and public receipt or coordinator reference): PASS. The coordinator confirmed term-10 stake acceptance in [PR #73](https://github.com/tosnetwork/testnet-reports/pull/73). The Elector acknowledged it on Dec 14 at 12:00:50 UTC, LT 1847837000007, tx yPNrASSEJIVp0aQavfHt0H7eldtIg+fKI2qNAcXCcks=. The term-11 acknowledgement arrived on Dec 15 at 12:00:49 UTC, LT 2059470000007, tx b1C1f6BU5iHHzy+TMQMIDOLqaj2k1bXGBOWTTy8bbLE=.

Handover (result, key-block ID, active term and membership): PASS for term 10. The coordinator confirmed ext-05 membership in the 19-validator set and masterchain key block 1350587 at Dec 15 00:00:00 UTC, root hash bRvX1iTdza94nAJdvrjkrBWEt7i3zWcjYalqH5QFNbw=. Term-11 handover reference from the [ext-04 R10 report](https://github.com/tosnetwork/testnet-reports/blob/main/epoch9/ext-04/ext-04-R10-report.md): masterchain key block 1511201 at Dec 16 00:00:00 UTC, root hash N7OFZB3bGypv32s2JKAYiuRd7JrK5XEaUYcHRGg76vU=, file hash j0EKWzgRq+D/39+0viKtLYuBQ4wc1gPSGoYL50Id3AQ=. Individual term-11 membership: PENDING coordinator verification.

Previous stake recovery (result and receipt, if due): PASS. On Dec 15 at 12:00:10 UTC, the Elector paid 10626.437231126 TOS to the pool, LT 2059373000007, tx LIKBaCSKgHZK9DSlAiBOuiY4K/BjGErdUoWAenc/WoA=.

Read check (UTC, successes/20, median/p95, first and last heads): PASS. Post-term follow-up starting Dec 16 10:24:11 UTC: 20/20 successful local RPC reads, median 0.70 ms, p95 1.41 ms, masterchain head 1581365 to 1581398 with no backward movement. No handover-time benchmark available.

Coordinated load window (if any, host observations before and after): NOT RUN. No local load-window measurements available for this report.

Incident or unresolved item: As of the Dec 16 snapshot, systemd recorded the validator main process start at Dec 12 06:23:39 UTC and the elections main process start at Dec 12 06:24:09 UTC. The elections restart therefore predates term 10. Its cause remains unverified.

Clock (check-clock.py line and its UTC time): Dec 16 10:24:11 UTC, post-term follow-up. clock ok: ntpd with 1 selected source, offset +0.049 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
