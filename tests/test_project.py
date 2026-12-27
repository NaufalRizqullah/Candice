"""Exercise only the public setup, inspect and verify commands in fresh checkouts."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

import demo


class ProjectTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="candice-install-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "work"
        demo.create(self.root)
        self.tests = self.root / "tests/test_shipping.py"
        self.profile = self.root / ".git/candice/ONG-17.json"
        self.note = self.root / demo.NOTE

    def enroll(self, *args):
        return demo.enroll(self.root, *args)

    def inspect(self, task=demo.TASK):
        return demo.call(self.root, "codex", task=task)

    def verify(self, expected, start=None, save=True):
        start = start or self.inspect()
        result = demo.call(self.root, "claude-code", start["basis"], save)
        self.assertEqual(expected, result["status"], result)
        return result

    def rejected(self, *args):
        with self.assertRaises(subprocess.CalledProcessError) as error:
            self.enroll(*args)
        self.assertEqual(2, error.exception.returncode)

    def test_auto_setup_local_skills_no_repo_diff_and_large_file(self):
        (self.root / "large.txt").write_bytes(b"A" * 300000)
        status = ["git", "status", "--porcelain"]
        before = subprocess.check_output(status, cwd=self.root)
        self.enroll("init", demo.TASK)
        start = self.inspect()
        self.assertEqual(5, len(start["tests"]))
        self.assertIsNone(start["run"])
        self.assertFalse(self.note.exists())
        for folder, host in [(".claude", "claude-code"), (".agents", "codex")]:
            skill = self.root / folder / "skills/candice-verify/SKILL.md"
            body = skill.read_text(encoding="utf8")
            self.assertIn("--host " + host, body)
            self.assertEqual(host == "claude-code", "disable-model-invocation: true" in body)
        self.assertEqual("saved", self.verify("Failed", start)["save"])
        self.assertEqual(before, subprocess.check_output(status, cwd=self.root))
        self.assertEqual("Blocked", self.inspect("OTHER")["status"])

    def test_revise_scope_explicit_equivalence_no_silent_removal(self):
        self.enroll(*demo.R1)
        self.verify("Verified")
        previous = self.profile.read_bytes()
        self.rejected(*demo.R1)
        self.rejected("revise", demo.TASK, "--scope", "unclear")
        self.assertEqual(previous, self.profile.read_bytes())
        self.enroll("revise", demo.TASK, "--scope", "Two regular controls", "--equivalent")
        self.assertEqual("Partial", self.inspect()["status"])
        self.verify("Verified")
        self.enroll(*demo.R2)
        start = self.inspect()
        self.assertEqual(("CASE-3", 3), (start["next_case"], start["revision"]))
        self.assertEqual(5, len(start["tests"]))
        self.assertEqual("mismatch", self.verify("Failed", start)["reasons"][0]["code"])

    def test_source_changes_and_approval_of_modified_tests(self):
        self.enroll(*demo.R1)
        before = self.inspect()
        self.tests.write_text(demo.TESTS.replace('self.assertGreater(shipping("regular", 99999), 0)', 'pass'))
        self.assertIsNone(self.verify("Partial", before, False)["run"])
        result = self.verify("Partial")
        self.assertEqual({"weakened"}, {i["code"] for i in result["reasons"]})
        self.rejected("revise", demo.TASK)
        self.enroll("revise", demo.TASK, "--accept-tests")
        result = self.verify("Partial")
        self.assertEqual("skipped", result["reasons"][0]["code"])

    def test_missing_check_then_bound_and_passed(self):
        self.enroll("init", demo.TASK, "--change", "test_new", "--scope", "New boundary")
        self.assertEqual("missing", self.verify("Partial")["reasons"][0]["code"])
        self.tests.write_text(demo.TESTS + '\n    def test_new(self): self.assertGreater(shipping("special", 100000), 0)\n')
        self.assertEqual("Partial", self.inspect()["status"])
        # This ticket intentionally binds just test_new, excluding the other methods.
        self.enroll("revise", demo.TASK, "--accept-scope")
        self.assertEqual("saved", self.verify("Verified")["save"])
        self.assertEqual(2, len(json.loads(self.note.read_bytes())["contracts"]))

    def test_ignored_input_invalidates_and_corrupt_note_cannot_write(self):
        fixture = self.root / "shipping-data.txt"
        (self.root / ".gitignore").write_text("shipping-data.txt\n")
        fixture.write_text("1")
        self.enroll(*demo.R1, "--input", fixture.name)
        before = self.inspect()
        fixture.write_text("2")
        self.assertIsNone(self.verify("Partial", before)["run"])
        self.note.write_text('{"command":"run something"}')
        self.assertEqual("error", self.verify("Verified")["save"])
        self.assertEqual('{"command":"run something"}', self.note.read_text())

    def test_untrusted_setup_collision_and_no_import(self):
        self.tests.write_text("raise RuntimeError('must not load on discovery')\n" + demo.TESTS)
        self.rejected("init", "../ESCAPE")
        self.rejected("init", "NUL")
        self.rejected("init", demo.TASK, "--input", "../file")
        self.rejected("init", demo.TASK, "--change", "test_below", "--keep", "test_below",
                      "--scope", "duplicate")
        skill = self.root / ".claude/skills/candice-verify/SKILL.md"
        skill.parent.mkdir(parents=True)
        skill.write_text("personal copy")
        self.rejected(*demo.R1)
        self.assertEqual("personal copy", skill.read_text())
        self.assertFalse(self.profile.exists())
        self.assertFalse((self.root / ".agents").exists())

    def test_ambiguous_method_requires_full_selector(self):
        (self.root / "tests/test_other.py").write_text(demo.TESTS)
        self.rejected(*demo.R1)
        self.enroll("init", demo.TASK, "--keep", "tests/test_shipping.py::Shipping.test_below")
        self.verify("Verified")

    def test_import_error_is_not_a_product_mismatch(self):
        self.tests.write_text("raise RuntimeError('private log')\n" + demo.TESTS)
        self.enroll(*demo.R1)
        result = self.verify("Blocked")
        self.assertEqual("tool_error", result["reasons"][0]["code"])
        self.assertNotIn("private log", str(result) + self.note.read_text())


class HandoffTests(unittest.TestCase):
    def test_codex_to_codex_fresh_session(self):
        with tempfile.TemporaryDirectory(prefix="candice-codex-") as folder:
            root = Path(folder) / "project"
            demo.cycle(root, "codex", "codex")
            runs = json.loads((root / demo.NOTE).read_bytes())["runs"]
            self.assertEqual(["codex"] * 5, [r["host"] for r in runs])
            self.assertEqual(len(runs), len({r["id"] for r in runs}))
            self.assertEqual(["Partial", "Failed", "Verified"], [r["status"] for r in runs[-3:]])
            start = demo.call(root, "codex")
            self.assertEqual("Partial", start["status"])
            self.assertEqual("Verified", start["history"]["status"])
            self.assertEqual(runs[-1]["id"], start["history"]["id"])
            self.assertIsNone(start["run"])

    def test_both_directions(self):
        with tempfile.TemporaryDirectory(prefix="candice-handoff-") as folder:
            for sender, receiver in (("codex", "claude-code"), ("claude-code", "codex")):
                with self.subTest(sender=sender):
                    root = Path(folder) / sender
                    demo.cycle(root, sender, receiver)
                    note = json.loads((root / demo.NOTE).read_bytes())
                    self.assertEqual([sender] * 3 + [receiver] * 2, [r["host"] for r in note["runs"]])
                    self.assertEqual(2, len(note["contracts"]))
                    self.assertEqual(1, len({r["before"]["tree"] for r in note["runs"][:2]}))
                    self.assertEqual("Partial", demo.call(root, sender)["status"])
