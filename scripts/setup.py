"""Set up Candice in a trusted Git checkout without running project tests."""
import argparse
import ast
from copy import deepcopy
import json
import os
from pathlib import Path
import secrets
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
VERSION = (HERE.parent / "VERSION").read_text(encoding="ascii").strip()
sys.path.insert(0, str(HERE))
import candice as core

PRIVATE = Path(".git/candice")
LOCAL = Path(".candice/local")
SKILL = "candice-verify"
CODEX = Path(".agents/skills") / SKILL
CLAUDE = Path(".claude/skills") / SKILL
# The previous Skills CLI bundle shipped with both Python 0.1.0 and 0.1.1.
# Its other managed files must still match the current package byte for byte.
LEGACY_SETUP = (b"0.1.0\n", "f50e906c63cce39df9a7332bfee1f628bbe1c62092ad98599a8798d634b7c554")
# Only known, unmodified assets may be upgraded by an explicit install.
STAGE_06 = {
    CODEX / "SKILL.md": "fb9eb9773e1a4e4bff515de557e1e222d9a80be0f3d23fde51d7f0c7ce6684aa",
    CODEX / "agents/openai.yaml": "a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94",
    CLAUDE / "SKILL.md": "32a3877c7a53b4108426a191654ff87c98ffd27eca75a70fef67dc457867bf10",
}
STAGE_07 = {
    CODEX / "SKILL.md": "74af8ab427ceaf1bb8ad60a5d800e6fa7ab1bd5c55bbfce950959fc3a816d76a",
    CLAUDE / "SKILL.md": "f7b3d59d02f3a9653445251bf073c671b96c1b370d3c0b7c4abf1b1f81cfd9c3",
    PRIVATE / "check.py": "7c5c170ade8580e703254e3726eb8d8bbec24de75eebed0cfbeb39bebb831e2e",
}
STAGE_09 = {
    CODEX / "SKILL.md": "6005d38f11fba9e6efcb004b2fc9d829fde90324cf2cfc6a5b189c78fff163c6",
    CODEX / "agents/openai.yaml": "da4a401749d7b7596db0603fc129f99524ca473dcf7c49518bdf6fd90d8465a4",
    CLAUDE / "SKILL.md": "f345906ae4313d6a9bc71ee1c5b49a142d073f30fa11761ee2f4bfa55aec9a37",
}
STAGE_09_EN = {
    PRIVATE / "check.py": "bec6cbbd986beb5c8538c1899922e14300829fa9c3acfcc5bf03c373008a51fb",
    CODEX / "agents/openai.yaml": "0e59de5514a76bd2100e05fb4dbe7ae70956daaa5a6d6437a35b150c0a9b2944",
}


def previous_version(path, data):
    value = core.digest(data.replace(b"\r\n", b"\n"))
    for version, files in (("06", STAGE_06), ("07", STAGE_07), ("09", STAGE_09), ("09", STAGE_09_EN)):
        if files.get(path) == value:
            return version
    return None


def require(ok, message):
    if not ok:
        raise ValueError(message)


def local_file(path):
    require(path.parts and not path.anchor and ".." not in path.parts, "Use a path relative to the project root.")
    for item in (*reversed(path.parents), path):
        try:
            core.safe_path(item)
        except FileNotFoundError:
            pass


def discover(profile):
    """Read source, without importing project code or asking a runner to collect."""
    paths = core.git(profile, "ls-files", "--cached", "--others", "--exclude-standard", "-z")
    tests = {}
    for raw in sorted(set(paths.split(b"\0")[:-1])):
        path = Path(raw.decode())
        # A first Skills CLI init runs before the local Git excludes exist.
        if path.is_relative_to(CODEX) or path.is_relative_to(CLAUDE):
            continue
        if not (path.match("test*.py") or path.match("*_test.py")) or not path.exists():
            continue
        local_file(path)
        source = path.read_bytes()
        tree = ast.parse(source, filename=str(path))
        bases = {"TestCase", "IsolatedAsyncioTestCase"}
        groups = [("", tree.body, True)]
        for cls in tree.body:
            if not isinstance(cls, ast.ClassDef):
                continue
            unit = any(ast.unparse(base).split(".")[-1] in bases for base in cls.bases)
            if unit:
                bases.add(cls.name)
            if unit or cls.name.startswith("Test"):
                groups.append((cls.name, cls.body, not unit))
        for name, body, pytest in groups:
            for func in body:
                if not isinstance(func, (ast.FunctionDef, ast.AsyncFunctionDef)) or not func.name.startswith("test"):
                    continue
                prefix = name + ("::" if pytest else ".") if name else ""
                key = f"{path.as_posix()}::{prefix}{func.name}"
                require(key not in tests, f"Duplicate test selector {key}.")
                tests[key] = {"path": path.as_posix(), "class": name or None, "method": func.name,
                              "digest": core.digest(source)}
                if pytest:
                    tests[key]["runner"] = "pytest"
    return tests


def resolve(selector, tests):
    if selector in tests:
        return selector
    require(selector.isidentifier() and selector.startswith("test"),
            f"Unknown selector {selector}. Use a unique test name or the full selector.")
    matches = [key for key, test in tests.items() if test["method"] == selector]
    require(len(matches) <= 1, f"Ambiguous test name. Choose one of {matches}.")
    return matches[0] if matches else selector


def enroll(profile, args):
    tests = discover(profile)
    contracts = profile["contracts"]
    migrate = "coverage" not in profile
    previous = contracts[-1] if contracts else None
    require(previous or not args.scope or args.change,
            "Use --change with --scope. Omit --scope for regression checks only.")
    acs = deepcopy(previous["criteria"]) if previous else []
    rev = len(contracts) + 1
    for ac in acs:
        ac["kind"] = "kept"
        ac["cases"][0]["prior"] = "PASS"
    # Stable per-case selectors prevent a later same-named method silently taking over.
    known = profile["selectors"]
    for cid, selector in known.items():
        if selector not in tests and "::" not in selector:
            known[cid] = resolve(selector, tests)
    requested = [(resolve(name, tests), kind)
                 for kind, names in (("changed", args.change), ("kept", args.keep))
                 for name in names]
    if previous and args.scope and previous["scope"] != args.scope:
        require(args.change or args.equivalent,
                "Use --change for a new requirement or --equivalent for a wording change.")
    require(not args.equivalent or (previous and args.scope and not args.change),
            "Use --equivalent only with a revised --scope that preserves the behavior.")
    if not requested and not previous:
        requested = [(name, "kept") for name in tests]
    require(len(set(k for k, _ in requested)) == len(requested), "Select each test only once.")
    for selector, kind in requested:
        if selector in known.values():
            require(kind == "kept", "Choose a new test that distinguishes the new behavior.")
            continue
        n = len(acs) + 1
        cid = f"CASE-{n}"
        known[cid] = selector
        name = selector.rsplit("::", 1)[-1].rsplit(".", 1)[-1]
        rule = args.scope if kind == "changed" else name
        acs.append(dict(id=f"AC-{n}", kind=kind, rule=rule,
                        cases=[dict(id=cid, input=name, prior=None, expected="PASS")]))
        profile["checks"][cid] = dict(input=name, labels=["PASS", "FAIL"])
    require(acs, "No supported tests found. Add a unittest or pytest test, "
            "or register a pending test with --scope and --change.")
    require(len(acs) <= 32, "More than 32 tests selected. Narrow the selection with --keep test_name "
            "or use --scope and --change for new behavior.")
    require(not args.change or args.scope, "Describe the expected behavior with --scope when using --change.")
    scope = args.scope or (previous["scope"] if previous else "Regression checks for the selected tests")
    selected = {cid: tests[name] for cid, name in known.items() if name in tests}
    for cid, old in profile["unittest"].items():
        if cid in selected and old != selected[cid]:
            require(args.accept_tests,
                    "A selected test file changed. Review the diff before using revise with --accept-tests.")
    contract = dict(task=args.task, revision=rev, source=f"LOCAL-R{rev}", scope=scope, criteria=acs)
    # Review only siblings, never enroll or run unrelated tests without consent.
    groups = {(t["path"], t["class"]) for t in selected.values()}
    omitted = sorted(key for key, t in tests.items() if key not in known.values()
                     and (t["path"], t["class"]) in groups)
    changed = [ac["cases"][0]["id"] for c in [*contracts, contract]
               for ac in c["criteria"] if ac["kind"] == "changed"]
    review = bool(changed and omitted and not args.accept_scope)
    require(not args.accept_scope or (changed and omitted),
            "Use --accept-scope only to acknowledge intentionally omitted related tests.")
    if review:
        profile.setdefault("scope_pending", []).append(rev)
    profile["coverage"] = dict(changed=changed, omitted=len(omitted), examples=omitted[:5],
                               review=review, mode="change" if changed else "regression")
    if any(t.get("runner") == "pytest" for t in selected.values()):
        profile["pytest_probe"] = core.file_hash(HERE / "pytest_probe.py")
    require(not previous or selected != profile["unittest"] or len(acs) != len(previous["criteria"])
            or scope != previous["scope"] or set(args.input) - set(profile["inputs"])
            or migrate
            or (args.accept_scope and rev - 1 in profile.get("scope_pending", [])),
            "No changes to register for a new revision.")
    contracts.append(contract)
    profile["unittest"] = selected
    for name in args.input:
        path = Path(name)
        local_file(path)
        require(path.is_file() and path.parts[0].lower() not in (".git", ".candice"),
                "Each extra input must be a readable project file.")
        if path.as_posix() not in profile["inputs"]:
            profile["inputs"].append(path.as_posix())
    core.validate_sources(profile, args.task)
    return contract


def assets():
    template = HERE.parent
    # The standalone adapters retain the v0.1.0 format. Skills CLI shares one
    # host-neutral template and ships its own setup instructions.
    body = (template / "SKILL.md").read_text(encoding="utf-8").split("\n## Skills CLI\n")[0]
    body = body.replace("disable-model-invocation: true\n", "").replace("--host HOST", "--host codex")
    return {
        PRIVATE / "LICENSE": (template / "LICENSE").read_bytes(),
        PRIVATE / "check.py": Path(core.__file__).read_bytes(),
        PRIVATE / "probe.py": (HERE / "probe.py").read_bytes(),
        PRIVATE / "pytest_probe.py": (HERE / "pytest_probe.py").read_bytes(),
        LOCAL / ".gitignore": b"*\n",
        CODEX / ".gitignore": b"*\n",
        CLAUDE / ".gitignore": b"*\n",
        CODEX / "SKILL.md": body.encode(),
        CODEX / "agents/openai.yaml": (template / "agents/openai.yaml").read_bytes(),
        CODEX / "assets/candice.svg": (template / "assets/candice.svg").read_bytes(),
        CODEX / "assets/candice.png": (template / "assets/candice.png").read_bytes(),
        CLAUDE / "SKILL.md": body.replace("--host codex", "--host claude-code").replace(
            "\n---\n", "\ndisable-model-invocation: true\n---\n", 1).encode(),
    }


def managed_skills():
    """Recognize Skills CLI copies and its one supported Claude -> Codex link."""
    managed = set()
    for folder in (CODEX, CLAUDE):
        local_file(folder.parent)
        if folder == CLAUDE and folder.is_dir() and folder.resolve() != Path.cwd().resolve() / folder:
            require(CODEX in managed and folder.resolve(strict=True) == CODEX.resolve(strict=True),
                    "Unexpected Claude skill link. Check the Skills CLI installation.")
            managed.add(folder)
            continue
        setup = folder / "scripts/setup.py"
        local_file(setup)
        if not setup.is_file():
            continue
        version = folder / "VERSION"
        local_file(version)
        current = ((HERE.parent / "VERSION").read_bytes(), core.file_hash(HERE / "setup.py"))
        installed = (core.read_bytes(version), core.file_hash(setup)) if version.is_file() else None
        require(installed in (current, LEGACY_SETUP),
                f"Different or incomplete Skills CLI package at {folder}. Review it before updating.")
        for name in ("SKILL.md", "agents/openai.yaml", "assets/candice.svg", "assets/candice.png",
                     "scripts/candice.py", "scripts/probe.py", "scripts/pytest_probe.py", "LICENSE"):
            path = folder / name
            local_file(path)
            require(path.is_file() and core.file_hash(path) == core.file_hash(HERE.parent / name),
                    f"Different or incomplete Skills CLI package at {path}. Review it before updating.")
        if installed == LEGACY_SETUP:
            print(f"Keeping the compatible 0.1.0 skill at {folder}. Update it through Skills CLI.")
        managed.add(folder)
    return managed


def exclude_skills(managed, action):
    # The CLI copies this repository's tests and may link the Claude directory.
    # Keep these exact project-local paths out of Git discovery and snapshots.
    if not managed:
        return
    exclude = Path(".git/info/exclude")
    local_file(exclude)
    original = core.read_bytes(exclude) if exclude.exists() else b""
    rules = [b"/" + path.as_posix().encode() for path in sorted(managed)]
    missing = [rule for rule in rules if rule not in original.splitlines()]
    if missing:
        require(action in ("install", "init"), "Run install to finish the Skills CLI setup.")
        exclude.parent.mkdir(exist_ok=True)
        with exclude.open("ab") as stream:
            if original and not original.endswith(b"\n"):
                stream.write(b"\n")
            stream.write(b"\n".join(missing) + b"\n")


def plan_assets(project, action):
    require(not core.git(project, "ls-files", "--", str(LOCAL), str(CODEX), str(CLAUDE)),
            "Git already tracks files in a local Candice directory. Review them before installing.")
    managed = managed_skills()
    changes = {}
    for path, data in assets().items():
        if any(path.is_relative_to(folder) for folder in managed):
            continue
        local_file(path)
        if path.exists():
            current = core.read_bytes(path)
            if current == data:
                continue
            version = previous_version(path, current)
            require(version, f"Local file differs. Refusing to overwrite {path}.")
            require(action == "install", f"Found a Stage {version} file at {path}. Run install to upgrade.")
        require(action != "doctor", f"Missing {path}. Run install to restore it.")
        changes[path] = data
    return changes, managed


def replace_file(path, data):
    temp = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
            temp = Path(stream.name)
            stream.write(data)
        os.replace(temp, path)
    finally:
        if temp:
            temp.unlink(missing_ok=True)


def write_assets(changes):
    for path, content in changes.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        local_file(path)
        if path.exists():
            current = core.read_bytes(path)
            require(previous_version(path, current),
                    f"The file {path} changed during setup.")
            replace_file(path, content)
        else:
            with path.open("xb") as stream:
                stream.write(content)


def load_profile(project, config):
    require(config.is_file(), "Register the ticket with init first.")
    profile = core.strict_json(core.read_bytes(config))
    core.validate_sources(profile, config.stem)
    require(profile["root"] == project["root"] and profile["git"] == project["git"],
            "The project root or Git executable differs from the saved profile.")
    return profile


def doctor(project, task):
    tasks = [task] if task else sorted(path.stem for path in PRIVATE.glob("*.json"))
    require(tasks, "No tickets registered. Run init ID to select tests.")
    for name in tasks:
        config = PRIVATE / f"{name}.json"
        local_file(config)
        profile = load_profile(project, config)
        require(profile["probe"] == core.file_hash(PRIVATE / "probe.py"),
                "The unittest runner differs from the saved profile.")
        if "pytest_probe" in profile:
            require(profile["pytest_probe"] == core.file_hash(PRIVATE / "pytest_probe.py"),
                    "The pytest runner differs from the saved profile.")
            require(core.has_pytest(), "pytest is unavailable. Use a project interpreter that has pytest installed.")
        note = LOCAL / config.name
        require(core.history(note, profile)[2] != "invalid", f"Cannot read or validate the handoff file {note}.")
        for lock in (config.with_suffix(".lock"), note.with_suffix(".lock")):
            require(not lock.exists(), f"Check for a running process before handling the lock file {lock}.")
        permission = "enabled" if profile["allow_save"] else "disabled"
        print(f"{name} r{profile['contracts'][-1]['revision']} | saving {permission} in profile")
    print("OK | Both host adapters match. Host permissions and tests were not checked.")
    print(f"Codex  $candice-verify read {tasks[0]}")
    print(f"Claude Code  /candice-verify read {tasks[0]}")


def install(args):
    require(sys.version_info >= (3, 11), "Use Python 3.11 or later.")
    if args.action in ("init", "revise"):
        require(args.task, f"Provide a ticket ID with {args.action}.")
    if args.action == "install":
        require(args.task is None, "Use init ID to register a ticket.")
    if args.action in ("doctor", "install"):
        require(not (args.scope or args.keep or args.change or args.input or args.accept_tests or args.equivalent or args.accept_scope),
                "Test options are available only with init and revise.")
    if args.task is not None:
        require(core.identifier(args.task) and not core.DEVICE.fullmatch(args.task),
                "Use a ticket ID such as APP-42.")
    git = shutil.which("git")
    require(git and Path(git).is_absolute(), "Git was not found on PATH.")
    os.chdir(args.project)
    require(Path(".git").is_dir(), "Use --project PATH to select the root of a regular Git checkout.")
    local_file(PRIVATE)
    project = dict(root=str(Path.cwd().resolve(strict=True)), git=git, unittest={}, inputs=[])
    changes, managed = plan_assets(project, args.action)
    if args.action in ("doctor", "install"):
        exclude_skills(managed, args.action)
        core.tree_digest(project)
        print(f"Candice Verify {VERSION} | {Path.cwd()} | Python {sys.version.split()[0]} | "
              f"{core.git(project, '--version').decode().strip()}")
        if args.action == "doctor":
            return doctor(project, args.task)
        write_assets(changes)
        print(f"OK | {len(changes)} file{'s' if len(changes) != 1 else ''} installed for Codex and Claude Code. "
              "Use init ID for a new ticket or doctor to check an existing installation.")
        return
    config = PRIVATE / f"{args.task}.json"
    local_file(config)
    if args.action == "init":
        require(not config.exists(), "Ticket already registered. Use revise to update it.")
        note = LOCAL / config.name
        local_file(note)
        require(not note.exists(), f"The handoff file {note} already exists. Check the original profile before continuing.")
        profile = dict(project, worktree="WT-" + secrets.token_hex(12).upper(),
                       probe=core.file_hash(HERE / "probe.py"), contracts=[], checks={},
                       pending={}, selectors={}, allow_save=True)
    else:
        profile = load_profile(project, config)
    before = core.digest(profile)
    contract = enroll(profile, args)
    exclude_skills(managed, args.action)
    core.tree_digest(profile)
    data = (json.dumps(profile, ensure_ascii=False, indent=2) + "\n").encode()
    require(len(data) <= core.LIMIT, "The ticket profile exceeds the size limit.")
    core.strict_json(data)
    PRIVATE.mkdir(exist_ok=True)
    lock = config.with_suffix(".lock")
    lock.touch(exist_ok=False)
    try:
        if args.action == "init":
            require(not config.exists(), "Another session already created this ticket.")
        else:
            require(core.digest(core.strict_json(core.read_bytes(config))) == before,
                    "The ticket revision changed during setup.")
        write_assets(changes)
        replace_file(config, data)
    finally:
        lock.unlink(missing_ok=True)
    print(f"{args.task} r{contract['revision']} | {contract['scope']}")
    for cid, name in profile["selectors"].items():
        print(cid, name, "ready" if cid in profile["unittest"] else "missing")
    cov = profile["coverage"]
    print(f"{cov['mode']} | change tests = {len(cov['changed'])} | omitted related tests = {cov['omitted']}")
    if cov["review"]:
        print(*cov["examples"], sep="\n")
        print("Passing tests will yield Partial. Use revise to add coverage "
              "or review the omissions before using --accept-scope.")
    if "pytest_probe" in profile and not core.has_pytest():
        print("pytest is unavailable. For verification, use an interpreter with pytest installed.")
    print(f"Open a new session in {Path.cwd()} and choose a command for your host.")
    print(f"Codex  $candice-verify verify {args.task} and save")
    print(f"Claude Code  /candice-verify verify {args.task} and save")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--version", action="version", version=f"Candice Verify {VERSION}")
    parser.add_argument("action", choices=("init", "revise", "install", "doctor"),
                        help="init sets up a ticket and both adapters, revise updates a ticket, "
                             "install repairs or upgrades the adapters, and doctor checks the installation")
    parser.add_argument("task", nargs="?", help="ticket ID for init, revise, or doctor")
    parser.add_argument("-C", "--project", default=".", help="target Git project root (defaults to the current directory)")
    parser.add_argument("--scope", help="expected behavior, up to 180 characters")
    parser.add_argument("--change", action="append", default=[], help="test that distinguishes the new behavior (repeatable)")
    parser.add_argument("--keep", action="append", default=[], help="regression control to keep passing (repeatable)")
    parser.add_argument("--input", action="append", default=[], help="extra project input ignored by Git (repeatable)")
    parser.add_argument("--equivalent", action="store_true", help="confirm that rewording preserves the requirement")
    parser.add_argument("--accept-tests", action="store_true", help="accept reviewed changes to selected test files")
    parser.add_argument("--accept-scope", action="store_true", help="acknowledge reviewed omissions of related tests")
    try:
        install(parser.parse_args())
    except (OSError, SyntaxError, subprocess.SubprocessError, *core.BAD_DATA) as exc:
        parser.exit(2, f"Blocked | {exc}\n")
