"""Exercise file and stdin installation without GitHub access."""
from contextlib import chdir
import hashlib
import io
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile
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

    def skills_copy(self, host):
        folder = self.project / host / "skills/candice-verify"
        with zipfile.ZipFile(self.archive) as archive:
            archive.extractall(folder.parent)
        # A repository install includes development files, unlike the release.
        (folder / ".gitignore").write_bytes(b"*.log\n")
        (folder / "tests").mkdir()
        (folder / "tests/test_internal.py").write_text("def test_internal(): assert False\n")
        return folder

    def test_skills_copies_then_installer_preserve_ownership_and_select_project_tests(self):
        codex = self.skills_copy(".agents")
        claude = self.skills_copy(".claude")
        lock = self.project / "skills-lock.json"
        lock.write_bytes(b'{"skills":{"other":{}}}')
        exclude = self.project / ".git/info/exclude"
        exclude.parent.mkdir(exist_ok=True)
        exclude.write_bytes(b"# local settings\nprivate.txt")
        before = {p: p.read_bytes() for folder in (codex, claude)
                  for p in folder.rglob("*") if p.is_file()}
        setup = codex / "scripts/setup.py"
        self.assertEqual(2, install.main(["init", "INVALID", "--scope", "Missing change",
                                          "-C", str(self.project)]))
        self.assertEqual(b"# local settings\nprivate.txt", exclude.read_bytes())
        subprocess.run([sys.executable, "-IB", str(setup), "init", demo.TASK],
                       cwd=self.project, check=True, capture_output=True)
        self.assertEqual(5, len(demo.call(self.project, "codex")["tests"]))
        target = ["-C", str(self.project)]
        for command in ("install", "install", "doctor"):
            self.assertEqual(0, install.main([command, *target]))
        self.assertEqual(before, {p: p.read_bytes() for p in before})
        self.assertEqual(b'{"skills":{"other":{}}}', lock.read_bytes())
        self.assertEqual([b"# local settings", b"private.txt", b"/.agents/skills/candice-verify",
                          b"/.claude/skills/candice-verify"], exclude.read_bytes().splitlines())
        self.assertEqual(b"?? skills-lock.json\n", subprocess.check_output(
            ["git", "status", "--porcelain"], cwd=self.project))

    def test_installer_then_skills_link_preserves_handoff(self):
        target = ["--project", str(self.project)]
        self.assertEqual(0, install.main([*demo.R1, *target]))
        start = demo.call(self.project, "codex")
        original = demo.call(self.project, "codex", start["basis"], True)
        note = self.project / demo.NOTE
        saved = note.read_bytes()
        codex = self.skills_copy(".agents")
        claude = self.project / ".claude/skills/candice-verify"
        # Simulate Skills CLI replacing its two adapter files with the shared link.
        (claude / "SKILL.md").unlink()
        (claude / ".gitignore").unlink()
        claude.rmdir()
        try:
            claude.symlink_to(codex, target_is_directory=True)
        except OSError as error:
            if getattr(error, "winerror", None) != 1314:
                raise
            self.skipTest("Directory symlinks require Windows Developer Mode.")
        self.assertEqual(0, install.main([*target, "install"]))
        self.assertTrue(claude.is_symlink())
        self.assertEqual(0, install.main(["doctor", demo.TASK, *target]))
        self.assertEqual(saved, note.read_bytes())
        self.assertEqual(original["run"]["id"], demo.call(self.project, "claude-code")["history"]["id"])
        self.assertEqual(b"", subprocess.check_output(["git", "status", "--porcelain"], cwd=self.project))
        claude.unlink()
        unrelated = self.folder / "unrelated"
        unrelated.mkdir()
        claude.symlink_to(unrelated, target_is_directory=True)
        self.assertEqual(2, install.main(["install", *target]))
        self.assertEqual(saved, note.read_bytes())
        self.assertFalse(list(unrelated.iterdir()))

    def test_skills_bootstrap_rejects_unapproved_code_before_execution(self):
        folder = self.skills_copy(".agents")
        for name in ("scripts/setup.py", "SKILL.md"):
            with self.subTest(name=name), patch.object(install.subprocess, "run") as runner:
                source = folder / name
                original = source.read_bytes()
                source.write_bytes(b"modified")
                with self.assertRaisesRegex(ValueError, "Unrecognized Skills CLI"):
                    install.main(["init", demo.TASK, "-C", str(self.project)])
                runner.assert_not_called()
                source.write_bytes(original)
        (folder / "scripts/candice.py").write_bytes(b"modified")
        self.assertEqual(2, install.main(["install", "-C", str(self.project)]))
        self.assertFalse((self.project / ".git/candice").exists())

    def test_skills_cli_only_claude_copy_and_pinned_setup(self):
        folder = self.skills_copy(".claude")
        # Simulate the old release with no support for the shared layout.
        with zipfile.ZipFile(self.archive, "w") as output, zipfile.ZipFile(io.BytesIO(self.data)) as source:
            for name in source.namelist():
                data = source.read(name)
                if name.endswith(("/scripts/setup.py", "/SKILL.md")):
                    data = b"raise SystemExit(99)"
                output.writestr(name, data)
        digest = hashlib.sha256(self.archive.read_bytes()).hexdigest()
        with patch.object(install, "SHA256", digest):
            self.assertEqual(0, install.main([f"--project={self.project}", *demo.R1]))
        self.assertEqual((pack.ROOT / "SKILL.md").read_bytes(), (folder / "SKILL.md").read_bytes())
        self.assertIn("--host codex", (self.project / ".agents/skills/candice-verify/SKILL.md").read_text())
        self.assertEqual(1, demo.call(self.project, "claude-code")["revision"])

    def test_help_and_version_are_local(self):
        self.assertEqual(0, install.main(["--help"]))
        self.assertEqual(0, install.main(["--version"]))
        self.download.assert_not_called()
        self.assertEqual(pack.VERSION, install.VERSION)
