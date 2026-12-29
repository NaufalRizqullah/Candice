"""Run Candice's existing setup and checker with the project's Python."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
if not (ROOT / "VERSION").is_file():  # Source checkout or editable installation.
    ROOT = ROOT.parent
# The bundled skill keeps its own VERSION for existing Skills CLI installations.
VERSION = Path(__file__).with_name("CLI_VERSION").read_text(encoding="ascii").strip()
SETUP = ("install", "init", "revise", "doctor")
READ = ("read", "inspect")
VERIFY = ("verify", "check", "resume")


def project_python(project, override):
    if override:
        # Keep the virtual environment path even when python is a symlink.
        python = Path(shutil.which(override) or override).absolute()
    else:
        env = project / ".venv"
        if not env.exists():
            active = os.environ.get("VIRTUAL_ENV")
            if not active:
                return sys.executable
            env = Path(active).absolute()
        python = env / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if not python.is_file():
        raise ValueError(f"Python not found at {python}. Use --python PATH.")
    # Detect an older project interpreter before it parses the bundled scripts.
    probe = subprocess.run([str(python), "-IB", "-c", "import sys; sys.exit(sys.version_info < (3, 11))"])
    if probe.returncode:
        raise ValueError(f"Use Python 3.11 or newer. Check {python} or pass --python PATH.")
    return str(python)


def show(report, read):
    ticket = report["task"]
    if report.get("revision") is not None:
        ticket += f" r{report['revision']}"
    status = "Read only (no tests run)" if read and report.get("basis") else report["status"]
    save = report["save"]
    print(f"{ticket} | {status}" + (f" | save: {save}" if save != "not_requested" else ""))
    if report.get("scope"):
        print(report["scope"])
    history = report.get("history", {})
    if history.get("id"):
        print(f"Previous | {history['id']} | {history['host']} | {history['status']}")
    run = report.get("run") or {}
    if run:
        print(f"Run | {run['id']}")
    tests = report.get("tests", {})
    rows = [(r["id"], r["actual"]) for r in run.get("results", [])]
    for case, actual in rows or [(case, "unmeasured") for case in tests]:
        print(f"{case} | {actual} | {tests.get(case, '')}")
    if report.get("dependency"):
        print(f"Missing dependency: {report['dependency']}. Check --python PATH.")
    if report.get("coverage", {}).get("review"):
        print("Review omitted tests before accepting the scope.")
    if report.get("reasons") and not (read and report.get("basis")):
        print("Reasons: " + ", ".join(dict.fromkeys(r["code"] for r in report["reasons"])))
    if report.get("next_case"):
        print(f"Next | {report['next_case']}")


def check(project, python, command, args):
    parser = argparse.ArgumentParser(prog=f"candice {command}", allow_abbrev=False)
    parser.add_argument("ticket", metavar="ID")
    parser.add_argument("--json", action="store_true", help="emit the checker's compact JSON")
    parser.add_argument("--host", choices=("codex", "claude-code"), help="host to record with --save")
    read = command in READ
    if not read:
        parser.add_argument("--save", action="store_true", help="save a handoff with an explicit --host")
        parser.add_argument("--revision", type=int, help="require this ticket revision")
    options = parser.parse_args(args)
    if not read and options.save and not options.host:
        parser.error("--save requires --host codex or --host claude-code")
    checker = project / ".git/candice/check.py"
    if not checker.is_file():
        raise ValueError("Missing project checker. Run candice install or candice init ID.")
    if checker.resolve() != checker or checker.read_bytes() != (ROOT / "scripts/candice.py").read_bytes():
        raise ValueError("Project checker differs from this CLI. Review the installation before continuing.")
    # v0.1.0 requires a host even on reads. Only a saved run records the label.
    cmd = [python, "-IB", str(checker), "inspect" if read else "check", "--brief",
           "--task", options.ticket, "--host", options.host or "codex"]
    if not read and options.revision is not None:
        cmd += ["--revision", str(options.revision)]
    if not read and options.save:
        cmd.append("--save")
    result = subprocess.run(cmd, cwd=project, stdout=subprocess.PIPE)
    if result.stdout:
        if options.json:
            sys.stdout.buffer.write(result.stdout)
        else:
            show(json.loads(result.stdout), read)
    elif result.returncode == 5:
        print("The checker stopped without a usable result.", file=sys.stderr)
    return result.returncode


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="candice", allow_abbrev=False, add_help=False,
        description="Verify Python changes and share local results across Codex and Claude Code.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""Commands:
  install       Install both project skills and the local checker
  init ID       Install and register a ticket without running tests
  revise ID     Update a ticket and preserve its history
  doctor [ID]   Check the installation and saved records
  read ID       Inspect a ticket without running tests (alias: inspect)
  verify ID     Test the current revision (aliases: check, resume)

Examples:
  candice init APP-42 --keep test_checkout
  candice verify APP-42 --host codex --save
  candice read APP-42 --json

Use candice COMMAND --help for options.""")
    parser.add_argument("--version", action="version", version=f"Candice Verify {VERSION}")
    parser.add_argument("-C", "--project", type=Path, default=Path.cwd(), help="trusted Git project root")
    parser.add_argument("--python", metavar="PATH", help="override project .venv or active interpreter")
    parser.add_argument("command", nargs="?", choices=SETUP + READ + VERIFY, metavar="COMMAND")
    options, rest = parser.parse_known_args(argv)
    if not options.command:
        if rest and rest not in (["-h"], ["--help"]):
            parser.error("unknown arguments: " + " ".join(rest))
        parser.print_help()
        return 0
    try:
        project = options.project.resolve(strict=True)
        help_only = "-h" in rest or "--help" in rest
        python = sys.executable if help_only else project_python(project, options.python)
        if options.command in SETUP:
            cmd = [python, "-IB", str(ROOT / "scripts/setup.py"), options.command, *rest]
            if help_only:
                help_text = subprocess.check_output(cmd[:3] + ["--help"], text=True)
                print(help_text.replace("setup.py", "candice"), end="")
                return 0
            return subprocess.run(cmd, cwd=project).returncode
        return check(project, python, options.command, rest)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Blocked | {exc}\n")


if __name__ == "__main__":
    sys.exit(main())
