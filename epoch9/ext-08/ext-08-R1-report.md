Epoch and node name: epoch 9, ext-08 (NLZ), term 1
Public pool address: -1:e9c210dbf288f9c7d5c0648f69596b5aeaff6f40f064e8fa67a2c684bc370465
Election ID and observed UTC interval: 1796515200; election Dec 5, 12:00–22:00 UTC; term Dec 6 00:00 to Dec 7 00:00 UTC.
Pre-election head, wallet balance, free disk, memory and restarts: PENDING exact historical snapshot verification; operator wallet was approximately 9.9945 TOS after onboarding. Exact pre-election head, disk, memory and restart count not verified in the available extracts.
Stake acceptance (result and public receipt or coordinator reference): PASS; 10002.1788215 TOS, first election accepted according to the coordinator's all-20-validator result.
Handover (result, key-block ID, active term and membership): PASS with incident; elected in term 1. Key block 189446, root hash +GAB8noaHMWMpQ6J3nqaD3GAk/e8r3+NolTv0FRYeQM= (coordinator reference).
Previous stake recovery (result and receipt, if due): NOT RUN; not due in term 1.
Read check (UTC, successes/20, median/p95, first and last heads): NOT RUN; formal benchmark not recorded.
Coordinated load window (if any, host observations before and after): NOT RUN; no recorded load test.
Incident or unresolved item: Basechain voting blocked by signing-ledger fence (tosnetwork/tos#576). Coordinator-approved workaround applied on Dec 6; ledger backed up, validator restarted, elections remained active. New fence at MC block 212356 at 05:00:41 UTC; both lineages present. Basechain signatures resumed at 05:09:12 and 05:13:21 UTC (sessions 421 and 422).
Clock (check-clock.py line and its UTC time): Dec 7 approximately 13:56 UTC (follow-up, after term 1): clock ok: ntpd with 1 selected source, offset -0.161 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes. Term-1 clock line not available in retained extracts.
