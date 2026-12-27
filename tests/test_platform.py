"""Public CLI checks for project installation and independent host sessions."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest

import demo


class PlatformTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="candice-platform-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "shipping project"
        demo.create(self.root)
        self.codex = self.root / ".agents/skills/candice-verify"
        self.claude = self.root / ".claude/skills/candice-verify/SKILL.md"
        self.profile = self.root / ".git/candice/ONG-17.json"
        self.note = self.root / demo.NOTE

    def setup_cli(self, *args, code=0, target=None):
        result = subprocess.run([sys.executable, "-I", "-B", str(demo.SETUP), *args,
                                 "--project", str(target or self.root)],
                                cwd=self.root.parent, capture_output=True, text=True, timeout=60)
        self.assertEqual(code, result.returncode, result.stderr)
        return result.stderr if code else result.stdout

    def check(self, save=True):
        start = demo.call(self.root, "codex")
        return demo.call(self.root, "codex", start["basis"], save)

    def test_checkout_alias_across_sessions(self):
        canonical = self.root.resolve(strict=True)
        if sys.platform == "win32":
            import ctypes
            buf = ctypes.create_unicode_buffer(32768)
            length = ctypes.windll.kernel32.GetShortPathNameW(str(canonical), buf, len(buf))
            self.assertTrue(0 < length < len(buf))
            alias = Path(buf.value)
        else:
            alias = self.root.parent / "alias"
            alias.symlink_to(canonical, target_is_directory=True)
        args = list(demo.R1)
        if importlib.util.find_spec("pytest"):
            (canonical / "test_price.py").write_text("def test_price():\n    assert 1 + 1 == 2\n")
            args.extend(["--keep", "test_price"])
        self.setup_cli(*args, target=alias)
        self.assertEqual(str(canonical), json.loads(self.profile.read_bytes())["root"])
        start = demo.call(canonical, "codex")
        result = demo.call(alias, "claude-code", start["basis"], True)
        self.assertEqual(("Verified", "saved"), (result["status"], result["save"]))
        self.assertIn("OK", self.setup_cli("doctor", target=canonical))

    def test_one_command_from_outside_and_same_body(self):
        self.assertIn("$candice-verify verify ONG-17", self.setup_cli(*demo.R1))
        body = (self.codex / "SKILL.md").read_text(encoding="utf8")
        yaml = (self.codex / "agents/openai.yaml").read_text(encoding="utf8")
        self.assertIn("allow_implicit_invocation: false", yaml)
        self.assertIn("$candice-verify read", yaml)
        self.assertIn("git rev-parse --show-toplevel", body)
        claude = self.claude.read_text(encoding="utf8")
        self.assertEqual(1, claude.count("disable-model-invocation: true"))
        self.assertEqual(body.replace("--host codex", "--host claude-code"),
                         claude.replace("disable-model-invocation: true\n", ""))
        diagnosis = self.setup_cli("doctor", demo.TASK)
        self.assertIn("OK", diagnosis)
        self.assertIn("/candice-verify read ONG-17", diagnosis)
        self.assertFalse(self.note.exists())
        self.assertEqual(b"", subprocess.check_output(["git", "status", "--porcelain"], cwd=self.root))

    def test_repair_upgrade_and_repeat_preserve_history(self):
        self.setup_cli(*demo.R1)
        self.assertEqual("saved", self.check()["save"])
        saved = self.profile.read_bytes(), self.note.read_bytes()
        yaml = self.codex / "agents/openai.yaml"
        yaml.write_bytes(b"policy:\n  allow_implicit_invocation: false\n")
        self.claude.unlink()
        self.assertIn("Stage 06", self.setup_cli("doctor", code=2))
        self.assertFalse(self.claude.exists())
        self.assertIn("2 file", self.setup_cli("install"))
        self.assertIn("0 file", self.setup_cli("install"))
        self.assertIn("OK", self.setup_cli("doctor"))
        self.assertEqual(saved, (self.profile.read_bytes(), self.note.read_bytes()))

    def test_collision_or_tracked_assets_stop_before_writes(self):
        self.claude.parent.mkdir(parents=True)
        self.claude.write_bytes(b"my skill")
        self.assertIn("Refusing to overwrite", self.setup_cli("install", code=2))
        self.assertEqual(b"my skill", self.claude.read_bytes())
        self.assertFalse(self.codex.exists())
        subprocess.run(["git", "add", "-f", ".claude"], cwd=self.root, check=True)
        self.assertIn("already tracks", self.setup_cli(*demo.R1, code=2))
        self.assertFalse(self.profile.parent.exists())

    def test_target_and_test_limit_are_explicit(self):
        self.setup_cli("install", code=2, target=self.root / "tests")
        self.setup_cli("doctor", "--accept-tests", code=2)
        self.setup_cli("install", "OTHER", code=2)
        extra = "".join(f"    def test_{n}(self): pass\n" for n in range(28))
        (self.root / "tests/test_shipping.py").write_text(demo.TESTS + extra)
        self.assertIn("32 tests", self.setup_cli("init", demo.TASK, code=2))
        self.assertFalse(self.profile.parent.exists())
        self.setup_cli(*demo.R1)
        self.setup_cli("init", "SECOND", "--keep", "test_above")
        output = self.setup_cli("doctor")
        for task in (demo.TASK, "SECOND"):
            self.assertIn(task + " r1", output)

    def test_missing_adapter_and_broken_note_are_diagnosed_without_repair(self):
        self.setup_cli("install")
        self.assertIn("init", self.setup_cli("doctor", code=2))
        self.setup_cli(*demo.R1)
        self.claude.unlink()
        self.assertIn("install", self.setup_cli("doctor", code=2))
        self.assertFalse(self.claude.exists())
        self.setup_cli("install")
        self.note.write_bytes(b"{")
        self.assertIn("handoff file", self.setup_cli("doctor", code=2))
        self.setup_cli("install")
        self.assertEqual(b"{", self.note.read_bytes())

    def test_no_save_denied_save_and_lock_recovery(self):
        self.setup_cli(*demo.R1)
        self.assertEqual("not_requested", self.check(False)["save"])
        self.assertFalse(self.note.exists())
        original = self.profile.read_bytes()
        profile = json.loads(original)
        profile["allow_save"] = False
        self.profile.write_text(json.dumps(profile))
        report = self.check()
        self.assertEqual(("Verified", "error"), (report["status"], report["save"]))
        self.assertFalse(self.note.exists())
        self.profile.write_bytes(original)
        lock = self.note.with_suffix(".lock")
        lock.touch()
        self.assertIn(".lock", self.setup_cli("doctor", code=2))
        self.assertEqual("conflict", self.check()["save"])
        self.assertTrue(lock.exists())
        self.assertFalse(self.note.exists())
        lock.unlink()  # Owned by this test.
        self.assertEqual("saved", self.check()["save"])

    def test_interrupted_checker_preserves_previous_run(self):
        # Pause inside a real probe. Synchronization files live outside the worktree.
        waiting = self.root.parent / "waiting"
        release = self.root.parent / "release"
        finished = self.root.parent / "finished"
        (self.root / "tests/test_shipping.py").write_text(demo.TESTS + """
    def test_pause(self):
        import time
        parent = Path.cwd().parent
        if (parent / 'pause').exists():
            (parent / 'waiting').touch()
            for _ in range(150):
                if (parent / 'release').exists():
                    break
                time.sleep(0.05)
            (parent / 'finished').touch()
        self.assertTrue(True)
""")
        self.setup_cli("init", demo.TASK, "--keep", "test_pause")
        first = self.check()["run"]["id"]
        original = self.note.read_bytes()
        (self.root.parent / "pause").touch()
        start = demo.call(self.root, "codex")
        with subprocess.Popen([sys.executable, "-I", "-B", demo.CHECK, "verify", "--task",
                               demo.TASK, "--host", "codex", "--basis", start["basis"], "--save"],
                              cwd=self.root, stdout=subprocess.DEVNULL) as process:
            try:
                self.wait_for(waiting)
                process.terminate()
                process.wait(timeout=10)
            finally:
                release.touch()
        self.wait_for(finished)
        self.assertEqual(original, self.note.read_bytes())
        self.assertEqual(first, demo.call(self.root, "codex")["history"]["id"])
        self.assertEqual("saved", self.check()["save"])
        self.assertEqual(2, len(json.loads(self.note.read_bytes())["runs"]))

    def wait_for(self, marker):
        deadline = time.monotonic() + 15
        while not marker.exists():
            self.assertLess(time.monotonic(), deadline, marker.name)
            time.sleep(0.05)
