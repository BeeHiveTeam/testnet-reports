# TOS public testnet: operator cycle reports and registration bundles

Validator operators of the TOS public testnet file their cycle reports here, one
file per seat and term. The coordinator checks each report against the chain and
merges it. Reports count toward the acceptance items in
[REWARD-ACCEPTANCE](https://github.com/tosnetwork/tos-ops/blob/main/testnet/REWARD-ACCEPTANCE-20261205.md).

## File name

```text
epoch10/ext-NN/ext-NN-Rn-report.md     the round that began on 2026-12-21
epoch9/ext-NN/ext-NN-Rn-report.md      the round before it
```

`ext-NN` is your seat. `n` is the **term the report covers**: `R1` for term 1
(Epoch 10: the term that began 2026-12-22 00:00 UTC; Epoch 9: 2026-12-06), `R2` for term 2, and so on. It is not the number of an acceptance
item. Example: `epoch9/ext-05/ext-05-R2-report.md`.

One file per seat and term, so names never collide. To correct a report, open a
new pull request that changes the same file.

## What to write

Copy [TEMPLATE.md](TEMPLATE.md), keep every line, and fill each one in. Use
`PASS`, `FAIL`, `PENDING` or `NOT RUN`, with the reason for a pending or skipped
check. The lines are the ones in the
[test plan](https://github.com/tosnetwork/tos-ops/blob/main/testnet/ANNOUNCEMENT-20261205.md#send-one-report-per-observed-cycle),
plus the clock line.

[EXAMPLE.md](EXAMPLE.md) shows two filled-in reports. Three rules the check
enforces:

- every template line stays, with its value on the same line after the colon;
- the pool address is written as `-1:` followed by its 64 hex digits;
- a line you cannot fill says `NOT RUN` and the reason (for example
  `NOT RUN: none due in the first term`). It is never left empty.

Identify your validator by its node name (`ext-NN`), which is public. The host
name of your server is not, and stays out of the report.

## How to submit

In the browser, no git needed:

1. Open this repository, choose **Add file → Create new file**.
2. Type the full path as the name, for example `epoch9/ext-05/ext-05-R3-report.md`.
3. Paste your report, then **Commit changes → Propose changes → Create pull request**.
   GitHub makes the fork for you.

Or with git: fork, add the file, push, open a pull request against `main`.

One pull request holds the reports of one seat. Reports for several terms of the
same seat may go together.

## Epoch 10 registration bundles

Operators with a seat in the December 21, 2026 round submit their registration
bundle here, by pull request. This replaces sending the file by direct message.

1. Build the bundle on your host as the setup instructions say. It is one file,
   `bundle-ext-NN.tar` (later `bundle-ext-NN-final.tar`), about 20 KB.
2. Add it as `epoch10/ext-NN/bundle-ext-NN.tar`, with your own node name, and open
   a pull request against `main`. In the browser: **Add file → Upload files**
   inside `epoch10/ext-NN/` (type the path once with **Create new file** if the
   directory does not exist yet), then **Propose changes → Create pull request**.
3. Put the output of `sha256sum bundle-ext-NN.tar` in the pull request
   description.

The pull request must come from the GitHub account on record for your seat in
[epoch10/seats.json](epoch10/seats.json): the account that filed your Epoch 9
reports. If your seat shows `null` there, post your GitHub username in the
validators channel on Discord, from the Discord account you applied with, and
wait for the coordinator to record it.

The coordinator runs the intake on the file and answers in the pull request:
accepted, or what to fix. For a correction, add the new file to the same pull
request (same name). The time of the commit that carries the accepted file is
the submission time; the deadlines are in the setup instructions.

**The bundle becomes public.** It holds your node name and label, the preflight
result of your host (CPU flags, memory, free disk), your host's public IPv4
address and port, the build checksums, your operator wallet's public address,
your pool and your public consensus key and ADNL id. It holds no key, seed,
mnemonic, vault file or password; the tool that builds it refuses to pack
anything that looks like one, and the check here looks again. List it before
you upload: `tar -tvf bundle-ext-NN.tar`.

## This repository is public

Do not put in a report:

- an IP address of any host (yours or anyone else's); a registration bundle is
  the one exception, it carries your validator's public address;
- a key, seed, mnemonic, password or token, or any part of a vault;
- host names, provider account details or anything else you would not post in a
  public channel.

Pool addresses, election IDs, block IDs, transaction hashes and logical times are
public chain data and belong in the report. If an incident needs private details,
write the public summary here and send the rest to the coordinator by direct
message.

## What happens to a pull request

1. An automatic check runs in a few seconds: file name and location, the pool
   address of the seat, every template line filled in, no IP address or secret.
   It tells you what to fix. A first pull request from a new account may wait for
   the coordinator to start the check.
2. The coordinator compares the report with the chain (stake, handover key block,
   membership, stake recovery receipts) and writes the result as a comment.
3. A report that agrees with the chain is merged. Otherwise the comment says what
   differs, and you update the same pull request.

A merged report means "received and consistent with the chain". Whether a seat
meets the acceptance criteria is decided at the end of the test, from all its
reports and the coordinator's own records.

[epoch10/STATUS.md](epoch10/STATUS.md) and [epoch9/STATUS.md](epoch9/STATUS.md) list the reports received so far.

## For maintainers

```sh
python3 -m unittest discover -s tests
python3 tools/check_reports.py --root .
```

`seats.json` maps each seat to its pool address. The workflow runs the checker
from `main` on the pull request's files, which are read, never executed. A pull
request can still change the workflow file itself, so before merging look at the
list of changed files: an operator's pull request touches only its own
`epoch9/ext-NN/` or `epoch10/ext-NN/` directory.

`epoch10/seats.json` holds, per seat of the December 21 round, the operator
label and the GitHub account its bundles are taken from. The check refuses a
bundle from any other account, and a bundle that is not a small plain tar of
regular files. Whether a bundle is accepted is the coordinator's intake
(`testnet-coordinator.py intake` in tos-ops), not this check.
