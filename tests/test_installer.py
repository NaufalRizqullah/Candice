"""Exercise file and stdin installation without GitHub access."""
from contextlib import chdir
import hashlib
import io
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import demo

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import install
import pack


class InstallerTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="candice installer ")
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name).resolve()
        self.project = self.folder / "test project"
        demo.create(self.project)
        # Stand in for the released ZIP with a locally built package.
        self.archive = pack.build(self.folder)
        self.data = self.archive.read_bytes()
        self.enterContext(patch.object(install, "__file__", str(self.folder / "install.py")))
        self.enterContext(patch.object(install, "SHA256", hashlib.sha256(self.data).hexdigest()))
        self.download = self.enterContext(patch.object(install, "urlopen"))

    def test_offline_repeat_and_handoff(self):
        target = ["-C", str(self.project)]
        self.assertEqual(0, install.main([*demo.R1, *target]))
        start = demo.call(self.project, "codex")
        result = demo.call(self.project, "codex", start["basis"], True)
        self.assertEqual("saved", result["save"])
        before = (self.project / demo.NOTE).read_bytes()
        self.assertEqual(0, install.main(target))
        self.assertEqual(0, install.main(["doctor", demo.TASK, *target]))
        self.assertEqual(before, (self.project / demo.NOTE).read_bytes())
        self.assertEqual(result["run"]["id"], demo.call(self.project, "claude-code")["history"]["id"])
        self.download.assert_not_called()
        self.assertFalse(subprocess.check_output(["git", "status", "--porcelain"], cwd=self.project))

    def test_download_and_setup_exit_code(self):
        self.archive.unlink()
        self.download.side_effect = lambda *a, **kw: io.BytesIO(self.data)
        self.assertEqual(0, install.main(["-C", str(self.project)]))
        self.download.assert_called_once_with(install.URL, timeout=30)
        self.assertTrue((self.project / ".agents/skills/candice-verify/SKILL.md").is_file())
        self.assertTrue((self.project / ".claude/skills/candice-verify/SKILL.md").is_file())
        self.assertEqual(2, install.main(["install", "-C", str(self.folder)]))

    def test_project_flag_before_explicit_command(self):
        self.assertEqual(0, install.main(["-C", str(self.project), *demo.R1]))
        self.assertEqual(0, install.main(["--project", str(self.project), "doctor", demo.TASK]))
        self.assertEqual(0, install.main([f"--project={self.project}"]))
        self.assertEqual(1, demo.call(self.project, "codex")["revision"])
        self.download.assert_not_called()

    def test_bad_archive_never_runs_setup(self):
        self.archive.write_bytes(b"wrong package")
        with patch.object(install.subprocess, "run") as runner:
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                install.main(["-C", str(self.project)])
            self.download.assert_not_called()
            self.archive.unlink()
            self.download.return_value = io.BytesIO(self.data[:-1])
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                install.main(["-C", str(self.project)])
            runner.assert_not_called()
        self.assertFalse((self.project / ".git/candice").exists())

    def test_stdin_ignores_a_same_named_project_zip(self):
        local = self.project / install.ARCHIVE
        local.write_bytes(b"unrelated project archive")
        self.download.return_value = io.BytesIO(self.data)
        with patch.object(install, "__file__", "<stdin>"), chdir(self.project):
            self.assertEqual(0, install.main([]))
        self.download.assert_called_once_with(install.URL, timeout=30)
        self.assertEqual(b"unrelated project archive", local.read_bytes())
        self.assertTrue((self.project / ".git/candice/check.py").is_file())

    def test_stdin_download_failure_leaves_no_installation(self):
        self.download.side_effect = TimeoutError("offline")
        with patch.object(install, "__file__", "<stdin>"), chdir(self.project):
            with self.assertRaisesRegex(TimeoutError, "offline"):
                install.main(["init", "APP-42"])
        for name in (".git/candice", ".agents", ".claude", ".candice"):
            self.assertFalse((self.project / name).exists())

    def test_help_and_version_are_local(self):
        self.assertEqual(0, install.main(["--help"]))
        self.assertEqual(0, install.main(["--version"]))
        self.download.assert_not_called()
        self.assertEqual(pack.VERSION, install.VERSION)
