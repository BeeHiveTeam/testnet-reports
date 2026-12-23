import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("check_reports", ROOT / "tools" / "check_reports.py")
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)

SEATS = json.loads((ROOT / "seats.json").read_text())["seats"]
GOOD = (ROOT / "TEMPLATE.md").read_text().replace("ext-NN", "ext-04").replace(
    "Public pool address:", "Public pool address: " + SEATS["ext-04"])
GOOD = "\n".join(line if line.split(":", 1)[1].strip() else line + " NOT RUN (example)"
                 for line in GOOD.strip().splitlines()) + "\n"


class ReportChecks(unittest.TestCase):
    def run_check(self, text, name="ext-04-R1-report.md", seat="ext-04"):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / seat / name
            path.parent.mkdir()
            path.write_text(text)
            return check.check_report(path, SEATS)

    def test_complete_report_passes(self):
        self.assertEqual(self.run_check(GOOD), [])

    def test_empty_field_and_missing_field(self):
        self.assertTrue(any("has no value" in e for e in self.run_check(GOOD.replace(" NOT RUN (example)", "", 1))))
        without = "\n".join(l for l in GOOD.splitlines() if not l.startswith("Clock"))
        self.assertTrue(any('missing the line "Clock"' in e for e in self.run_check(without)))

    def test_wrong_pool_name_and_directory(self):
        self.assertTrue(any("pool address" in e for e in self.run_check(GOOD.replace(SEATS["ext-04"], SEATS["ext-05"]))))
        self.assertTrue(self.run_check(GOOD, name="report.md"))
        self.assertTrue(any("directory" in e for e in self.run_check(GOOD, seat="ext-05")))
        self.assertTrue(any("not a seat" in e for e in self.run_check(GOOD, name="ext-19-R1-report.md", seat="ext-19")))

    def test_addresses(self):
        self.assertTrue(any("IP address" in e for e in self.run_check(GOOD + "host 203.0.113.7\n")))
        self.assertTrue(any("IP address" in e for e in self.run_check(GOOD + "host 2001:db8:0:1:0:0:0:7\n")))
        harmless = GOOD + "rpc 127.0.0.1:8081, nginx 1.28.0, 10,002.1788215 TOS at 2026-12-07T12:00:35Z, lt 432938000011\n"
        self.assertEqual(self.run_check(harmless), [])

    def test_secrets(self):
        self.assertTrue(self.run_check(GOOD + "private key: 0123456789abcdef0123\n"))
        self.assertTrue(self.run_check(GOOD + "-----BEGIN OPENSSH PRIVATE KEY-----\n"))
        self.assertTrue(self.run_check(GOOD + " ".join(["abandon"] * 24) + "\n"))

    def test_scope(self):
        self.assertEqual(check.check_scope(["epoch9/ext-04/ext-04-R1-report.md"]), [])
        self.assertEqual(check.check_scope(["epoch10/ext-04/ext-04-R1-report.md"]), [])
        self.assertTrue(check.check_scope(["epoch11/ext-04/ext-04-R1-report.md"]))
        self.assertTrue(check.check_scope(["epoch10/ext-04/ext-04-R1-report.md", "epoch10/ext-05/ext-05-R1-report.md"]))
        self.assertTrue(check.check_scope(["tools/check_reports.py"]))
        self.assertTrue(check.check_scope(["epoch9/ext-04/notes.txt"]))
        self.assertTrue(check.check_scope(["epoch9/ext-04/ext-04-R1-report.md", "epoch9/ext-05/ext-05-R1-report.md"]))


def make_tar(files, kind=None):
    import io
    import tarfile
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w") as tar:
        for name, data in files.items():
            info = tarfile.TarInfo(name)
            info.size = len(data)
            if kind:
                info.type, info.size, data = kind, 0, b""
                info.linkname = "/etc/passwd"
            tar.addfile(info, io.BytesIO(data))
    return buffer.getvalue()


BUNDLE_SEATS = {"ext-04": {"operator_label": "utsa", "github": "Someone"},
                "ext-21": {"operator_label": "nodesafe", "github": None}}
PLAIN = {"manifest.json": b'{"node": "ext-04"}', "record.json": b'{"public_key": "abcd", "addr": "203.0.113.7:30001"}'}


class BundleChecks(unittest.TestCase):
    def run_check(self, data, name="bundle-ext-04.tar", seat="ext-04"):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / seat / name
            path.parent.mkdir()
            path.write_bytes(data)
            return check.check_bundle(path, BUNDLE_SEATS)

    def test_plain_bundle_passes_and_may_hold_an_address(self):
        self.assertEqual(self.run_check(make_tar(PLAIN)), [])
        self.assertEqual(self.run_check(make_tar(PLAIN), name="bundle-ext-04-final.tar"), [])

    def test_name_directory_and_seat(self):
        self.assertTrue(self.run_check(make_tar(PLAIN), name="bundle.tar"))
        self.assertTrue(self.run_check(make_tar(PLAIN), name="bundle-ext-04.tar.gz"))
        self.assertTrue(any("directory" in e for e in self.run_check(make_tar(PLAIN), seat="ext-21")))
        self.assertTrue(any("not a seat" in e for e in self.run_check(
            make_tar(PLAIN), name="bundle-ext-19.tar", seat="ext-19")))

    def test_not_a_tar_empty_and_too_large(self):
        self.assertTrue(any("not a readable" in e for e in self.run_check(b"hello")))
        self.assertTrue(any("empty" in e for e in self.run_check(make_tar({}))))
        big = make_tar({"x": b"0" * (check.MAX_BUNDLE_BYTES + 1)})
        self.assertTrue(any("larger than" in e for e in self.run_check(big)))
        many = make_tar({f"f{i}": b"x" for i in range(check.MAX_BUNDLE_MEMBERS + 1)})
        self.assertTrue(any("more than" in e for e in self.run_check(many)))

    def test_links_and_escaping_paths_are_refused(self):
        import tarfile
        self.assertTrue(any("not a regular file" in e for e in self.run_check(make_tar({"l": b""}, tarfile.SYMTYPE))))
        self.assertTrue(any("relative path" in e for e in self.run_check(make_tar({"../x": b"x"}))))
        self.assertTrue(any("relative path" in e for e in self.run_check(make_tar({"/etc/x": b"x"}))))

    def test_secret_in_a_member_is_refused(self):
        leaked = dict(PLAIN, **{"notes.txt": b"private key: 0123456789abcdef0123456789abcdef"})
        self.assertTrue(any("notes.txt" in e and "secret" in e for e in self.run_check(make_tar(leaked))))
        pem = dict(PLAIN, **{"k": b"-----BEGIN PRIVATE KEY-----"})
        self.assertTrue(any("PEM" in e for e in self.run_check(make_tar(pem))))

    def test_scope_binds_a_bundle_to_the_account_on_record(self):
        mine = ["epoch10/ext-04/bundle-ext-04.tar"]
        self.assertEqual(check.check_scope(mine, BUNDLE_SEATS, "someone"), [])
        self.assertTrue(any("Someone only" in e for e in check.check_scope(mine, BUNDLE_SEATS, "other")))
        self.assertTrue(any("Someone only" in e for e in check.check_scope(mine, BUNDLE_SEATS, None)))
        unknown = ["epoch10/ext-21/bundle-ext-21.tar"]
        self.assertTrue(any("no GitHub account on record" in e for e in check.check_scope(unknown, BUNDLE_SEATS, "x")))
        absent = ["epoch10/ext-19/bundle-ext-19.tar"]
        self.assertTrue(any("no GitHub account on record" in e for e in check.check_scope(absent, BUNDLE_SEATS, "x")))
        both = mine + ["epoch10/ext-21/bundle-ext-21.tar"]
        self.assertTrue(any("one seat" in e for e in check.check_scope(both, BUNDLE_SEATS, "someone")))
        for outside in ("epoch10/seats.json", "epoch10/ext-04/notes.md", "tools/check_reports.py",
                        "epoch10/ext-04/sub/bundle-ext-04.tar"):
            self.assertTrue(check.check_scope([outside], BUNDLE_SEATS, "someone"), outside)
        # Reports keep their rule and need no account.
        self.assertEqual(check.check_scope(["epoch9/ext-04/ext-04-R1-report.md"], BUNDLE_SEATS, "anyone"), [])

    def test_recorded_seats_file(self):
        seats = json.loads((ROOT / "epoch10" / "seats.json").read_text())["seats"]
        self.assertEqual(len(seats), 17)
        for node, entry in seats.items():
            self.assertRegex(node, r"^ext-\d\d$")
            self.assertLessEqual({"operator_label", "github"}, set(entry))
            self.assertLessEqual(set(entry), {"operator_label", "github", "pool"})
            if "pool" in entry:
                self.assertRegex(entry["pool"], r"^-1:[0-9a-f]{64}$")
        pools = [entry["pool"] for entry in seats.values() if "pool" in entry]
        self.assertEqual(len(pools), len(set(pools)))



class RoundReportChecks(unittest.TestCase):
    """Cycle reports of the December 21 round sit beside the seat's bundles."""

    def run_main(self, files, seats):
        import contextlib
        import io
        import sys
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "epoch9").mkdir()
            (root / "epoch10").mkdir()
            (root / "seats.json").write_text(json.dumps({"seats": {}}))
            (root / "epoch10" / "seats.json").write_text(json.dumps({"seats": seats}))
            for name, text in files.items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text)
            out, argv = io.StringIO(), sys.argv
            sys.argv = ["check_reports.py", "--root", str(root), "--seats", str(root / "seats.json")]
            try:
                with contextlib.redirect_stdout(out):
                    status = check.main()
            finally:
                sys.argv = argv
            return status, out.getvalue()

    def test_report_of_a_seat_with_a_pool_on_record(self):
        pool = "-1:" + "ab" * 32
        report = GOOD.replace("ext-04", "ext-07").replace(SEATS["ext-04"], pool)
        seats = {"ext-07": {"github": "someone", "pool": pool}}
        status, out = self.run_main({"epoch10/ext-07/ext-07-R1-report.md": report}, seats)
        self.assertEqual((status, "ok   epoch10/ext-07/ext-07-R1-report.md" in out), (0, True), out)

    def test_wrong_pool_missing_field_and_seat_without_a_pool(self):
        pool = "-1:" + "ab" * 32
        report = GOOD.replace("ext-04", "ext-07").replace(SEATS["ext-04"], pool)
        seats = {"ext-07": {"github": "someone", "pool": "-1:" + "cd" * 32}}
        status, out = self.run_main({"epoch10/ext-07/ext-07-R1-report.md": report}, seats)
        self.assertEqual(status, 1)
        self.assertIn("does not contain the pool address of ext-07", out)
        seats = {"ext-07": {"github": "someone", "pool": pool}}
        without = "\n".join(line for line in report.splitlines() if not line.startswith("Clock"))
        status, out = self.run_main({"epoch10/ext-07/ext-07-R1-report.md": without}, seats)
        self.assertEqual(status, 1)
        self.assertIn('missing the line "Clock"', out)
        status, out = self.run_main({"epoch10/ext-07/ext-07-R1-report.md": report}, {"ext-07": {"github": "someone"}})
        self.assertEqual(status, 1)
        self.assertIn("ext-07 is not a seat", out)

    def test_the_imported_exemption_does_not_reach_this_round(self):
        pool = "-1:" + "ab" * 32
        seats = {"ext-05": {"github": "someone", "pool": pool}}
        status, out = self.run_main({"epoch10/ext-05/ext-05-R1-report.md": "Public pool address: " + pool + "\n"}, seats)
        self.assertEqual(status, 1)
        self.assertIn('missing the line "Clock"', out)

    def test_other_names_in_the_round_directory_are_still_bundles(self):
        seats = {"ext-07": {"github": "someone", "pool": "-1:" + "ab" * 32}}
        status, out = self.run_main({"epoch10/ext-07/notes.md": "x"}, seats)
        self.assertEqual(status, 1)
        self.assertIn("name must be bundle-ext-NN.tar", out)


if __name__ == "__main__":
    unittest.main()
