"""Build the release ZIP and exercise the installed skill in a fresh checkout."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

import demo

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import pack


class PackageTests(unittest.TestCase):
    def test_versioned_build_and_checksum(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            archive = pack.build(root)
            self.assertEqual(f"candice-verify-v{pack.VERSION}.zip", archive.name)
            self.assertEqual(archive.read_bytes(), pack.build(root / "again").read_bytes())
            checksum = archive.with_suffix(".zip.sha256")
            digest = hashlib.sha256(archive.read_bytes()).hexdigest()
            self.assertEqual(f"{digest}  {archive.name}\n".encode(), checksum.read_bytes())
            checksum.write_bytes(b"modified")
            with self.assertRaises(FileExistsError):
                pack.build(root)
            self.assertEqual(b"modified", checksum.read_bytes())

    def test_local_files_are_ignored(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        repo = Path(tmp.name)
        subprocess.run(["git", "init", "-q", "--template="], cwd=repo, check=True)
        (repo / ".gitignore").write_bytes((pack.ROOT / ".gitignore").read_bytes())
        for sample in (".candice/local/APP-42.json", ".agents/skills/candice-verify/SKILL.md",
                       ".claude/skills/candice-verify/SKILL.md", ".codex/config.toml",
                       "download.zip", "nested/test.ZIP", "test.zip.sha256", ".env.local"):
            with self.subTest(path=sample):
                result = subprocess.run(["git", "check-ignore", "--no-index", "-q", "--", sample],
                                        cwd=repo)
                self.assertEqual(0, result.returncode)

    def test_install_and_resume_from_zip(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp).resolve()
            archive = pack.build(folder)
            with zipfile.ZipFile(archive) as z:
                self.assertEqual([f"candice-verify/{p}" for p in pack.FILES], z.namelist())
                self.assertEqual(12, len(z.namelist()))
                self.assertEqual(pack.VERSION, z.read("candice-verify/VERSION").decode().strip())
                self.assertIn(b"assets/banner.png", z.read("candice-verify/README.md"))
                self.assertIn("candice-verify/assets/banner.png", z.namelist())
                self.assertIsNone(z.testzip())
                z.extractall(folder)
            project = folder / "project with spaces"
            demo.create(project)
            setup = folder / "candice-verify/scripts/setup.py"
            version = subprocess.check_output([sys.executable, "-I", "-B", str(setup), "--version"],
                                              text=True)
            self.assertEqual(f"Candice Verify {pack.VERSION}", version.strip())
            result = subprocess.run([sys.executable, "-I", "-B", str(setup), *demo.R1,
                                     "-C", str(project)], cwd=folder, check=True, capture_output=True)
            self.assertIn(b"$candice-verify verify ONG-17 and save", result.stdout)
            self.assertIn(b"/candice-verify verify ONG-17 and save", result.stdout)
            installed = project / ".agents/skills/candice-verify"
            metadata = (installed / "agents/openai.yaml").read_text(encoding="utf8")
            for icon in ("assets/candice.svg", "assets/candice.png"):
                self.assertIn(f"./{icon}", metadata)
                self.assertEqual((installed / icon).read_bytes(), (folder / "candice-verify" / icon).read_bytes())
            self.assertEqual((project / ".git/candice/LICENSE").read_bytes(),
                             (folder / "candice-verify/LICENSE").read_bytes())

            previous = None
            for host in ("codex", "claude-code", "codex"):
                start = demo.call(project, host)
                self.assertEqual(previous, start["history"].get("id"))
                if host == "codex" and previous:
                    break
                cmd = [sys.executable, "-I", "-B", demo.CHECK, "check", "--task", demo.TASK,
                       "--host", host, "--save"]
                report = json.loads(subprocess.check_output(cmd, cwd=project))
                self.assertEqual(("Verified", "saved"), (report["status"], report["save"]))
                previous = report["run"]["id"]
            self.assertEqual(b"", subprocess.check_output(["git", "status", "--porcelain"], cwd=project))
