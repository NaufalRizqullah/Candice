"""Build a portable skill ZIP from an explicit file list using only Python."""
import argparse
import hashlib
import re
import runpy
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parent
NAME = "candice-verify"
VERSION = (ROOT / "VERSION").read_text(encoding="ascii").strip()
if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", VERSION):
    raise ValueError("Expected a release version such as 0.1.0")
FILES = ("SKILL.md", "agents/openai.yaml", "assets/candice.svg", "assets/candice.png",
         "assets/banner.png", "scripts/setup.py", "scripts/candice.py", "scripts/probe.py",
         "scripts/pytest_probe.py", "LICENSE", "README.md", "VERSION")


def build(folder=ROOT / ".candice/releases" / f"v{VERSION}"):
    archive = folder / f"{NAME}-v{VERSION}.zip"
    checksum = archive.with_suffix(".zip.sha256")
    if archive.resolve() != archive or checksum.resolve() != checksum:
        raise ValueError("The output path must be absolute and free of symbolic links.")
    if any((ROOT / name).resolve() != ROOT / name for name in FILES):
        raise ValueError("Refusing to package linked files.")
    entries = {f"{NAME}/{key}": (ROOT / key).read_bytes() for key in FILES}
    folder.mkdir(parents=True, exist_ok=True)
    if not archive.exists():
        with zipfile.ZipFile(archive, "x") as z:
            for name, data in entries.items():
                info = zipfile.ZipInfo(name)
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                # Store the small payload so the installer pin is independent of zlib.
                z.writestr(info, data)
    with zipfile.ZipFile(archive) as z:
        if z.namelist() != list(entries) or any(z.read(k) != v for k, v in entries.items()):
            raise FileExistsError(f"The existing ZIP differs. Move {archive} before building a new package.")
    record = f"{hashlib.sha256(archive.read_bytes()).hexdigest()}  {archive.name}\n".encode("ascii")
    if checksum.exists():
        if checksum.read_bytes() != record:
            raise FileExistsError(f"Checksum mismatch. Inspect the existing file {checksum}.")
    else:
        with checksum.open("xb") as stream:
            stream.write(record)
    return archive


def check_installer(archive):
    installer = runpy.run_path(str(ROOT / "install.py"))
    if installer["VERSION"] != VERSION or installer["ARCHIVE"] != archive.name:
        raise ValueError("Align install.py with VERSION and rebuild the release ZIP.")
    if hashlib.sha256(archive.read_bytes()).hexdigest() != installer["SHA256"]:
        raise ValueError("The ZIP differs from install.py. Review the release before updating SHA256.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-installer", action="store_true",
                        help="Check the release version and ZIP digest against install.py.")
    args = parser.parse_args()
    output = build()
    print(output)
    print(output.with_suffix(".zip.sha256").read_text(encoding="ascii").strip())
    if args.check_installer:
        check_installer(output)
        print("OK | Installer version and SHA-256 match the skill ZIP.")
