"""Run a disposable unittest project across independent verification sessions."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile

SETUP = Path(__file__).resolve().parents[1] / "scripts/setup.py"
CHECK = ".git/candice/check.py"
TASK = "ONG-17"
NOTE = Path(".candice/local/ONG-17.json")
OLD = """def shipping(area, amount):
    free = area == "regular" and amount > 100000
    return 0 if free else 10000
"""
FIXED = OLD.replace("> 100000", ">= 100000")
BUG = FIXED.replace(">= 100000", ">= 100000 or amount >= 150000")
TESTS = '''from pathlib import Path
import unittest
from shipping import shipping


class Base(unittest.TestCase):
    pass


class Shipping(Base):
    def test_above(self):
        self.assertEqual(shipping("regular", 100001), 0)

    def test_below(self):
        self.assertGreater(shipping("regular", 99999), 0)

    def test_boundary(self):
        self.assertEqual(shipping("regular", 100000), 0)

    def test_special(self):
        self.assertGreater(shipping("special", 100001), 0)

    def test_remote(self):
        if not Path("remote.ready").exists():
            self.skipTest("fixture unavailable")
        self.assertGreater(shipping("special", 150000), 0)
'''
R1 = ["init", TASK, "--keep", "test_above", "--keep", "test_below"]
R2 = ["revise", TASK, "--scope", "Standard shipping is free from IDR 100,000. Special zones still pay.",
      "--change", "test_boundary", "--keep", "test_special", "--keep", "test_remote"]


def create(root):
    root.mkdir(parents=True, exist_ok=False)
    (root / "shipping.py").write_text(OLD)
    (root / "tests").mkdir()
    (root / "tests/test_shipping.py").write_text(TESTS)
    for args in (["init", "-q", "--template="], ["add", "."],
                 ["-c", "user.name=Candice Test", "-c", "user.email=demo@example.invalid",
                  "commit", "-qm", "Sample shipping project"]):
        subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)


def enroll(root, *args):
    return subprocess.run([sys.executable, "-I", "-B", str(SETUP), *args], cwd=root,
                          check=True, capture_output=True, text=True).stdout


def call(root, host, basis=None, save=False, task=TASK):
    args = [sys.executable, "-I", "-B", CHECK, "verify" if basis else "inspect",
            "--host", host, "--task", task]
    if basis:
        args += ["--basis", basis]
    if save:
        args.append("--save")
    result = subprocess.run(args, cwd=root, capture_output=True, timeout=150)
    report = json.loads(result.stdout)
    code = {"Verified": 0, "Failed": 1, "Blocked": 2, "Partial": 3}[report["status"]]
    if result.returncode != (4 if report["save"] in ("conflict", "error") else code):
        raise RuntimeError("Inconsistent CLI response")
    return report


def cycle(root, sender, receiver):
    last_run = None

    def check(host, expected, first):
        nonlocal last_run
        start = call(root, host)
        if start["status"] != "Partial" or start["next_case"] != first:
            raise RuntimeError(start)
        if start["run"] is not None or start["history"].get("id") != last_run:
            raise RuntimeError("Session history was not recovered correctly")
        result = call(root, host, start["basis"], True)
        if result["status"] != expected or result["save"] != "saved":
            raise RuntimeError(result)
        if result["run"]["results"][0]["id"] != first:
            raise RuntimeError("Unexpected first measurement")
        last_run = result["run"]["id"]
        print(host, f"r{start['revision']}", first, result["status"], result["run"]["id"])

    create(root)
    enroll(root, *R1)
    check(sender, "Verified", "CASE-1")
    enroll(root, *R2)
    check(sender, "Failed", "CASE-3")
    (root / "shipping.py").write_text(BUG)
    check(sender, "Partial", "CASE-3")
    (root / "remote.ready").touch()
    check(receiver, "Failed", "CASE-5")
    (root / "shipping.py").write_text(FIXED)
    check(receiver, "Verified", "CASE-5")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--init", type=Path, help="Prepare a new project for manual host tests")
    modes.add_argument("--cross-host", action="store_true", help="Exercise both host labels offline")
    args = parser.parse_args()
    if args.init:
        create(args.init)
        print(enroll(args.init, *R1), enroll(args.init, *R2), sep="")
        print(args.init.resolve())
    else:
        print("Protocol test only. No model sessions.")
        with tempfile.TemporaryDirectory(prefix="candice-mvp-") as folder:
            pairs = (("claude-code", "codex"), ("codex", "claude-code")) if args.cross_host else (("codex", "codex"),)
            for source, target in pairs:
                cycle(Path(folder) / source, source, target)
