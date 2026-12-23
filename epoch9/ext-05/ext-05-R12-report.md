Epoch and node name: epoch 9, ext-05 (ANODE.TEAM), term 12.

Public pool address: -1:2174fa39657ed2d3533f8f598e834ddc4cf4d1d8cb37aab43295838ab1d25e45

Election ID and observed UTC interval: 1797465600, Dec 16 12:00–22:00 UTC. Term 12 ran from Dec 17 00:00 to Dec 18 00:00 UTC. The next election (1797552000) ran Dec 17 12:00–22:00 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: Dec 16 10:24:11 UTC, before election 1797465600: masterchain head 1581365 from the first read, 3.4 TiB free, validator MemoryCurrent 58.76 GiB. The validator and elections service were active with NRestarts 0 and 1 respectively. Operator wallet balance was not sampled. No local resource baseline is available before election 1797552000.

Stake acceptance (result and public receipt or coordinator reference): PASS. Term-12 Elector acknowledgement on Dec 16 at 12:00:49 UTC, LT 2271647000009, tx H7GzF+B7GiLM0KE8bNaUXFz7rGgLCNo6dgWF6shHFLc=. The term-13 Elector acknowledgement landed on Dec 17 at 12:00:49 UTC, LT 2484475000007, tx uakJVSuTFvyMP/GqEKmkJYcRfSZAJo1vXvB7/B73F74=.

Handover (result, key-block ID, active term and membership): PASS. Masterchain key block for term 12 was 1670762 at 2026-12-17 00:00 UTC, root f9n9QTi1fnkO1gAmIY1kJ5kmWueavbZpC0zsrQdXEP8=, file r2WE2G5lgSlUykhLclZEqSEe6u00twUV9zhp1QpMPgY=. The term-13 handover reference is masterchain key block 1842341 at 2026-12-18 00:00 UTC, root qa2TvtSMJ5NvuyaR8OtqIzeXHQQRIFWwUCOkJmVz9yk=, file 2xLMpi3WrD6n3MKGunIW7IMSBRWbz/verD8xUZ06hzQ=. The coordinator's final election-13 announcement lists ext-05 in the final 18-validator set and confirms it was unchanged from term 12.

Previous stake recovery (result and receipt, if due): PASS. Term-11 stake recovery: 10610.297054939 TOS paid by the Elector to the pool on Dec 17 at 12:00:09 UTC, LT 2484376000007, tx pIfPvhcs1cfBqzaL733waSzwRY/R3KtGiNF4YFcCgUE=. Follow-up after term 12: the Elector paid 10670.437499574 TOS to the pool on Dec 18 at 12:00:39 UTC, LT 2696014000007, tx +K2qdJEXUay2kQr+5RGhmsMT6cAnJgZ4yUakNKhr+oc=.

Read check (UTC, successes/20, median/p95, first and last heads): PENDING. No 20-request local benchmark was captured for term 12. The Dec 16 sample belongs to term 11 and is recorded in R11.

Coordinated load window (if any, host observations before and after): NOT RUN. No local measurements for a coordinated load window.

Incident or unresolved item: After term 12, on Dec 18 by 07:58:37 UTC, new stakes were disabled for ext-05 during the scheduled wrap-up window. Only the elections service was restarted. Both services were active, and the election log reported no active elections at 07:58:37 and 07:59:17 UTC.

Clock (check-clock.py line and its UTC time): PENDING for term 12. The Dec 16 pre-election reference was recorded at 10:24:11 UTC. clock ok: ntpd with 1 selected source, offset +0.049 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
