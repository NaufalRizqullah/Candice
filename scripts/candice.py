"""Shared local verifier for the demo and explicitly enrolled Git worktrees."""
import argparse
from datetime import datetime, timezone
import hashlib
import importlib.metadata
import importlib.util
import json
import os
from pathlib import Path
import re
import secrets
import stat
import subprocess
import sys
import tempfile
import threading
import time

HERE = Path(__file__).resolve().parent
PROFILE = HERE / "profile.json"
PROBE = HERE / "probe.py"
PYTEST_PROBE = HERE / "pytest_probe.py"


def has_pytest():
    return importlib.util.find_spec("pytest") is not None

HOSTS = ("codex", "claude-code")
EXITS = {"Verified": 0, "Failed": 1, "Blocked": 2, "Partial": 3}
PRIORITY = ("Failed", "Blocked", "Partial", "Verified")
BLOCK = {"denied", "tool_error", "timeout", "conflict", "unavailable"}
GAPS = {"missing", "skipped", "flaky", "invalid_output", "weakened",
        "input_changed", "manual_pending"}
LIMIT = 256 * 1024
STREAM_LIMIT = 16 * 1024
ENV = {k: os.environ[k] for k in ("SystemRoot", "WINDIR") if k in os.environ}
HEX = re.compile(r"[0-9a-f]{64}")
IDENT = re.compile(r"[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*")
DEVICE = re.compile(r"CON|PRN|AUX|NUL|(?:COM|LPT)[0-9]")


def require(condition):
    if not condition:
        raise ValueError("invalid data")


def digest(data):
    if not isinstance(data, bytes):
        data = json.dumps(data, ensure_ascii=False, sort_keys=True,
                          separators=(",", ":"), allow_nan=False).encode()
    return hashlib.sha256(data).hexdigest()


def strict_json(data):
    def unique(pairs):
        result = dict(pairs)
        require(len(result) == len(pairs))
        return result

    def invalid(_):
        raise ValueError("invalid number")

    def check(value, depth=0):
        require(depth <= 16)
        if isinstance(value, str):
            require(value.strip() and value.isprintable())
        if isinstance(value, (list, dict)):
            for child in value.values() if isinstance(value, dict) else value:
                check(child, depth + 1)

    value = json.loads(data.decode("utf-8"), object_pairs_hook=unique,
                       parse_float=invalid, parse_constant=invalid)
    check(value)
    return value


def identifier(s):
    return isinstance(s, str) and len(s) <= 64 and IDENT.fullmatch(s)


def shape(obj, fields):
    require(isinstance(obj, dict) and set(obj) == set(fields.split()))


def cases(contract):
    return [c for ac in contract["criteria"] for c in ac["cases"]]


def validate_sources(profile, task):
    """The approved chain lives outside the candidate. A note cannot extend it."""
    require(identifier(task) and not DEVICE.fullmatch(task))
    require(type(profile["allow_save"]) is bool and HEX.fullmatch(profile["probe"]))
    require(isinstance(profile["pending"], dict) and isinstance(profile["checks"], dict))
    require(isinstance(profile["contracts"], list))
    if "question" in profile:
        require("conflict" in profile["pending"].values())
    require(identifier(profile["worktree"]) and 1 <= len(profile["contracts"]) <= 64)
    previous, revision = {}, 0
    for contract in profile["contracts"]:
        shape(contract, "task revision source scope criteria")
        require(contract["task"] == task and identifier(contract["source"]))
        require(type(contract["revision"]) is int and revision < contract["revision"] <= 2147483647)
        require(isinstance(contract["scope"], str) and len(contract["scope"]) <= 180)
        require(isinstance(contract["criteria"], list) and 1 <= len(contract["criteria"]) <= 32)
        active, seen = {}, set()
        for ac in contract["criteria"]:
            shape(ac, "id kind rule cases")
            key = ac["id"]
            require(identifier(key) and key not in active)
            require(ac["kind"] in ("new", "changed", "kept", "revoked"))
            require(isinstance(ac["rule"], str) and len(ac["rule"]) <= 180)
            require(isinstance(ac["cases"], list) and (not ac["cases"]) == (ac["kind"] == "revoked"))
            old = previous.get(key, {})
            active[key] = {}
            for case in ac["cases"]:
                shape(case, "id input prior expected")
                cid = case["id"]
                require(identifier(cid) and cid not in seen)
                require(isinstance(case["input"], str) and len(case["input"]) <= 180)
                require(identifier(case["expected"]))
                require(case["prior"] is None or identifier(case["prior"]))
                if ac["kind"] == "kept":
                    require(case["prior"] in (None, case["expected"]))
                if cid in old:
                    require(old[cid]["expected"] == case["prior"] and old[cid]["input"] == case["input"])
                check = profile["checks"].get(cid)
                if cid in profile["checks"]:
                    shape(check, "input labels")
                    require(isinstance(check["labels"], list) and all(map(identifier, check["labels"])))
                    require(check["input"] == case["input"] and case["expected"] in check["labels"])
                active[key][cid] = case
                seen.add(cid)
            if ac["kind"] != "revoked":
                require(old.keys() <= active[key].keys())
        require(previous.keys() <= active.keys() and 1 <= len(seen) <= 64)
        previous, revision = active, contract["revision"]
    require(set(profile["pending"]) <= seen)
    require(all(v in BLOCK | {"missing", "manual_pending"} for v in profile["pending"].values()))
    return contract


def combine(statuses):
    return next((s for s in PRIORITY if s in statuses), "Blocked")


def observation(cid, *issues, actual=None, exit_code=None):
    return dict(id=cid, exit=exit_code, actual=actual, issues=list(issues))


def evaluate(contract, results, scope_pending=()):
    """No I/O. Call only on observations from one snapshot and one run."""
    measured = {row["id"]: row for row in results}
    criteria, reasons = [], []
    for ac in contract["criteria"]:
        if ac["kind"] == "revoked":
            continue
        issues = []
        examples = ac["cases"]
        if ac["kind"] == "changed" and all(c["prior"] == c["expected"] for c in examples):
            issues.append({"case_id": None, "code": "missing"})
        for case in examples:
            cid = case["id"]
            row = measured.get(cid, observation(cid, "missing"))
            codes = row["issues"]
            if not codes and row["actual"] != case["expected"]:
                codes = ["mismatch"]
            issues.extend(dict(case_id=cid, code=code) for code in codes)
        status = combine([severity(i) for i in issues]) if issues or not examples else "Verified"
        criteria.append(dict(id=ac["id"], status=status, reasons=issues))
        reasons.extend(issues)
    statuses = [a["status"] for a in criteria]
    if contract["revision"] in scope_pending:
        reasons.append(dict(case_id=None, code="manual_pending"))
        statuses.append("Partial")
    reasons.sort(key=lambda i: PRIORITY.index(severity(i)))
    return dict(status=combine(statuses), criteria=criteria,
                reasons=reasons, next_case=reasons[0]["case_id"] if reasons else None)


def severity(reason):
    code = reason["code"]
    if code == "mismatch":
        return "Failed"
    return "Partial" if code in GAPS else "Blocked"


def validate_note(note, profile):
    shape(note, "format worktree contracts runs")
    require(type(note["format"]) is int and note["format"] == 1)
    require(note["worktree"] == profile["worktree"])
    require(isinstance(note["contracts"], list) and 1 <= len(note["contracts"]) <= 64)
    require(isinstance(note["runs"], list) and 1 <= len(note["runs"]) <= 128)
    by_rev = {}
    for contract in note["contracts"]:
        require(contract in profile["contracts"] and type(contract["revision"]) is int)
        require(contract["revision"] > max(by_rev, default=0))
        by_rev[contract["revision"]] = contract
    ids = set()
    for run in note["runs"]:
        shape(run, "id host revision at before after results status next_case")
        require(identifier(run["id"]) and run["id"] not in ids and run["host"] in HOSTS)
        ids.add(run["id"])
        require(type(run["revision"]) is int)
        contract = by_rev[run["revision"]]
        require(len(run["at"]) == 20)
        datetime.strptime(run["at"], "%Y-%m-%dT%H:%M:%SZ")
        for snap in (run["before"], run["after"]):
            shape(snap, "contract tree profile environment")
            require(all(HEX.fullmatch(v) for v in snap.values()))
        require(run["before"]["contract"] == run["after"]["contract"] == digest(contract))
        expected = {c["id"] for c in cases(contract)}
        require(isinstance(run["results"], list))
        for row in run["results"]:
            shape(row, "id exit actual issues")
            cid, codes = row["id"], row["issues"]
            expected.remove(cid)
            require(isinstance(codes, list) and len(set(codes)) == len(codes))
            require(set(codes) <= BLOCK | GAPS)
            require(row["exit"] is None or type(row["exit"]) is int)
            if codes:
                require(row["actual"] is None)
                if row["exit"] not in (None, 0):
                    require("tool_error" in codes)
                if "skipped" in codes or "flaky" in codes:
                    require(row["exit"] == 0)
            else:
                require(row["exit"] == 0 and identifier(row["actual"]))
                require(row["actual"] in profile["checks"][cid]["labels"])
            require(run["before"] == run["after"] or "input_changed" in codes)
        require(not expected)
        decision = evaluate(contract, run["results"], profile.get("scope_pending", ()))
        require(all(decision[k] == run[k] for k in ("status", "next_case")))


def safe_path(path):
    info = path.lstat()
    if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        raise OSError("unsafe path")
    return info


def read_bytes(path):
    if not stat.S_ISREG(safe_path(path).st_mode):
        raise OSError("not a regular file")
    with path.open("rb") as stream:
        data = stream.read(LIMIT + 1)
    require(len(data) <= LIMIT)
    return data


def file_hash(path):
    if not stat.S_ISREG(safe_path(path).st_mode):
        raise OSError("not a regular file")
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def git(profile, *args):
    # Codex on Windows runs as a different OS user. Preserve only the host's
    # explicit trust for this exact fixture, never a wildcard or another root.
    trust = []
    root = Path(profile["root"])
    for key, value in os.environ.items():
        if key.startswith("GIT_CONFIG_KEY_") and value == "safe.directory":
            supplied = os.environ.get(key.replace("_KEY_", "_VALUE_"), "")
            if Path(supplied) == root == Path.cwd().resolve(strict=True):
                trust = ["-c", f"safe.directory={root.as_posix()}"]
                break
    return subprocess.run(
        [profile["git"], *trust, "-c", "core.fsmonitor=false", *args], check=True,
        stdin=subprocess.DEVNULL, capture_output=True, timeout=10,
        env={**ENV, "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull,
             "GIT_OPTIONAL_LOCKS": "0", "GIT_TERMINAL_PROMPT": "0"},
    ).stdout


def tree_digest(profile):
    # On Windows the shell can use an 8.3 alias while Git reports the long path.
    root = Path.cwd().resolve(strict=True)
    require(root == Path(profile["root"]) and Path(profile["git"]).is_absolute())
    safe_path(root / ".git")
    top, head, shallow = git(profile, "rev-parse", "--show-toplevel", "HEAD",
                             "--is-shallow-repository").decode().splitlines()
    require(shallow == "false" and Path(top).is_absolute() and Path(top).resolve(strict=True) == root)
    index = git(profile, "ls-files", "--stage", "-v", "-z")
    names = set(git(profile, "ls-files", "--others", "--exclude-standard", "-z").split(b"\0")[:-1])
    for row in index.split(b"\0")[:-1]:
        meta, name = row.split(b"\t", 1)
        require(re.fullmatch(rb"H 100(?:644|755) [0-9a-f]+ 0", meta))
        names.add(name)
    if "unittest" in profile:
        names.update(path.encode() for path in profile["inputs"])
        names.update(test["path"].encode() for test in profile["unittest"].values())
    else:
        names.update([b"app.py", b"title.txt", b"fixture.json"])
    files = []
    for name in sorted(names):
        path = Path(name.decode())
        require(not path.is_absolute() and ".." not in path.parts)
        require(tuple(s.lower() for s in path.parts[:2]) != (".candice", "local"))
        for parent in reversed(path.parents):
            if parent.exists():
                safe_path(parent)
        try:
            mode = safe_path(path).st_mode
            files.append([path.as_posix(), mode, file_hash(path)])
        except FileNotFoundError:
            files.append([path.as_posix(), None, None])
    return digest([head, digest(index), files])


def snapshot(profile, contract):
    try:
        probe_hash = digest(read_bytes(PROBE))
    except FileNotFoundError:
        probe_hash = None
    environment = [sys.platform, sys.version, sys.executable, sys.maxsize, ENV]
    if "pytest_probe" in profile:
        probe_hash = digest([probe_hash, file_hash(PYTEST_PROBE)])
    if "unittest" in profile:
        environment.append(sorted((dist.name or "", dist.version or "")
                                  for dist in importlib.metadata.distributions()))
    return {
        "tree": tree_digest(profile),
        "contract": digest(contract),
        "profile": digest([digest(read_bytes(PROFILE)), probe_hash, digest(read_bytes(Path(__file__)))]),
        "environment": digest(environment),
    }


def check_note_dir(path):
    safe_path(path.parent.parent)
    safe_path(path.parent)


def note_bytes(path):
    check_note_dir(path)
    try:
        return read_bytes(path)
    except FileNotFoundError:
        return None


BAD_DATA = (ValueError, TypeError, KeyError, IndexError, AttributeError, RecursionError)


def history(path, profile):
    try:
        data = note_bytes(path)
    except (ValueError, OSError):
        return None, "unreadable", "invalid"
    if data is None:
        return None, None, "absent"
    try:
        note = strict_json(data)
        validate_note(note, profile)
        return note, digest(data), "historical"
    except BAD_DATA:
        return None, digest(data), "invalid"


def publish(path, note, original, profile, stable):
    if not profile["allow_save"]:
        return "error"
    check_note_dir(path)
    if not git(profile, "check-ignore", "--", path.as_posix()).strip():
        return "error"
    data = (json.dumps(note, ensure_ascii=False, indent=2) + "\n").encode()
    require(len(data) <= LIMIT)
    validate_note(strict_json(data), profile)
    lock = path.with_suffix(".lock")
    try:
        lock.touch(exist_ok=False)
    except FileExistsError:
        return "conflict"
    temp = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
            temp = Path(stream.name)
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        current = note_bytes(path)
        if (None if current is None else digest(current)) != original or not stable():
            return "conflict"
        os.replace(temp, path)
        return "saved"
    finally:
        if temp:
            temp.unlink(missing_ok=True)
        lock.unlink(missing_ok=True)


def precondition(profile, cid):
    if cid in profile["pending"]:
        return profile["pending"][cid]
    if cid not in profile["checks"]:
        return "missing"
    try:
        if digest(read_bytes(PROBE)) != profile["probe"]:
            return "weakened"
        if "unittest" in profile:
            test = profile["unittest"].get(cid)
            if not test:
                return "missing"
            if test.get("runner") == "pytest":
                if file_hash(PYTEST_PROBE) != profile["pytest_probe"]:
                    return "weakened"
                if not has_pytest():
                    return "unavailable"
            path = Path(test["path"])
            if not path.is_file():
                return "missing"
            if file_hash(path) != test["digest"]:
                return "weakened"
    except FileNotFoundError:
        return "tool_error"
    return None


def measure(profile, cid, seconds):
    """Read each pipe concurrently, retaining at most one byte past the limit."""
    issue = precondition(profile, cid)
    if issue:
        return observation(cid, issue)
    if seconds <= 0:
        return observation(cid, "timeout")
    buffers = {}

    def drain(name, pipe):
        buffers[name] = pipe.read(STREAM_LIMIT + 1)
        if len(buffers[name]) > STREAM_LIMIT:
            process.kill()

    try:
        argv = [sys.executable, "-I", "-B", str(PROBE), cid]
        env = ENV
        if "unittest" in profile:
            test = profile["unittest"][cid]
            if test.get("runner") == "pytest":
                argv[3] = str(PYTEST_PROBE)
            argv.extend([test["path"], test["class"] or "", test["method"]])
            env = {**ENV, "PATH": os.pathsep.join([str(Path(sys.executable).parent),
                                                    str(Path(profile["git"]).parent)])}
        with subprocess.Popen(argv, cwd=profile["root"],
                              stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE, env=env, shell=False) as process:
            readers = [threading.Thread(target=drain, args=(k, getattr(process, k)))
                       for k in ("stdout", "stderr")]
            for reader in readers:
                reader.start()
            try:
                code = process.wait(timeout=seconds)
            except subprocess.TimeoutExpired:
                process.kill()
                return observation(cid, "timeout")
            finally:
                for reader in readers:
                    reader.join()
    except OSError:
        return observation(cid, "tool_error")
    if len(buffers) != 2 or any(len(data) > STREAM_LIMIT for data in buffers.values()):
        return observation(cid, "invalid_output")
    if code:
        return observation(cid, "tool_error", exit_code=code)
    try:
        obj = strict_json(buffers["stdout"])
        require(obj["id"] == cid)
        if set(obj) == {"id", "issue"} and obj["issue"] in ("skipped", "flaky"):
            return observation(cid, obj["issue"], exit_code=0)
        shape(obj, "id actual")
        require(obj["actual"] in profile["checks"][cid]["labels"])
        return observation(cid, actual=obj["actual"], exit_code=0)
    except BAD_DATA:
        return observation(cid, "invalid_output", exit_code=0)


def prioritize(contract, note, available):
    ordered = [c["id"] for c in cases(contract) if c["id"] in available]
    if note and note["runs"][-1]["revision"] == contract["revision"]:
        last = evaluate(contract, note["runs"][-1]["results"])
        first = [r["case_id"] for r in last["reasons"] if r["case_id"] in available]
    else:
        first = []
    # A newly added discriminator can lack an observed historical value.
    first.extend(c["id"] for ac in contract["criteria"] if ac["kind"] == "changed"
                 for c in ac["cases"] if c["prior"] != c["expected"] and c["id"] in available)
    return next(iter(first or ordered), None)


def stop(report, issue, save):
    report.update(status=severity({"code": issue}), basis=None, run=None,
                  criteria=[], reasons=[dict(case_id=None, code=issue)], next_case=None)
    if save:
        report["save"] = "conflict" if issue in ("input_changed", "conflict") else "error"
    return report


def execute(action, task, host, basis=None, save=False):
    report = dict(task=task if identifier(task) else None, revision=None, save="not_requested")
    try:
        profile = strict_json(read_bytes(PROFILE))
        contract = validate_sources(profile, task)
        require(host in HOSTS)
    except BAD_DATA:
        return stop(report, "conflict", save)
    except OSError:
        return stop(report, "unavailable", save)

    rev = contract["revision"]
    if "unittest" in profile:
        report["tests"] = {cid: profile["selectors"][cid] for cid in profile["unittest"]}
        report["coverage"] = profile.get("coverage", {"mode": "legacy"})
        if "pytest_probe" in profile and not has_pytest():
            report["dependency"] = "pytest"
    report.update(revision=rev, contract=contract, question=profile.get("question"))
    path = Path(".candice/local") / (task + ".json")
    try:
        before = snapshot(profile, contract)
        require(profile == strict_json(read_bytes(PROFILE)))
        note, original, state = history(path, profile)
        token = digest([task, profile["worktree"], before, original])
        ids = [case["id"] for case in cases(contract)]
        pending = {cid: precondition(profile, cid) for cid in ids}
    except (OSError, subprocess.SubprocessError, *BAD_DATA):
        return stop(report, "unavailable", save)
    report["history"] = {"state": state}
    if note:
        last = note["runs"][-1]
        report["history"].update(id=last["id"], host=last["host"], revision=last["revision"],
                                 status=last["status"],
                                 changed=[k for k in before if before[k] != last["after"][k]])
    first = prioritize(contract, note, {cid for cid in ids if not pending[cid]})
    if action == "inspect":
        report.update(evaluate(contract, [observation(cid, pending[cid] or "missing") for cid in ids],
                               profile.get("scope_pending", ())))
        report.update(basis=token, run=None, next_case=first)
        return report
    if action != "verify" or basis != token:
        return stop(report, "input_changed", save)

    order = sorted(ids, key=lambda cid: cid != first)
    deadline = time.monotonic() + 120

    def stable():
        return before == snapshot(profile, contract)

    def invalidate():
        try:
            active = strict_json(read_bytes(PROFILE))
            validate_sources(active, task)
        except BAD_DATA:
            return stop(report, "conflict", save)
        except OSError:
            return stop(report, "unavailable", save)
        return stop(report, "input_changed", save)

    try:
        results = []
        for cid in order:
            if profile != strict_json(read_bytes(PROFILE)):
                return invalidate()
            results.append(measure(profile, cid, min(30, deadline - time.monotonic())))
        if not stable():
            return invalidate()
        report.update(evaluate(contract, results, profile.get("scope_pending", ())))
        run = dict(id="RUN-" + secrets.token_hex(6).upper(), revision=rev, host=host,
                   at=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                   before=before, after=before, results=results,
                   status=report["status"], next_case=report["next_case"])
        report.update(run=run, basis=None)
        if save:
            report["save"] = "error"
            if state != "invalid":
                if not note:
                    note = dict(format=1, worktree=profile["worktree"], contracts=[], runs=[])
                if contract not in note["contracts"]:
                    note["contracts"].append(contract)
                note["runs"].append(run)
                try:
                    report["save"] = publish(path, note, original, profile, stable)
                except (OSError, subprocess.SubprocessError, *BAD_DATA):
                    report["save"] = "error"
            if report["save"] != "saved" and not stable():
                return invalidate()
    except (OSError, subprocess.SubprocessError, *BAD_DATA):
        return stop(report, "unavailable", save)
    return report


def exit_code(report):
    return 4 if report["save"] in ("conflict", "error") else EXITS[report["status"]]


def brief(report):
    """Keep the decision, per-case evidence, handoff state and coverage in the CLI response."""
    data = {k: v for k, v in report.items() if k not in ("criteria", "contract", "run") and v is not None}
    if contract := report.get("contract"):
        data["scope"] = contract["scope"]
    if run := report.get("run"):
        data["run"] = {"id": run["id"], "results": [
            {k: v for k, v in row.items() if k != "exit" and v != []} for row in run["results"]]}
    return data


def check(task, host, save=False, revision=None):
    """One invocation for unambiguous requests, still bound to a fresh inspection."""
    start = execute("inspect", task, host)
    if not start.get("basis") or start.get("question"):
        return stop(start, "conflict" if start.get("question") else start["reasons"][0]["code"], save)
    if revision is not None and start["revision"] != revision:
        return stop(start, "conflict", save)
    return execute("verify", task, host, start["basis"], save)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(allow_abbrev=False)
    parser.add_argument("action", choices=("inspect", "verify", "check"))
    parser.add_argument("--task", required=True)
    parser.add_argument("--host", required=True, choices=HOSTS)
    parser.add_argument("--basis")
    parser.add_argument("--revision", type=int, help="Require this revision for check")
    parser.add_argument("--brief", action="store_true")
    parser.add_argument("--save", action="store_true")
    args = parser.parse_args()
    if HERE.name == "candice" and HERE.parent.name == ".git":
        if not identifier(args.task) or DEVICE.fullmatch(args.task):
            parser.error("invalid task ID")
        PROFILE = HERE / (args.task + ".json")
    if args.action == "inspect" and (args.save or args.basis):
        parser.error("inspect is read-only")
    if args.action == "verify" and not HEX.fullmatch(args.basis or ""):
        parser.error("verify requires the basis from inspect")
    if args.action == "check" and args.basis is not None:
        parser.error("check computes a fresh basis")
    if args.action != "check" and args.revision is not None:
        parser.error("--revision requires check")
    try:
        if args.action == "check":
            response = check(args.task, args.host, args.save, args.revision)
        else:
            response = execute(args.action, args.task, args.host, args.basis, args.save)
        if args.brief or args.action == "check":
            response = brief(response)
        print(json.dumps(response, separators=(",", ":")))
        sys.exit(exit_code(response))
    except Exception:
        # Never echo the environment, raw probe data or a sensitive traceback.
        sys.exit(5)
