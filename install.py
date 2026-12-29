"""Install Candice Verify in a trusted Git project with Python 3.11+.

From the target project, run python -IB /path/to/install.py [init TICKET ...].
With no arguments, install both adapters. Add init TICKET to register tests.
For offline use, place the original release ZIP beside the saved installer.
When reading the installer from stdin, always download the pinned release.
"""
import hashlib
from http.client import HTTPException
import io
from pathlib import Path
import subprocess
import sys
import tempfile
from urllib.request import urlopen
import zipfile

VERSION = "0.1.2"
ARCHIVE = f"candice-verify-v{VERSION}.zip"
URL = f"https://github.com/NaufalRizqullah/Candice/releases/download/v{VERSION}/{ARCHIVE}"
SHA256 = "69a5d0415f032ed33f8c05db81d1d90eca41e046a1156e7c23b2484193fb609d"
LIMIT = 2 * 1024 * 1024


def package():
    # Piped code has no adjacent files. A project ZIP belongs to the project.
    local = None if __file__ == "<stdin>" else Path(__file__).resolve().with_name(ARCHIVE)
    if local is not None and local.is_file():
        stream = local.open("rb")
    else:
        print(f"Downloading {ARCHIVE} from GitHub...", flush=True)
        stream = urlopen(URL, timeout=30)
    with stream:
        data = stream.read(LIMIT + 1)
    if hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError(f"SHA-256 mismatch for {ARCHIVE}. Check the download or adjacent ZIP.")
    return data


def main(args):
    if sys.version_info < (3, 11):
        raise ValueError("Use Python 3.11 or newer.")
    if args == ["--version"]:
        print(f"Candice Verify {VERSION}")
        return 0
    if args in (["-h"], ["--help"]):
        print(__doc__)
        print("Commands: install, init ID, revise ID, doctor [ID]. Use init --help for test options.")
        print(f"Release: {URL}\nSHA-256: {SHA256}")
        return 0
    # A project path alone implies install. Keep explicit commands in either order.
    target_only = ((len(args) == 2 and args[0] in ("-C", "--project")) or
                   (len(args) == 1 and args[0].startswith(("--project=", "-C"))))
    if not args or target_only:
        args = ["install", *args]
    data = package()
    print(f"Verified {ARCHIVE} (SHA-256).", flush=True)
    with tempfile.TemporaryDirectory(prefix="candice-install-") as folder:
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            archive.extractall(folder)
        root = Path(folder) / "candice-verify"
        setup = root / "scripts/setup.py"
        return subprocess.run([sys.executable, "-I", "-B", str(setup), *args]).returncode


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (OSError, HTTPException, ValueError, zipfile.BadZipFile) as exc:
        sys.exit(f"Installation stopped. {exc}")
