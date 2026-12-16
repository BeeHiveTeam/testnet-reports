# Filled-in examples

Two examples of a report that passes the automatic check. Values in angle
brackets are placeholders: replace each with your own value and remove the
brackets. Keep every line of [TEMPLATE.md](TEMPLATE.md), and write the value on
the same line, after the colon.

## A first term (R1)

Nothing was due for recovery yet and no load window was announced, so those
lines say `NOT RUN` with the reason.

```text
Epoch and node name: epoch 9, ext-NN
Public pool address: -1:<64 hex digits of your pool address>
Election ID and observed UTC interval: <election ID>, observed <YYYY-MM-DD HH:MM> to <YYYY-MM-DD HH:MM> UTC
Pre-election head, wallet balance, free disk, memory and restarts: head <seqno> at <HH:MM> UTC, operator wallet <N> TOS, <N> GB free on /var/lib/tos, validator memory <N> GB, 0 restarts
Stake acceptance (result and public receipt or coordinator reference): PASS. Stake of <amount> TOS sent <YYYY-MM-DD HH:MM:SS> UTC, transaction LT <logical time>; the elections journal shows "stake found in elector" for this election ID
Handover (result, key-block ID, active term and membership): PASS. Pool is in the set that took office <YYYY-MM-DD> 00:00 UTC, per the coordinator's handover confirmation of <date>
Previous stake recovery (result and receipt, if due): NOT RUN: none due in the first term
Read check (UTC, successes/20, median/p95, first and last heads): PASS. <HH:MM> UTC, 20/20, median <N> ms, p95 <N> ms, heads <first seqno> to <last seqno>
Coordinated load window (if any, host observations before and after): NOT RUN: no window announced this term
Incident or unresolved item: none
Clock (check-clock.py line and its UTC time): clock ok: <the line the script printed>, at <HH:MM> UTC
```

## A later term, with something missing

A stake came back, and the read check was not taken. A line you cannot fill
says `NOT RUN` and why. Do not leave it empty and do not guess.

```text
Epoch and node name: epoch 9, ext-NN
Public pool address: -1:<64 hex digits of your pool address>
Election ID and observed UTC interval: <election ID>, observed <YYYY-MM-DD HH:MM> to <YYYY-MM-DD HH:MM> UTC
Pre-election head, wallet balance, free disk, memory and restarts: head <seqno> at <HH:MM> UTC, operator wallet <N> TOS, <N> GB free on /var/lib/tos, validator memory <N> GB, 0 restarts
Stake acceptance (result and public receipt or coordinator reference): PASS. Stake of <amount> TOS sent <YYYY-MM-DD HH:MM:SS> UTC, transaction LT <logical time>
Handover (result, key-block ID, active term and membership): PASS. Pool is in the set that took office <YYYY-MM-DD> 00:00 UTC, per the coordinator's handover confirmation of <date>
Previous stake recovery (result and receipt, if due): PASS. <amount> TOS returned to the pool <YYYY-MM-DD HH:MM:SS> UTC, transaction LT <logical time>
Read check (UTC, successes/20, median/p95, first and last heads): NOT RUN: not taken this term
Coordinated load window (if any, host observations before and after): NOT RUN: no window announced this term
Incident or unresolved item: Validator restarted once at <HH:MM> UTC after a host reboot; it was back at the head within <N> minutes
Clock (check-clock.py line and its UTC time): clock ok: <the line the script printed>, at <HH:MM> UTC
```

## Which stake belongs to which report

The report for term `n` covers the stake that elected you for term `n`. That
stake is sent in the election window on the day **before** the term starts. A
stake you send during term `n` is for term `n + 1` and belongs in the next
report. The election ID is the UTC start of the term as a Unix time, so it tells
you which term a stake is for.
