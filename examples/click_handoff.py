"""Replay Click's short-help regression in a new checkout. No model account required."""
import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile

UPSTREAM = "https://github.com/pallets/click.git"
FIX = "f67c2bb6c2f055c1c7a57cd46c3697fc26a7742e"
BEFORE = "6d5bac5c712195cbfa9666ba0ecbf0573cdea356"
SOURCE = "src/click/utils.py"
CHANGE = "tests/test_utils/test_make_default_short_help.py::test_make_default_short_help"
CONTROL = "tests/test_utils/test_format_filename.py::test_filename_formatting"
TASK = "CLI-17"
SETUP = Path(__file__).resolve().parents[1] / "scripts/setup.py"
HOSTS = {"codex": "Codex", "claude-code": "Claude Code"}


def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root, timeout=120)


def prepare(root):
    # Never reuse a developer's checkout, even if the target looks empty.
    root.mkdir()
    print(f"Fetching pallets/click at {FIX[:8]} into a new checkout.", flush=True)
    git(root, "init", "--quiet", "--template=")
    git(root, "config", "--local", "core.autocrlf", "false")
    git(root, "fetch", "--quiet", "--no-tags", UPSTREAM, FIX)
    git(root, "checkout", "--quiet", "--detach", FIX)
    if git(root, "rev-parse", "HEAD", "HEAD^").decode().splitlines() != [FIX, BEFORE]:
        raise RuntimeError("Unexpected Click revision.")
    subprocess.run([sys.executable, "-I", "-B", str(SETUP), "init", TASK,
                    "--scope", "Keep abbreviations such as vs. inside short help.",
                    "--change", CHANGE, "--keep", CONTROL], cwd=root, check=True)
    if git(root, "status", "--porcelain"):
        raise RuntimeError("Setup left unexpected files in the checkout.")


def checker(root, host, action, *args):
    cmd = [sys.executable, "-I", "-B", ".git/candice/check.py", action,
           "--brief", "--host", host, "--task", TASK, *args]
    result = subprocess.run(cmd, cwd=root, stdout=subprocess.PIPE, timeout=150)
    if result.returncode not in (0, 1, 3):
        raise RuntimeError(f"{action} exited {result.returncode}: {result.stdout.decode()[:400]}")
    return json.loads(result.stdout)


def replay(root, reverse):
    first, second = ("claude-code", "codex") if reverse else ("codex", "claude-code")
    previous = {}

    def verify(host, expected):
        nonlocal previous
        read = checker(root, host, "inspect")
        history = read["history"]
        if (read["task"] != TASK or read["revision"] != 1 or read.get("run")
                or read["save"] != "not_requested"):
            raise RuntimeError("Expected a read-only inspection of CLI-17 revision 1.")
        if any(history.get(key) != value for key, value in previous.items()):
            raise RuntimeError("The previous run ID, host or result did not match the handoff.")
        if previous:
            print(f"  {HOSTS[host]} read {history['id']} ({history['status']}). "
                  f"Next: {read['next_case']}. No tests ran during the read.")
        elif history["state"] != "absent":
            raise RuntimeError("A fresh checkout already has saved history.")
        report = checker(root, host, "verify", "--basis", read["basis"], "--save")
        if report["status"] != expected or report["save"] != "saved":
            raise RuntimeError(f"Expected {expected} and a saved run. Received {report}")
        run_id = report["run"]["id"]
        if previous.get("id") == run_id:
            raise RuntimeError("Expected a fresh run ID.")
        previous = {"id": run_id, "host": host, "status": expected, "revision": 1}
        results = {r["id"]: r.get("actual") for r in report["run"]["results"]}
        if results != {"CASE-1": "FAIL" if expected == "Failed" else "PASS", "CASE-2": "PASS"}:
            raise RuntimeError(f"Unexpected results: {results}")
        print(f"  {HOSTS[host]} saved {run_id} | {expected} | "
              f"short help {results['CASE-1']} | filename {results['CASE-2']}", flush=True)

    print("\n1. Save a baseline with the fix in place.")
    verify(first, "Verified")
    print("\n2. Restore only the old implementation. Keep the newer tests.")
    source = root / SOURCE
    fixed = source.read_bytes()
    try:
        source.write_bytes(git(root, "show", f"{BEFORE}:{SOURCE}"))
        verify(second, "Failed")
    finally:
        source.write_bytes(fixed)
    print("\n3. Return the fix to the first session and recheck both selectors.")
    verify(first, "Verified")
    if git(root, "status", "--porcelain"):
        raise RuntimeError("The checkout was not restored cleanly.")
    print("\nVerified -> Failed -> Verified. The filename control passed in all three runs.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--reverse", action="store_true", help="Start and finish with Claude Code")
    modes.add_argument("--prepare", type=Path, metavar="NEW_DIR",
                       help="Create a new checkout for manual sessions, without running tests")
    args = parser.parse_args()
    if sys.version_info < (3, 11) or importlib.util.find_spec("pytest") is None:
        parser.error("Use Python 3.11+ with pytest installed in this interpreter.")
    if args.prepare:
        prepare(args.prepare.resolve())
        print(f"Ready for manual sessions in {args.prepare.resolve()}. No tests have run.")
        return
    print("Local CLI replay with host labels. No model sessions. Runs upstream Click tests.")
    with tempfile.TemporaryDirectory(prefix="candice-click-") as folder:
        root = Path(folder) / "click"
        prepare(root)
        replay(root, args.reverse)


if __name__ == "__main__":
    try:
        main()
    except (OSError, subprocess.SubprocessError, RuntimeError) as exc:
        sys.exit(f"Demo stopped. {exc}")
