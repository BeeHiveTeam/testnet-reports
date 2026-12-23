Epoch and node name: Epoch 10, ext-18 (BeeHiveTeam), term 1
Public pool address: -1:a1667cf26b43de1f7e2fa73415f2f2f714a23c9011cc0feece49769e250f0e67
Election ID and observed UTC interval: 1797897600. Term 1 covered 2026-12-22 00:00 to 2026-12-23 00:00 UTC, with onboarding on Dec 21.
Pre-election head, wallet balance, free disk, memory and restarts: PENDING — no timestamped pre-election snapshot available for these fields. We updated the node after onboarding on Dec 21 and confirmed both services were active.
Stake acceptance (result and public receipt or coordinator reference): PASS — 10,002.1788215 test TOS in the Elector. Coordinator confirmation https://github.com/tosnetwork/testnet-reports/issues/148#issuecomment-7914412175
Handover (result, key-block ID, active term and membership): PASS — term 1, our pool was in the 17-member set. MC (-1,8000000000000000,210859), root ytFKX/Mnv8gCDzbI0/kjel+6tRJFnF3AtQCDic1AlTA= file l+b3ERL7wC/A5hd+nEZdaqcA8TE67YqMsgSBn+G0lRY=. Block 210860 references 210859 as its previous key block.
Previous stake recovery (result and receipt, if due): NOT RUN — no previous stake due in term 1.
Read check (UTC, successes/20, median/p95, first and last heads): PENDING — no saved 20-read result located for term 1. We are not counting ordinary head samples as this check.
Coordinated load window (if any, host observations before and after): PENDING — no confirmed term-1 load window or paired measurements in our records.
Incident or unresolved item: During onboarding the service check reported a false timeout (SIGPIPE 141). We verified the stake on chain and did not submit twice. We also resolved a local tosctl port conflict. Details https://github.com/tosnetwork/testnet-reports/issues/148#issuecomment-7914372935
Clock (check-clock.py line and its UTC time): 2026-12-23 15:44 UTC (report preparation, after term 1) — clock ok: ntpd with 1 selected source, offset -1.461 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
