"""Behavior checks for scoped decisions, native pytest and fast verification."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import demo


class Verification(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "work"
        demo.create(self.root)
        self.note = self.root / demo.NOTE

    def run_check(self, *flags, host="codex", action="check", no_site=False):
        args = [sys.executable, "-I", "-B"]
        if no_site:
            args.append("-S")
        cmd = [*args, demo.CHECK, action, "--task", demo.TASK, "--host", host, *flags]
        r = subprocess.run(cmd, cwd=self.root, capture_output=True, timeout=150)
        data = json.loads(r.stdout)
        self.assertEqual(r.returncode, 4 if data["save"] in ("error", "conflict") else
                         {"Verified": 0, "Failed": 1, "Blocked": 2, "Partial": 3}[data["status"]])
        return data

    def test_scope_review_and_history(self):
        with self.assertRaises(subprocess.CalledProcessError):
            demo.enroll(self.root, "init", demo.TASK, "--scope", "New rule", "--keep", "test_above")
        demo.enroll(self.root, "init", demo.TASK, "--change", "test_above", "--scope", "New rule")
        start = self.run_check("--brief", action="inspect")
        self.assertTrue(start["coverage"]["review"])
        self.assertFalse(self.note.exists())
        self.assertEqual(4, start["coverage"]["omitted"])
        narrow = self.run_check("--save")
        self.assertEqual(("Partial", "saved"), (narrow["status"], narrow["save"]))
        self.assertEqual("manual_pending", narrow["reasons"][0]["code"])
        self.assertEqual("PASS", narrow["run"]["results"][0]["actual"])
        demo.enroll(self.root, "revise", demo.TASK, "--accept-scope")
        scoped = self.run_check("--revision", "2", "--save", host="claude-code")
        self.assertEqual(narrow["run"]["id"], scoped["history"]["id"])
        self.assertEqual("Verified", scoped["status"])
        self.assertFalse(scoped["coverage"]["review"])
        self.assertEqual(4, scoped["coverage"]["omitted"])
        self.assertEqual(["Partial", "Verified"], [x["status"] for x in json.loads(self.note.read_bytes())["runs"]])

    def test_brief_revision_and_equivalence(self):
        demo.enroll(self.root, *demo.R1)
        self.assertEqual("Blocked", self.run_check("--revision", "2")["status"])
        self.assertFalse(self.note.exists())
        start = self.run_check(action="inspect")
        self.assertEqual("regression", start["coverage"]["mode"])
        full = self.run_check("--basis", start["basis"], action="verify")
        fast = self.run_check()
        self.assertEqual(full["status"], fast["status"])
        self.assertEqual([r["id"] for r in full["run"]["results"]],
                         [r["id"] for r in fast["run"]["results"]])
        self.assertLess(len(json.dumps(fast)), len(json.dumps(full)) / 2)
        (self.root / "shipping.py").write_text(demo.FIXED)
        stale = self.run_check("--brief", "--basis", start["basis"], action="verify")
        self.assertEqual("Partial", stale["status"])
        self.assertNotIn("run", stale)

    @unittest.skipUnless(importlib.util.find_spec("pytest"), "needs pytest")
    def test_pytest_fixture_class_parameters_and_failures(self):
        (self.root / "test_native.py").write_text("""import pytest
@pytest.fixture
def price(): return 9
@pytest.mark.parametrize("q", [1, 2])
def test_ok(q, price):
    assert q * price > 0
class TestRule:
    @pytest.mark.parametrize("q", [1, 2])
    def test_bad(self, q, price):
        assert q * price == 9
    def test_noop(self): pass
    @pytest.mark.xfail
    def test_expected(self): assert False
    @pytest.mark.skip
    def test_skip(self): assert True
""")
        demo.enroll(self.root, "init", demo.TASK, "--scope", "Price", "--change", "test_native.py::test_ok",
                    "--keep", "test_native.py::TestRule::test_bad", "--keep", "test_noop",
                    "--keep", "test_expected", "--keep", "test_skip")
        r = self.run_check("--save")
        self.assertEqual(("Failed", "saved"), (r["status"], r["save"]))
        a, b, *rest = r["run"]["results"]
        self.assertEqual(("PASS", "FAIL"), (a["actual"], b["actual"]))
        self.assertEqual([["skipped"]]*3, [x["issues"] for x in rest])
        self.assertFalse((self.root / ".pytest_cache").exists())
        self.assertEqual(r["run"]["id"], self.run_check(action="inspect", host="claude-code")["history"]["id"])

    def test_no_dependency_and_changed_tests(self):
        path = self.root / "test_only.py"
        path.write_text("def test_rule(): assert True\n")
        demo.enroll(self.root, "init", demo.TASK, "--change", "test_rule", "--scope", "Rule")
        r = self.run_check(no_site=True)
        self.assertEqual(("Blocked", "pytest"), (r["status"], r["dependency"]))
        if importlib.util.find_spec("pytest"):
            path.write_text("def test_rule(): pass\n")
            self.assertEqual("weakened", self.run_check()["reasons"][0]["code"])

    @unittest.skipUnless(importlib.util.find_spec("pytest"), "needs pytest")
    def test_pytest_fixture_error_blocks_without_leaking_log(self):
        (self.root / "test_setup.py").write_text("""import pytest
@pytest.fixture
def broken(): raise RuntimeError("example-private-output")
def test_rule(broken): assert broken
""")
        demo.enroll(self.root, "init", demo.TASK, "--change", "test_rule", "--scope", "Rule")
        result = self.run_check("--save")
        self.assertEqual("Blocked", result["status"])
        self.assertNotIn("example-private-output", str(result) + self.note.read_text())
