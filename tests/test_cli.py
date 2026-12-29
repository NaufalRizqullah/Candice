"""Exercise the native CLI against disposable Git projects."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import demo

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "candice_verify/__main__.py"


class CliTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="candice cli ")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve() / "shipping project"
        demo.create(self.root)
        self.note = self.root / demo.NOTE

    def cli(self, *args, code=0, cwd=None):
        result = subprocess.run([sys.executable, "-IB", str(CLI), *args],
                                cwd=cwd or self.root, text=True, capture_output=True, timeout=155)
        self.assertEqual(code, result.returncode, result.stdout + result.stderr)
        return result.stdout if result.stdout else result.stderr

    def test_version_help_and_missing_install_leave_project_untouched(self):
        version = CLI.with_name("CLI_VERSION").read_text(encoding="ascii").strip()
        self.assertEqual(f"Candice Verify {version}", self.cli("--version").strip())
        self.assertIn("candice verify", self.cli("--help"))
        self.assertIn("--keep", self.cli("init", "--help"))
        self.assertIn("--host", self.cli("verify", "--help"))
        self.assertIn("candice init", self.cli("verify", demo.TASK, code=2))
        self.assertFalse((self.root / ".git/candice").exists())

    def test_project_argument_and_shared_history_in_both_directions(self):
        self.cli("-C", str(self.root), *demo.R1, cwd=self.root.parent)
        self.assertIn("0 files installed", self.cli("install", "--project", str(self.root),
                                                    cwd=self.root.parent))
        self.assertIn("OK", self.cli("doctor", demo.TASK))
        self.assertIn("Read only", self.cli("read", demo.TASK, code=3))
        report = json.loads(self.cli("verify", demo.TASK, "--json"))
        self.assertEqual(("Verified", "not_requested"), (report["status"], report["save"]))
        self.assertFalse(self.note.exists())
        saved = json.loads(self.cli("check", demo.TASK, "--host", "codex", "--save", "--json"))
        prior = demo.call(self.root, "claude-code")
        self.assertEqual(saved["run"]["id"], prior["history"]["id"])
        other = demo.call(self.root, "claude-code", prior["basis"], True)
        before = self.note.read_bytes()
        view = json.loads(self.cli("inspect", demo.TASK, "--json", code=3))
        self.assertEqual(("claude-code", other["run"]["id"]),
                         (view["history"]["host"], view["history"]["id"]))
        self.assertIn(other["run"]["id"], self.cli("read", demo.TASK, code=3))
        self.assertEqual(before, self.note.read_bytes())
        self.assertEqual(b"", subprocess.check_output(["git", "status", "--porcelain"], cwd=self.root))

    def test_failure_revision_and_save_guards(self):
        demo.enroll(self.root, *demo.R1)
        self.assertIn("--host", self.cli("verify", demo.TASK, "--save", code=2))
        self.cli("read", demo.TASK, "--save", code=2)
        self.assertIn("Blocked", self.cli("verify", demo.TASK, "--revision", "99", code=2))
        self.assertFalse(self.note.exists())
        self.cli("revise", demo.TASK, "--keep", "test_boundary")
        failed = json.loads(self.cli("resume", demo.TASK, "--revision", "2", "--save",
                                     "--host", "claude-code", "--json", code=1))
        self.assertEqual(("Failed", "saved"), (failed["status"], failed["save"]))
        self.assertEqual("claude-code", demo.call(self.root, "codex")["history"]["host"])
        (self.root / "shipping.py").write_text(demo.FIXED)
        (self.note.with_suffix(".lock")).touch()
        conflict = json.loads(self.cli("verify", demo.TASK, "--host", "codex",
                                       "--save", "--json", code=4))
        self.assertEqual(("Verified", "conflict"), (conflict["status"], conflict["save"]))

    def test_project_python_and_explicit_override(self):
        env = self.root / ".venv"
        env.mkdir()
        self.assertIn("--python", self.cli("install", code=2))
        self.assertFalse((self.root / ".git/candice").exists())
        self.cli("init", demo.TASK, "--keep", "test_above", "--python", sys.executable)
        self.assertIn("Verified", self.cli("--python", sys.executable, "verify", demo.TASK))
        self.assertIn("not found", self.cli("doctor", "--python", str(env / "absent"), code=2))

    def test_changed_checker_does_not_run(self):
        demo.enroll(self.root, *demo.R1)
        checker = self.root / demo.CHECK
        checker.write_text("from pathlib import Path\nPath('executed').touch()\n")
        self.assertIn("differs", self.cli("verify", demo.TASK, code=2))
        self.assertFalse((self.root / "executed").exists())
