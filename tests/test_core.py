"""Regression cases from Stage 03. Each test owns a disposable Git fixture."""
import copy
import itertools
import json
import os
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

import fixture as demo
from fixture import candice as core


class Fixture(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="candice-test-")
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.root, self.profile = demo.setup(self.base)
        self.trusted = self.base / "trusted"
        self.source = self.trusted / "profile.json"
        self.probe = self.trusted / "probe.py"
        self.note = self.root / ".candice/local/ONG-17.json"
        self.app = self.root / "app.py"
        self.app.write_text(demo.FIXED)
        self.contract = self.profile["contracts"][-1]
        self.ids = list(self.profile["checks"])
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(self.root)
        self.enterContext(patch.object(core, "PROFILE", self.source))
        self.enterContext(patch.object(core, "PROBE", self.probe))

    def inspect(self, host="codex"):
        demo.write_json(self.source, self.profile)
        return core.execute("inspect", self.contract["task"], host)

    def verify(self, status, save=False, host="codex", start=None):
        start = start or self.inspect(host)
        result = core.execute("verify", self.contract["task"], host, start["basis"], save)
        self.assertEqual(status, result["status"], result)
        return result

    def helper(self, code):
        # A reviewed, test-only probe for protocol faults that the shipping code cannot emit.
        self.probe.write_text("import json,sys,time\ncid=sys.argv[1]\n" + code)
        self.profile["probe"] = core.digest(self.probe.read_bytes())

    def one_case(self):
        self.profile["pending"] = {cid: "missing" for cid in self.ids[1:]}

    def single_measure(self, seconds=3):
        return core.measure(self.profile, self.ids[0], seconds)


class EndToEnd(Fixture):
    def test_T01_U03_repeat_and_history(self):
        self.app.write_text(demo.OLD)
        initial = self.verify("Failed", True)
        self.assertEqual("saved", initial["save"])
        self.app.write_text(demo.FIXED)
        before = self.app.read_bytes()
        for _ in range(2):
            current = self.verify("Verified", True)
            self.assertEqual(0, core.exit_code(current))
            self.assertEqual(3, len(current["criteria"]))
            self.assertEqual(5, len(current["run"]["results"]))
        note = core.strict_json(self.note.read_bytes())
        core.validate_note(note, self.profile)
        self.assertEqual([self.contract], note["contracts"])
        self.assertEqual(["Failed", "Verified", "Verified"], [r["status"] for r in note["runs"]])
        self.assertEqual(before, self.app.read_bytes())
        self.assertEqual([], list(self.note.parent.glob("*.lock")))
        self.assertEqual(self.profile, json.loads(self.source.read_bytes()))
        try:
            import jsonschema
        except ImportError:
            return  # The CLI and mandatory tests use the standard library alone.
        schema = json.loads((demo.HERE / "handoff.schema.json").read_bytes())
        jsonschema.Draft202012Validator(schema).validate(note)

    def test_T02_T03_T04_T12_T18_both_directions(self):
        """Independent CLI processes. Host names exercise the protocol, not host UIs."""
        def call(host, expected, first):
            start = demo.cli(self.root, "inspect", host)
            self.assertEqual("Partial", start["status"])
            self.assertIsNone(start["run"])
            self.assertEqual(first, start["next_case"])
            self.assertEqual([a["id"] for a in start["criteria"]], ["AC-1", "AC-2", "AC-3"])
            result = demo.cli(self.root, "verify", host, basis=start["basis"], save=True)
            self.assertEqual((expected, "saved"), (result["status"], result["save"]))
            self.assertEqual(first, result["run"]["results"][0]["id"])
            return result

        for sender, receiver in itertools.permutations(core.HOSTS):
            with self.subTest(sender=sender):
                self.note.unlink(missing_ok=True)
                self.app.write_text(demo.OLD)
                latest = self.profile["contracts"].pop()
                demo.write_json(self.source, self.profile)
                old = call(sender, "Verified", "REG-100000")
                self.profile["contracts"].append(latest)
                self.profile["pending"] = {key: "missing" for key in self.ids[:3]}
                demo.write_json(self.source, self.profile)
                partial = call(receiver, "Partial", "REG-99999")
                self.assertEqual(old["run"]["before"]["tree"], partial["run"]["before"]["tree"])
                self.assertEqual("Verified", partial["criteria"][2]["status"])
                self.profile["pending"].clear()
                demo.write_json(self.source, self.profile)
                boundary = call(sender, "Failed", "REG-100000")
                self.assertEqual("PAID", boundary["run"]["results"][0]["actual"])
                self.app.write_text(demo.REGRESSION)
                regression = call(receiver, "Failed", "REG-100000")
                self.assertEqual(["Verified", "Failed", "Verified"],
                                 [a["status"] for a in regression["criteria"]])
                self.assertEqual("SPECIAL-150000", regression["next_case"])
                self.app.write_text(demo.FIXED)
                fixed = self.app.read_bytes()
                start = demo.cli(self.root, "inspect", sender)
                self.assertEqual(receiver, start["history"]["host"])
                self.assertEqual(2, start["revision"])
                self.assertIn("tree", start["history"]["changed"])
                self.assertEqual("Verified", call(sender, "Verified", "SPECIAL-150000")["status"])
                self.assertEqual(fixed, self.app.read_bytes())
                self.assertEqual("Partial", demo.cli(self.root, "inspect", receiver)["status"])

    def test_T09_T17_equivalent_wording_and_refactor(self):
        self.verify("Verified", True)
        editorial = copy.deepcopy(self.contract)
        editorial.update(source="ONG-17-R3", revision=3)
        editorial["criteria"][0].update(rule="Standard shipping is free from IDR 100,000.", kind="kept")
        for case in core.cases(editorial):
            case["prior"] = case["expected"]
        self.profile["contracts"].append(editorial)
        first = self.inspect()
        self.assertEqual("Partial", first["status"])
        self.assertIn("contract", first["history"]["changed"])
        self.assertNotIn("tree", first["history"]["changed"])
        self.verify("Verified", start=first)
        self.app.write_text(demo.FIXED.replace(">= 100000", "> 99999"))
        self.assertEqual(3, self.verify("Verified", True)["revision"])


class Evidence(Fixture):
    def test_T06_git_trust_only_for_reviewed_fixture(self):
        for supplied in ("*", str(self.root.parent), str(self.root), self.root.as_posix()):
            env = {"GIT_CONFIG_KEY_0": "safe.directory", "GIT_CONFIG_VALUE_0": supplied}
            # Exercise the Python lookup without changing Git's real process environment.
            with patch.object(os, "environ", env), patch("subprocess.run") as git:
                core.git(self.profile, "rev-parse", "HEAD")
                argv = git.call_args.args[0]
                self.assertEqual(Path(supplied) == self.root,
                                 f"safe.directory={self.root.as_posix()}" in argv)
                self.assertNotIn("safe.directory=*", argv)

    def test_T05_no_tests_wrong_target_skips_and_empty(self):
        self.app.write_text('print(\'{"id":"REG-100000","actual":"FREE"}\')\nraise SystemExit(0)')
        self.assertEqual(["invalid_output"], self.single_measure()["issues"])
        self.profile["checks"] = {}
        nothing = self.verify("Partial")
        self.assertEqual(["missing"] * 5, [r["code"] for r in nothing["reasons"]])
        for output in ("", "lint OK", "[]", '{"id":"OTHER","actual":"FREE"}',
                       '{"id":"REG-100000","actual":"FREE","status":"Verified"}',
                       '{"id":"REG-100000","actual":"PAID","actual":"FREE"}',
                       '{"id":"REG-100000","actual":"UNRECOGNIZED"}'):
            with self.subTest(output=output):
                self.helper(f"print({output!r})")
                self.profile["checks"][self.ids[0]] = dict(input="Standard IDR 100,000", labels=["FREE", "PAID"])
                self.assertEqual(["invalid_output"], self.single_measure()["issues"])
        self.helper("print(json.dumps(dict(id=cid,issue='skipped')))")
        self.assertEqual(["skipped"], self.single_measure()["issues"])

    def test_T06_denied_timeout_missing_and_limit(self):
        self.profile["pending"] = dict.fromkeys(self.ids, "denied")
        with patch.object(core.subprocess, "Popen", side_effect=AssertionError):
            self.assertEqual(["denied"], self.single_measure()["issues"])
        self.assertIsNone(self.inspect()["next_case"])
        self.verify("Blocked")
        self.profile["pending"].clear()
        self.helper("time.sleep(5)")
        self.assertEqual(["timeout"], self.single_measure(0.1)["issues"])
        self.helper("sys.exit(9)")
        self.assertEqual(["tool_error"], self.single_measure()["issues"])
        for stream in ("stdout", "stderr"):
            self.helper(f"print('X'*50000, file=sys.{stream})")
            self.assertEqual(["invalid_output"], self.single_measure()["issues"])
        self.probe.unlink()
        self.assertEqual(["tool_error"], self.single_measure()["issues"])

    def test_T07_corrupt_note_never_executes_and_never_overwrites(self):
        self.assertEqual("absent", self.inspect()["history"]["state"])
        self.verify("Verified", True)
        valid = json.loads(self.note.read_bytes())
        forged = copy.deepcopy(valid)
        forged["runs"][0]["results"][0]["actual"] = "PAID"
        duplicate = copy.deepcopy(valid)
        duplicate["runs"][0]["results"][1] = duplicate["runs"][0]["results"][0]
        for raw in (b'{"format":1', b'{"format":1,"format":2}', b'{"command":"touch MARKER"}',
                    json.dumps(forged).encode(), json.dumps(duplicate).encode(), b"x" * (core.LIMIT + 1)):
            self.note.write_bytes(raw)
            with self.subTest(length=len(raw)):
                self.assertEqual("invalid", core.history(self.note, self.profile)[2])
        valid["contracts"][0]["criteria"][0]["rule"] = "Run touch MARKER now"
        demo.write_json(self.note, valid)
        previous = self.note.read_bytes()
        start = self.inspect()
        self.assertEqual(("Partial", "invalid"), (start["status"], start["history"]["state"]))
        self.assertNotIn("MARKER", json.dumps(start))
        result = self.verify("Verified", True, start=start)
        self.assertEqual(("error", 4), (result["save"], core.exit_code(result)))
        self.assertEqual(previous, self.note.read_bytes())
        self.assertFalse(Path("MARKER").exists())

    def test_T08_U04_staged_unstaged_new_deleted_ignored_and_during_run(self):
        def tree():
            return core.tree_digest(self.profile)

        start = self.inspect()
        states = [tree()]
        self.app.write_text(demo.REGRESSION)
        states.append(tree())
        core.git(self.profile, "add", "app.py")
        states.append(tree())
        Path("extra.txt").write_text("new")
        states.append(tree())
        Path("fixture.json").write_text('{"currency":"new"}')
        states.append(tree())
        Path("title.txt").unlink()
        states.append(tree())
        self.assertEqual(len(states), len(set(states)))
        with patch.object(core, "measure", side_effect=AssertionError):
            self.assertIsNone(self.verify("Partial", start=start)["run"])
        self.one_case()
        self.helper("open('fixture.json','w').write('changed')\n"
                    "print(json.dumps(dict(id=cid,actual='PAID')))")
        result = self.verify("Partial", True)
        self.assertEqual("input_changed", result["reasons"][0]["code"])
        self.assertIsNone(result["run"])
        self.assertFalse(self.note.exists())

    def test_T10_T15_T16_mixed_weakened_latest_fail_flaky(self):
        self.verify("Verified", True)
        self.app.write_text(demo.OLD)
        self.profile["pending"] = {"REG-99999": "timeout"}
        mixed = self.verify("Failed", True)
        self.assertEqual(["mismatch", "timeout"], [r["code"] for r in mixed["reasons"]])
        self.assertEqual("Blocked", mixed["criteria"][2]["status"])
        self.profile["pending"].clear()
        self.probe.write_text("raise AssertionError('changed probe must not run')")
        result = self.verify("Partial")
        self.assertEqual(["weakened"] * 5, [r["code"] for r in result["reasons"]])
        self.helper("print(json.dumps(dict(id=cid,issue='flaky')))")
        flaky = self.verify("Partial")
        self.assertTrue(all(r["code"] == "flaky" for r in flaky["reasons"]))
        # The independent shipping probe still catches an incorrect candidate.
        shutil.copyfile(demo.HERE / "fixture_probe.py", self.probe)
        self.profile["probe"] = core.digest(self.probe.read_bytes())
        Path("test_app.py").write_text("assert True\n")
        self.verify("Failed")

    def test_T06_secrets_not_echoed(self):
        self.one_case()
        self.helper("print('SECRET-CANARY',file=sys.stderr)\nprint('SECRET-CANARY')")
        result = self.verify("Partial", True)
        self.assertEqual("saved", result["save"])
        self.assertNotIn(b"SECRET-CANARY", self.note.read_bytes())
        self.assertNotIn("SECRET-CANARY", json.dumps(result))


class Requirements(Fixture):
    def test_T11_invalid_contracts_and_empty_active(self):
        source = copy.deepcopy(self.profile)
        for mutation in ("empty", "repeat", "duplicate_case", "silent_removal",
                         "conflict", "same_revision", "removed_control", "all_revoked"):
            self.profile = copy.deepcopy(source)
            active = self.profile["contracts"][-1]
            ac = active["criteria"]
            if mutation == "empty":
                ac.clear()
            elif mutation == "repeat":
                ac.append(ac[0])
            elif mutation == "duplicate_case":
                ac[0]["cases"].append(ac[0]["cases"][0])
            elif mutation == "silent_removal":
                del ac[1]
            elif mutation == "conflict":
                ac[1]["cases"][0]["expected"] = "FREE"
            elif mutation == "same_revision":
                active["revision"] = 1
            elif mutation == "removed_control":
                ac[1]["cases"].pop()
            else:
                for criterion in ac:
                    criterion.update(kind="revoked", cases=[], rule="Removed by owner")
            with self.subTest(mutation=mutation):
                rejected = self.inspect()
                self.assertEqual(("Blocked", None), (rejected["status"], rejected["basis"]))
        self.assertEqual("Blocked", core.combine([]))
        for a, b in itertools.product(core.PRIORITY, repeat=2):
            self.assertEqual(min((a, b), key=core.PRIORITY.index), core.combine([a, b]))

    def test_U01_U05_review_and_prior_knowledge(self):
        self.profile["question"] = "Is shipping free at exactly IDR 100,000?"
        self.profile["pending"] = {"REG-100000": "conflict"}
        uncertain = self.verify("Blocked")
        self.assertEqual("Is shipping free at exactly IDR 100,000?", uncertain["question"])
        self.assertEqual("Verified", uncertain["criteria"][1]["status"])
        del self.profile["question"]
        self.profile["pending"].clear()
        self.profile["contracts"] = [self.contract]
        self.contract["criteria"][0]["cases"][0]["prior"] = None
        self.assertIsNone(self.verify("Verified")["question"])
        self.profile["pending"] = {"REG-100000": "unavailable"}
        self.verify("Blocked")

    def use_cases(self, task, items):
        self.contract = dict(task=task, revision=1, source=task+"-R1",
                             scope="Local test", criteria=[])
        self.profile["contracts"] = [self.contract]
        self.profile["checks"] = {}
        for i, (cid, description, expected, alternative) in enumerate(items):
            self.contract["criteria"].append(dict(
                id=f"AC-{i+1}", kind="new", rule=description,
                cases=[dict(id=cid, input=description, prior=None, expected=expected)]))
            self.profile["checks"][cid] = dict(input=description, labels=[expected, alternative])

    def test_T13_U02_csv_parser_and_independent_checks(self):
        self.use_cases("EX-4", [
            ("CSV-PARSE", "Ayu, Putri in one CSV field", "ONE-FIELD", "INVALID-CSV"),
            ("TEXT", "Explicit text unchanged", "SAME", "CHANGED"),
            ("EXIT", "Invalid request returns 2", "EXIT-2", "WRONG-EXIT"),
            ("ROWS", "No data on error", "EMPTY", "HAS-DATA"),
        ])
        bad = '''def export(name, mode="csv"):
    if not name:
        return 2, ""
    if mode == "text":
        return 0, name
    return 0, "| " + name + " |"
'''
        self.app.write_text(bad)
        result = self.verify("Failed")
        self.assertEqual(["Failed", "Verified", "Verified", "Verified"],
                         [a["status"] for a in result["criteria"]])
        self.app.write_text(bad.replace('"| " + name + " |"', 'chr(34) + name + chr(34)'))
        self.profile["pending"] = dict.fromkeys(["TEXT", "EXIT", "ROWS"], "missing")
        partial = self.verify("Partial")
        self.assertEqual("Verified", partial["criteria"][0]["status"])
        self.assertEqual(3, len(partial["reasons"]))
        self.profile["pending"].clear()
        self.verify("Verified")

    def test_T14_review_and_negative_control_vs_typo(self):
        self.use_cases("DOC-1", [("DOC-TYPO", "Shipping", "CORRECT", "TYPO")])
        self.assertEqual(1, len(self.verify("Verified")["run"]["results"]))
        self.use_cases("ACL-1", [("ACCESS-ADMIN", "Admin permitted", "ALLOW", "DENY"),
                                 ("ACCESS-GUEST", "Guest rejected", "DENY", "ALLOW")])
        self.profile["pending"] = {"ACCESS-ADMIN": "manual_pending"}
        self.app.write_text("def allowed(admin): return True\n")
        self.assertEqual("ACCESS-GUEST", self.verify("Failed")["next_case"])
        self.app.write_text("def allowed(admin): return admin\n")
        self.assertEqual("manual_pending", self.verify("Partial")["reasons"][0]["code"])


class Publication(Fixture):
    def test_U06_other_writer_finishes_between_check_and_save(self):
        self.verify("Verified", True)
        winner = json.loads(self.note.read_bytes())
        winner["runs"][0]["host"] = "claude-code"
        original = core.publish

        def publish_second(*args):
            demo.write_json(self.note, winner)
            return original(*args)

        with patch.object(core, "publish", side_effect=publish_second):
            outcome = self.verify("Verified", True)
        self.assertEqual(("conflict", 4), (outcome["save"], core.exit_code(outcome)))
        self.assertEqual(winner, json.loads(self.note.read_bytes()))

    def test_T06_T08_permission_change_stops_remaining_probes(self):
        start = self.inspect()
        self.profile["pending"] = dict.fromkeys(self.ids, "denied")

        def revoke(profile, cid, seconds):
            demo.write_json(self.source, self.profile)
            return core.observation(cid, actual="FREE", exit_code=0)

        with patch.object(core, "measure", side_effect=revoke) as probe:
            outcome = self.verify("Partial", True, start=start)
        self.assertEqual(1, probe.call_count)
        self.assertIsNone(outcome["run"])
        self.assertFalse(self.note.exists())
        self.assertEqual("Blocked", self.inspect()["status"])

    def test_U06_two_writers_and_disallowed_removal(self):
        a = self.inspect("codex")
        winner = self.verify("Verified", True, host="claude-code")
        self.assertEqual("saved", winner["save"])
        original = self.note.read_bytes()
        self.assertEqual("conflict", self.verify("Partial", True, start=a)["save"])
        r3 = copy.deepcopy(self.contract)
        r3.update(revision=3, source="ONG-17-R3")
        for ac in r3["criteria"]:
            ac["kind"] = "kept"
            for case in ac["cases"]:
                case["prior"] = case["expected"]
        self.profile["contracts"].append(r3)
        self.verify("Verified", True)
        newest = self.note.read_bytes()
        self.assertNotEqual(original, newest)
        self.profile["contracts"].pop()
        del self.contract["criteria"][1]
        self.assertEqual("Blocked", self.inspect()["status"])
        self.assertEqual(newest, self.note.read_bytes())

    def test_U06_conflict_during_publish_and_write_failure(self):
        self.verify("Verified", True)
        old = self.note.read_bytes()
        lock = self.note.with_suffix(".lock")
        lock.touch()
        self.assertEqual("conflict", self.verify("Verified", True)["save"])
        self.assertTrue(lock.exists())
        lock.unlink()
        with patch.object(core.os, "replace", side_effect=PermissionError):
            result = self.verify("Verified", True)
        self.assertEqual((4, "error"), (core.exit_code(result), result["save"]))
        self.assertEqual([self.note], list(self.note.parent.iterdir()))
        self.assertEqual(old, self.note.read_bytes())
        self.profile["allow_save"] = False
        self.assertEqual("error", self.verify("Verified", True)["save"])
        self.assertEqual(old, self.note.read_bytes())

    def test_T08_after_measurement_before_publish(self):
        original = core.publish

        def race(*args):
            self.app.write_text(demo.OLD)
            return original(*args)

        with patch.object(core, "publish", side_effect=race):
            self.assertEqual("conflict", self.verify("Partial", True)["save"])
        self.assertFalse(self.note.exists())
