Epoch and node name: epoch 9, ext-05 (ANODE.TEAM), term 11.

Public pool address: -1:2174fa39657ed2d3533f8f598e834ddc4cf4d1d8cb37aab43295838ab1d25e45

Election ID and observed UTC interval: 1797379200, Dec 15 12:00–22:00 UTC. Term 11 ran from Dec 16 00:00 to Dec 17 00:00 UTC. The next election (1797465600) ran Dec 16 12:00–22:00 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: Dec 16 10:24:11 UTC before election 1797465600: validator and elections active, NRestarts 0 and 1 respectively, validator MemoryCurrent 58.76 GiB, 3.4 TiB free. First local read at this snapshot: masterchain head 1581365. No wallet balance was recorded at this snapshot. No local baseline was recorded before election 1797379200.

Stake acceptance (result and public receipt or coordinator reference): PASS. Term-11 Elector acknowledgement on Dec 15 at 12:00:49 UTC, LT 2059470000007, tx b1C1f6BU5iHHzy+TMQMIDOLqaj2k1bXGBOWTTy8bbLE=, confirmed by the coordinator in [PR #82](https://github.com/tosnetwork/testnet-reports/pull/82#issuecomment-7767469303). The term-12 Elector acknowledgement landed on Dec 16 at 12:00:49 UTC, LT 2271647000009, tx H7GzF+B7GiLM0KE8bNaUXFz7rGgLCNo6dgWF6shHFLc=.

Handover (result, key-block ID, active term and membership): PASS. The coordinator confirmed ext-05 in the 19-validator term-11 set in PR #82. Masterchain key block 1511201 at 2026-12-16 00:00 UTC, root N7OFZB3bGypv32s2JKAYiuRd7JrK5XEaUYcHRGg76vU=, file j0EKWzgRq+D/39+0viKtLYuBQ4wc1gPSGoYL50Id3AQ=. The term-12 handover reference is masterchain key block 1670762 at 2026-12-17 00:00 UTC, root f9n9QTi1fnkO1gAmIY1kJ5kmWueavbZpC0zsrQdXEP8=, file r2WE2G5lgSlUykhLclZEqSEe6u00twUV9zhp1QpMPgY=. The coordinator's final election-13 announcement lists ext-05 and states that the set was unchanged from term 12.

Previous stake recovery (result and receipt, if due): PASS. Term-10 stake recovery: 10615.871830930 TOS paid by the Elector to the pool on Dec 16 at 12:00:10 UTC, LT 2271550000009, tx sCO+N8aHu/T9B3DP6QTgU/uQamqKifBp7K2xUN2ruq8=.

Read check (UTC, successes/20, median/p95, first and last heads): PASS. Dec 16 10:24:11 UTC snapshot, during term 11: 20/20 local RPC reads, median 0.70 ms, p95 1.41 ms, masterchain head 1581365 to 1581398, without backward movement. This is the same sample linked as a post-term follow-up in R10.

Coordinated load window (if any, host observations before and after): NOT RUN. No local measurements for a coordinated load window.

Incident or unresolved item: Both services were active in the Dec 16 snapshot. The elections service restart recorded by systemd predates term 11. The coordinator confirmed in PR #82 that it affected no election step in term 10. The cause of that restart remains unverified.

Clock (check-clock.py line and its UTC time): Dec 16 10:24:11 UTC. clock ok: ntpd with 1 selected source, offset +0.049 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
