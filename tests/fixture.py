"""Isolated worktree with a synthetic oracle for the core protocol tests."""
import copy
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import uuid

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import candice

TASK = "ONG-17"
OLD = '''def shipping(area, amount):
    free = area == "REG" and amount > 100000
    return 0 if free else 10000
'''
FIXED = OLD.replace("> 100000", ">= 100000")
REGRESSION = FIXED.replace(">= 100000", ">= 100000 or amount >= 150000")


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def shipping_contracts():
    def case(area, amount, prior, expected):
        text = "Standard" if area == "REG" else "Special zone"
        return dict(id=f"{area}-{amount}", input=f"{text} IDR {amount:,}",
                    prior=prior, expected=expected)

    current = dict(task=TASK, revision=2, source="ONG-17-R2",
                   scope="Standard and special-zone shipping for five order amounts in Indonesian rupiah.",
                   criteria=[
        dict(id="AC-1", kind="changed",
             rule="Standard shipping is free for orders of IDR 100,000 or more.",
             cases=[case("REG", 100000, "PAID", "FREE")]),
        dict(id="AC-2", kind="kept", rule="Special zones still pay for shipping.",
             cases=[case("SPECIAL", amt, "PAID", "PAID") for amt in (100001, 150000)]),
        dict(id="AC-3", kind="kept",
             rule="Standard shipping fees stay the same above and below the threshold.",
             cases=[case("REG", 99999, "PAID", "PAID"), case("REG", 100001, "FREE", "FREE")]),
    ])
    old = copy.deepcopy(current)
    old.update(revision=1, source="ONG-17-R1")
    old["criteria"][0].update(kind="new", rule="Standard shipping is free only for orders over IDR 100,000.")
    for example in candice.cases(old):
        example.update(expected=example["prior"], prior=None)
    return [old, current]


def setup(base):
    """Only creates new paths. The initial commit belongs to the disposable repo."""
    base = base.resolve()
    root, trusted = base / "worktree", base / "trusted"
    base.mkdir(parents=True, exist_ok=True)
    if any(base.iterdir()):
        raise ValueError("Use a new or empty directory")
    trusted.mkdir()
    root.mkdir()
    shutil.copyfile(candice.__file__, trusted / "candice.py")
    shutil.copyfile(HERE / "fixture_probe.py", trusted / "probe.py")
    (root / ".candice/local").mkdir(parents=True)
    (root / ".gitignore").write_text("/.candice/local/\n/fixture.json\n", encoding="ascii")
    (root / "app.py").write_text(OLD, encoding="utf-8")
    (root / "title.txt").write_text("Shipping\n", encoding="ascii")
    write_json(root / "fixture.json", {"currency": "IDR"})
    contracts = shipping_contracts()
    profile = dict(root=str(root), worktree="DEMO-" + uuid.uuid4().hex.upper(),
                   git=shutil.which("git"), probe=candice.digest((trusted / "probe.py").read_bytes()),
                   contracts=contracts, checks={
                       c["id"]: dict(input=c["input"], labels=["FREE", "PAID", "INVALID-FEE"])
                       for c in candice.cases(contracts[-1])},
                   pending={}, allow_save=True)
    if not profile["git"]:
        raise RuntimeError("Git required")
    write_json(trusted / "profile.json", profile)
    for args in (["init", "-q", "--template="], ["add", "."],
                 ["-c", "user.name=Candice Fixture", "-c", "user.email=fixture@example.invalid",
                  "commit", "-qm", "Synthetic ONG-17 baseline"]):
        subprocess.run([profile["git"], *args], cwd=root, check=True, capture_output=True,
                       env={**candice.ENV, "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull})
    return root, profile


def cli(root, action, host="codex", task=TASK, basis=None, save=False):
    argv = [sys.executable, "-I", "-B", str(root.parent / "trusted/candice.py"), action,
            "--host", host, "--task", task]
    if basis:
        argv.extend(["--basis", basis])
    if save:
        argv.append("--save")
    process = subprocess.run(argv, cwd=root, capture_output=True, timeout=150)
    if not process.stdout:
        raise RuntimeError(f"CLI stopped with exit {process.returncode}")
    result = json.loads(process.stdout)
    if process.returncode != candice.exit_code(result):
        raise RuntimeError("Inconsistent exit status")
    return result
