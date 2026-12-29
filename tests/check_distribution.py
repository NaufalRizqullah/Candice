"""Install the release by name from a temporary Python package index."""
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
VERSION = (ROOT / "candice_verify/CLI_VERSION").read_text(encoding="ascii").strip()


def prepare_index(root):
    dist = ROOT / "dist"
    stem = f"candice_verify-{VERSION}"
    expected = {f"{stem}-py3-none-any.whl", f"{stem}.tar.gz"}
    if {p.name for p in dist.iterdir()} != expected:
        raise SystemExit(f"Expected only {sorted(expected)} in dist/. Use a clean build directory.")

    package = root / "simple/candice-verify"
    package.mkdir(parents=True)
    links = ["<!doctype html><html><body>"]
    for name in sorted(expected):
        file = package / name
        shutil.copyfile(dist / name, file)
        digest = hashlib.sha256(file.read_bytes()).hexdigest()
        print(f"{digest}  {name}", flush=True)
        links.append(f'<a href="{name}#sha256={digest}">{name}</a>')
    links.append("</body></html>")
    (package / "index.html").write_text("\n".join(links), encoding="ascii")
    return package.parent.as_uri() + "/"


def check(root):
    index = prepare_index(root)
    commands = root / "bin"
    env = {k: v for k, v in os.environ.items() if not k.startswith(("PIP_", "PIPX_", "UV_"))}
    env.update(PIPX_HOME=str(root / "pipx"), PIPX_BIN_DIR=str(commands),
               PIPX_MAN_DIR=str(root / "man"), PIPX_DEFAULT_BACKEND="pip",
               PIPX_DEFAULT_PYTHON=sys.executable, PIP_CONFIG_FILE=os.devnull,
               PIP_DISABLE_PIP_VERSION_CHECK="1", PIP_NO_CACHE_DIR="1",
               UV_CACHE_DIR=str(root / "cache"), UV_TOOL_DIR=str(root / "tools"),
               UV_TOOL_BIN_DIR=str(root / "uv-bin"), UV_NO_CONFIG="1")
    env["PATH"] = str(commands) + os.pathsep + env["PATH"]

    def run(*args):
        return subprocess.check_output(args, cwd=root, env=env, text=True, timeout=180).strip()

    # Bootstrap pip before restricting both clients to the local index.
    run("pipx", "upgrade-shared")
    env.update(PIP_INDEX_URL=index, UV_DEFAULT_INDEX=index)
    run("pipx", "install", "candice-verify")
    suffix = ".exe" if os.name == "nt" else ""
    for cmd in (["uvx", "candice-verify"], [commands / ("candice" + suffix)],
                [commands / ("candice-verify" + suffix)]):
        actual = run(*cmd, "--version")
        if actual != f"Candice Verify {VERSION}":
            raise SystemExit(f"Unexpected version from {cmd}: {actual}")
        print(f"{Path(cmd[0]).name} | {actual}")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="candice-index-") as tmp:
        check(Path(tmp).resolve())
