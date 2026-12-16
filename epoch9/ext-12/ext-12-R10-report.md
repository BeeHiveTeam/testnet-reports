# ext-12 — R10 report

Epoch and node name: epoch 9, ext-12

Public pool address: `-1:16324b18f105d73e5c791984c055269a45405bb799d5950b168024a32063e22f` (same address recorded as the ext-12 public pool address in the accepted R1 report).

Election ID and observed UTC interval: Election ID NOT VERIFIED. Term 10 began at 2026-12-15 00:00 UTC. Exact R10 observation end time NOT RECORDED.

Pre-election head, wallet balance, free disk, memory and restarts: A pre-election snapshot containing all requested fields was NOT RECORDED. The following post-election host snapshot was collected on 2026-12-16 17:27 UTC:
- Root filesystem: 115 GB available.
- `/var/lib/tos` filesystem: 6.1 TB available.
- Memory: 125 GiB total, 112 GiB available.
- Swap: 0.
- The inspected 2026-12-15 election log output contained 900 entries with `failed=false`, 0 with `failed=true`, and no restart/start/stop/exit matches. This is limited to the inspected output and does not establish the absence of all restarts.
- Pre-election head and wallet balance: NOT RECORDED.

Stake acceptance (result and public receipt or coordinator reference): Elector stake acceptance NOT VERIFIED. A stake-related message from the ext-12 validator address was verified as delivered and processed, with its reply subsequently consumed by ext-12. This confirms message delivery and processing, but does not independently prove Elector stake acceptance.
- Message: [public explorer record](https://testnet-explorer.tos.network/message/oMKi9b4PKuQs72RzCbVxcXhq+fV+au4aMM69oLalIz0=)
- Message hash: `a0c2a2f5be0f2ae42cef647309b57171786af9f57e6aee1a30cebda0b6a5233d`
- Explorer timestamp: 2026-12-15 15:01:06 GMT+3 (12:01:06 UTC).
- Value: 10,003.1788215 TOS.
- Sender transaction: `c475117a2b225ba3a0b6dca74ec3a916f3120d556cfe7699a60c9f0c2a0d9f6a` — verified, successful, not aborted or bounced.
- Recipient transaction: `70fea7fdb2be446e93fa5cafb2a8b18f3e34883d2166719cf1637da751cbfdb1` — verified, successful, not aborted or bounced.
- Reply message: `78aab1be5bad866e2730b0f1550fcc8f75e4e60c7d70502b49a7915f418f0443`.
- Reply-consumption transaction: `a32364f9d66e08c8fc5e551c485131d907157323d5b2351dd2486bc29e89b2f5` — verified, successful, not aborted or bounced.
- Elector acceptance receipt or coordinator confirmation: NOT RECORDED.

Handover (result, key-block ID, active term and membership): Dashboard observation for Term 10: 100% (7/7 samples). Overall dashboard observation: 98.31% (58/59), status PENDING. R10 key-block ID and independent proof of active-term membership: NOT RECORDED. Dashboard figures are reported as observations, not as independent chain proof.

Previous stake recovery (result and receipt, if due): NOT VERIFIED. A recovery transaction receipt or coordinator confirmation was NOT RECORDED.

Read check (UTC, successes/20, median/p95, first and last heads): NOT RECORDED. No complete R10 read-check result set with all requested metrics is available.

Coordinated load window (if any, host observations before and after): NOT RECORDED. No complete R10 coordinated-load observation set is available.

Incident or unresolved item: NOT RUN — the available R10 records do not contain a complete incident assessment; the evidence gaps listed below remain unresolved.
- Public pool address and exact Election ID remain unverified.
- Pre-election host snapshot and wallet balance were not recorded.
- Stake-related message delivery and reply processing were verified, but Elector acceptance remains unverified.
- R10 handover key-block and membership evidence remain unrecorded.
- Previous stake recovery evidence remains unverified.
- Complete read-check and coordinated-load results remain unrecorded.
- Dashboard showed Term 10 at 100% (7/7) and overall 98.31% (58/59), PENDING.
- This report records available observations and verified transaction evidence. It does not claim R10 consistency, final PASS status, or reward eligibility.

Clock (check-clock.py line and its UTC time): R10 `check-clock.py` output and its UTC timestamp: NOT RECORDED. At 2026-12-16 17:27:38 UTC, `timedatectl` reported `NTPSynchronized=yes` and `NTP=no`. Operator reports that the host clock remained synchronized from the beginning of the testnet and between checks. The dedicated R10 `check-clock.py` evidence is unavailable. An earlier R3 clock check on 2026-12-08 11:40:47 UTC passed with an offset of +0.034 ms; this is not R10 evidence.
