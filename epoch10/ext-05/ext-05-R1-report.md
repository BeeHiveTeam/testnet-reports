Epoch and node name: epoch 10, ext-05 (ANODE.TEAM), term 1.

Public pool address: -1:6a3f18c2558b314782a72df238fedb0c51513893a1e6f28a58de9e3c7c713058

Election ID and observed UTC interval: Election 1797897600 ran 2026-12-21 12:00–22:00 UTC. Term 1 ran from 2026-12-22 00:00 UTC to 2026-12-23 00:00 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: Before Election 1, observed masterchain head 67895 at 07:35:54 UTC on Dec 21. Onboarding at 07:38:32 UTC reported operator wallet balance 9.994488408 TOS. No complete pre-election disk, memory or restart snapshot was captured. During term 1 at 09:05:03 UTC on Dec 22, available disk was 3.35 TiB, validator RSS was 1.73 GiB, and the validator unit was active with NRestarts=0.

Stake acceptance (result and public receipt or coordinator reference): PASS. Onboarding was completed at Dec 21 07:38 UTC. The Dec 21 13:42:32 UTC elections journal showed 10002.1788215 TOS in the Elector for election 1797897600. The coordinator independently confirmed the stake in https://github.com/tosnetwork/testnet-reports/issues/148#issuecomment-7916130026.

Handover (result, key-block ID, active term and membership): PASS. The coordinator announced that all 17 seats, including ext-05, entered term 1 at 2026-12-22 00:00 UTC with equal voting weight. Masterchain key block 210859 is referenced in the accepted ext-01 report at https://github.com/tosnetwork/testnet-reports/blob/main/epoch10/ext-01/ext-01-R1-report.md. The local Dec 22 sample showed the head advancing under the term-1 set.

Previous stake recovery (result and receipt, if due): NOT RUN. None due in term 1.

Read check (UTC, successes/20, median/p95, first and last heads): PASS. On Dec 22 at 09:05:03 UTC, 20/20 successful local RPC reads, median 0.64 ms, p95 0.85 ms. Masterchain head 263799 to 263830 without backward movement. Head age was 1.71 s at the initial host snapshot.

Coordinated load window (if any, host observations before and after): NOT RUN. No coordinated load-window measurements captured for this report.

Incident or unresolved item: The coordinator-requested upgrade to 59ee9e7ae46a555149181bd5edd7b6f3f1cb98c6 completed before term 1. The validator came back on Dec 21 at 13:49 UTC. The coordinator acknowledged the upgrade and stake acceptance in issue #148.

Clock (check-clock.py line and its UTC time): Dec 22 09:05:03 UTC. clock ok: ntpd with 1 selected source, offset -0.040 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
