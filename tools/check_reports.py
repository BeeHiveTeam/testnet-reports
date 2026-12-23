#!/usr/bin/env python3
"""Check the cycle reports and registration bundles of this repository.

Cycle reports: epoch9/ext-NN/ext-NN-Rn-report.md and, for the round that began
on December 21, epoch10/ext-NN/ext-NN-Rn-report.md.

  check_reports.py --root DIR                    every report and bundle under DIR
  check_reports.py --root DIR --changed FILE     also apply the rules for an
                                                 operator's pull request; FILE
                                                 lists the changed paths,
                                                 NUL-separated
  ... --changed FILE --author LOGIN              and require that LOGIN is the
                                                 GitHub account on record for
                                                 the seat whose bundle changes

Exit status 0 when everything passes, 1 otherwise. Reads files only.
"""

from __future__ import annotations

import argparse
import io
import json
import re
import sys
import tarfile
from pathlib import Path

EPOCH_DIR = "epoch9"
NAME = re.compile(r"^(ext-\d\d)-R([1-9]|1[0-9])-report\.md$")
MAX_BYTES = 64 * 1024

# The December 21 round: registration bundles, one tar per seat and stage, and
# the seat's cycle reports, in the same directory.
BUNDLE_DIR = "epoch10"
REPORT_DIRS = (EPOCH_DIR, BUNDLE_DIR)
BUNDLE = re.compile(r"^bundle-(ext-\d\d)(-final)?\.tar$")
MAX_BUNDLE_BYTES = 512 * 1024
MAX_BUNDLE_MEMBERS = 64

FIELDS = (
    "Epoch and node name:",
    "Public pool address:",
    "Election ID and observed UTC interval:",
    "Pre-election head, wallet balance, free disk, memory and restarts:",
    "Stake acceptance",
    "Handover",
    "Previous stake recovery",
    "Read check",
    "Coordinated load window",
    "Incident or unresolved item:",
    "Clock",
)

# Reports received by direct message before this repository existed, kept as sent.
IMPORTED = frozenset({
    "ext-05-R1-report.md", "ext-05-R2-report.md", "ext-18-R1-report.md",
})

IPV4 = re.compile(r"(?<![\d.])(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})(?![\d.])")
IPV6 = re.compile(r"(?<![0-9A-Fa-f:])(?:[0-9A-Fa-f]{1,4}:){4,7}[0-9A-Fa-f]{1,4}(?![0-9A-Fa-f:])")
SECRET_LABEL = re.compile(
    r"(private[ _-]?key|secret|mnemonic|seed[ _-]?phrase|password|passphrase|api[ _-]?key|token)"
    r"\s*[:=]\s*\S{8,}", re.IGNORECASE)
PEM = re.compile(r"-----BEGIN [A-Z ]+-----")
WORDS = re.compile(r"^(?:[a-z]{3,8}\s+){11,23}[a-z]{3,8}$")


def find_addresses(text: str) -> list[str]:
    found = []
    for match in IPV4.finditer(text):
        parts = [int(p) for p in match.groups()]
        if all(p <= 255 for p in parts) and parts[0] not in (0, 127):
            found.append(match.group(0))
    found.extend(m.group(0) for m in IPV6.finditer(text))
    return found


def find_secrets(text: str) -> list[str]:
    found = []
    for number, line in enumerate(text.splitlines(), 1):
        if PEM.search(line):
            found.append(f"line {number}: a PEM block")
        if SECRET_LABEL.search(line):
            found.append(f"line {number}: a labelled secret value")
        if WORDS.match(line.strip()):
            found.append(f"line {number}: looks like a mnemonic")
    return found


def check_report(path: Path, seats: dict[str, str], imported: frozenset[str] = IMPORTED) -> list[str]:
    errors = []
    match = NAME.match(path.name)
    if not match:
        return [f"{path.name}: name must be ext-NN-Rn-report.md, n = the term the report covers"]
    seat = match.group(1)
    if path.parent.name != seat:
        errors.append(f"file for {seat} is in the directory of {path.parent.name}")
    if seat not in seats:
        return errors + [f"{seat} is not a seat of this epoch"]
    raw = path.read_bytes()
    if len(raw) > MAX_BYTES:
        errors.append(f"larger than {MAX_BYTES} bytes")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        return errors + ["not UTF-8 text"]
    if not text.strip():
        return errors + ["empty"]
    if seats[seat].lower() not in text.lower():
        errors.append(f"does not contain the pool address of {seat}")
    if path.name not in imported:
        lines = [line.strip() for line in text.splitlines()]
        for field in FIELDS:
            values = [line.split(":", 1)[1].strip() for line in lines
                      if line.startswith(field) and ":" in line]
            if not values:
                errors.append(f'missing the line "{field}"')
            elif not any(values):
                errors.append(f'the line "{field}" has no value (write NOT RUN and the reason)')
    for address in find_addresses(text):
        errors.append(f"contains an IP address ({address}); remove it, this repository is public")
    errors.extend(find_secrets(text))
    return errors


def check_bundle(path: Path, seats: dict[str, dict]) -> list[str]:
    """A registration bundle: the seat's own tar, small, plain files, no secret in it.

    Whether the bundle is accepted is the coordinator's intake, not this check."""
    match = BUNDLE.match(path.name)
    if not match:
        return [f"{path.name}: name must be bundle-ext-NN.tar or bundle-ext-NN-final.tar"]
    seat, errors = match.group(1), []
    if path.parent.name != seat:
        errors.append(f"bundle of {seat} is in the directory of {path.parent.name}")
    if seat not in seats:
        return errors + [f"{seat} is not a seat of this round"]
    raw = path.read_bytes()
    if len(raw) > MAX_BUNDLE_BYTES:
        return errors + [f"larger than {MAX_BUNDLE_BYTES} bytes"]
    try:
        with tarfile.open(fileobj=io.BytesIO(raw), mode="r:") as tar:
            members = tar.getmembers()
            if not members:
                errors.append("an empty archive")
            if len(members) > MAX_BUNDLE_MEMBERS:
                return errors + [f"more than {MAX_BUNDLE_MEMBERS} files"]
            for member in members:
                name = member.name
                if not member.isfile():
                    errors.append(f"{name}: not a regular file")
                    continue
                if name.startswith("/") or ".." in Path(name).parts:
                    errors.append(f"{name}: not a plain relative path")
                    continue
                if member.size > MAX_BUNDLE_BYTES:
                    errors.append(f"{name}: larger than {MAX_BUNDLE_BYTES} bytes")
                    continue
                handle = tar.extractfile(member)
                data = handle.read() if handle else b""
                try:
                    text = data.decode("utf-8")
                except UnicodeDecodeError:
                    continue
                errors.extend(f"{name}: {found}" for found in find_secrets(text))
    except (tarfile.TarError, EOFError, OSError):
        errors.append("not a readable uncompressed tar archive")
    return errors


def check_scope(changed: list[str], bundle_seats: dict[str, dict] | None = None,
                author: str | None = None) -> list[str]:
    """Rules for an operator's pull request: one seat, its reports or its bundles only.

    A bundle is taken only from the GitHub account on record for its seat."""
    errors, seats = [], set()
    for name in changed:
        parts = Path(name).parts
        if len(parts) == 3 and parts[0] in REPORT_DIRS and NAME.match(parts[2]):
            seats.add(parts[1])
        elif len(parts) == 3 and parts[0] == BUNDLE_DIR and BUNDLE.match(parts[2]):
            seats.add(parts[1])
            if bundle_seats is not None:
                recorded = (bundle_seats.get(parts[1]) or {}).get("github")
                if not recorded:
                    errors.append(f"{parts[1]} has no GitHub account on record: post your GitHub "
                                  "username in the validators channel on Discord, from the "
                                  "Discord account you applied with")
                elif (author or "").lower() != recorded.lower():
                    errors.append(f"bundles of {parts[1]} are taken from the GitHub account "
                                  f"{recorded} only (this pull request is from {author or 'unknown'})")
        else:
            errors.append(f"{name}: an operator's pull request may only add or change "
                          f"{EPOCH_DIR}/ext-NN/ext-NN-Rn-report.md, "
                          f"{BUNDLE_DIR}/ext-NN/ext-NN-Rn-report.md or "
                          f"{BUNDLE_DIR}/ext-NN/bundle-ext-NN.tar (or -final.tar)")
    if len(seats) > 1:
        errors.append(f"one pull request, one seat (found {', '.join(sorted(seats))})")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--seats", type=Path, default=Path(__file__).resolve().parent.parent / "seats.json")
    parser.add_argument("--changed", type=Path, help="NUL-separated list of the paths a pull request changes")
    parser.add_argument("--author", help="the GitHub login of the pull request's author")
    args = parser.parse_args()

    seats = json.loads(args.seats.read_text())["seats"]
    # Seats and accounts come from the checker's own checkout, never from the pull request.
    bundle_seats_file = args.seats.parent / BUNDLE_DIR / "seats.json"
    bundle_seats = json.loads(bundle_seats_file.read_text())["seats"] if bundle_seats_file.is_file() else {}
    # A seat of the December 21 round can report once its pool is on record.
    round_pools = {seat: record["pool"] for seat, record in bundle_seats.items()
                   if isinstance(record, dict) and record.get("pool")}
    failures = 0
    if args.changed:
        changed = [name for name in args.changed.read_bytes().decode("utf-8", "replace").split("\0") if name]
        for error in check_scope(changed, bundle_seats, args.author):
            print(f"FAIL {error}")
            failures += 1
    reports = sorted((args.root / EPOCH_DIR).glob("ext-*/*"))
    for path in reports:
        if not path.is_file() or path.is_symlink():
            print(f"FAIL {path.relative_to(args.root)}: not a regular file")
            failures += 1
            continue
        errors = check_report(path, seats)
        for error in errors:
            print(f"FAIL {path.relative_to(args.root)}: {error}")
        failures += len(errors)
        if not errors:
            print(f"ok   {path.relative_to(args.root)}")
    bundles = sorted((args.root / BUNDLE_DIR).glob("ext-*/*"))
    for path in bundles:
        if not path.is_file() or path.is_symlink():
            print(f"FAIL {path.relative_to(args.root)}: not a regular file")
            failures += 1
            continue
        if NAME.match(path.name):
            errors = check_report(path, round_pools, imported=frozenset())
        else:
            errors = check_bundle(path, bundle_seats)
        for error in errors:
            print(f"FAIL {path.relative_to(args.root)}: {error}")
        failures += len(errors)
        if not errors:
            print(f"ok   {path.relative_to(args.root)}")
    print(f"{len(reports) + len(bundles)} files checked, {failures} problems")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
