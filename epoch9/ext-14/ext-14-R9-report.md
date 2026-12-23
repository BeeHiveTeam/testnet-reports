Epoch and node name: epoch 9 (term 9) / ext-14
Public pool address: -1:f1d12e96a11c00cf3c03b03e7dcf5083efa5182bfa4860623a76f7c1ea19f186
Election ID and observed UTC interval: 1797206400; election window 2026-12-13 12:00–22:00Z; term 9 from 2026-12-14 00:00Z to 2026-12-15 00:00Z; observed 2026-12-13 11:45Z to 2026-12-15 00:30Z
Pre-election head, wallet balance, free disk, memory and restarts: 2026-12-13 11:45Z, before the term-9 election: both services active, NRestarts=0, validator memory 8.0 GB (MemoryCurrent=8041336832), free disk 282G of 881G (host-wide), validator data 66G
Stake acceptance (result and public receipt or coordinator reference): PASS: 2026-12-13 12:00:47Z, pool sent 10003.1788215 TOS to the Elector, tx NKpjIRH1e2jT01gQIEcveVMwUI59B8z0Q2/I9sQVuWA= (lt 1636715000003); Elector confirmation 1 TOS, tx 4RaPl9T/v02+8AhtHoP7S1HWBVU4euD0zFtUxq+szZg= (lt 1636715000007)
Handover (result, key-block ID, active term and membership): PASS: term-9 key block 1186555, 2026-12-14 00:00Z, root hash MD/0OFpKsoogG1x1YGJS5CnCFe9uhOlpAj4XrHreGRs=; pool in the term-9 set: the coordinator's review of our R8 (2026-12-14) has ext-14 in the current set (term 9, 19 validators) at block 1204670. Term 9 ended at the next handover at 2026-12-15 00:00Z; our local head advanced through it (read checks below)
Previous stake recovery (result and receipt, if due): PASS, term-8 stake, details below
  - Recovery requested 2026-12-14 12:00:07Z (pool sent 0.196219 TOS to the Elector, tx Heb484AKGtMkgb56+CjI/0xtLTPtF5X9X9nBu7EvgVc=, lt 1847732000003).
  - The Elector paid the pool 10618.028844432 TOS in the same block, tx DWx6l65gFL3yTmcwCmtpGbOCf5aJtDl03G1aIy/FUao= (lt 1847732000007): the 10002.1788215 TOS accepted term-8 stake, the 0.196219 TOS request returned, and 615.653803932 TOS reward. No wallet reconfiguration.
Read check (UTC, successes/20, median/p95, first and last heads): PASS, before and after the 2026-12-15 00:00Z handover at the end of term 9
  - 2026-12-14T23:30:01Z: 20/20, median 0.9 ms, p95 2.2 ms, head 1347153 -> 1347188
  - 2026-12-15T00:30:01Z: 20/20, median 0.8 ms, p95 2.0 ms, head 1354266 -> 1354304
Coordinated load window (if any, host observations before and after): none: no load window was announced to operators for term 9 (2026-12-14)
Incident or unresolved item: no service restart during term 9 (both units NRestarts=0; validator active since 2026-12-07 22:07:18Z, election task since 2026-12-05 06:10:07Z). The election task logged "all chain-rpc endpoints failed" 6 times during term 9 (host syslog), the first at 2026-12-14T00:26:07Z and the last at 23:54:47Z, down from 172 in term 8. No election step failed: the term-8 recovery and the next stake both went through at 12:00Z on 2026-12-14.
Clock (check-clock.py line and its UTC time): clock ok: ntpd with 1 selected source, offset -0.054 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes (checked 2026-12-15 06:57Z)
