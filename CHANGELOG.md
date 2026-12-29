# Changelog

## 0.1.2

- Use one version for the Python distribution, both CLI commands, the bundled skill and the GitHub ZIP. Release checks verify the standalone installer's version and ZIP checksum.
- Run setup directly from the verified ZIP. Existing, unmodified 0.1.0 Skills CLI installations can keep their files, local tickets and saved results during the upgrade.
- Build the PyPI quick start from the GitHub README. Link to the latest PyPI release and update the pipx installation guide.

## 0.1.1 on PyPI

- Added the Candice banner, a Click regression replay and a copyable Codex to Claude Code handoff to the PyPI description.
- Separated the Python package version from the bundled skill version. The CLI reports `0.1.1` and keeps the same `0.1.0` skill files used by the GitHub installer and Skills CLI.

## 0.1.0 on PyPI — 2026-12-29

- Published [candice-verify 0.1.0](https://pypi.org/project/candice-verify/0.1.0/) through GitHub Actions using Trusted Publishing. Run `uvx candice-verify --help` or install both commands with `pipx install candice-verify`.
- Added a manual release workflow that defaults to a preview and tests installation by package name.
- Added a native Python CLI with local wheel and source builds, uvx and pipx support, and project interpreter selection. It shares existing GitHub and Skills CLI tickets and handoffs.

## GitHub installer and Skills CLI updates

- Added project-local installation with `npx skills add` for Codex and Claude Code. The Python installer recognizes shared and copied skill folders, preserves ticket history and excludes bundled tests from project discovery.
- Documented direct GitHub installation on Windows, macOS and Linux. The optional shell shortcut is now `candice_setup` to avoid shadowing the native `candice` command.
- Piped installs fetch the pinned release even if the target project contains a ZIP with the same name. A saved installer still supports an adjacent offline ZIP.
- Added a standalone installer for the published v0.1.0 package. It checks the ZIP digest before running setup and accepts a local copy for offline use.
- Added a reproducible Click regression demo and a manual two-way handoff guide for Codex and Claude Code.

## 0.1.0 on GitHub

Initial release of Candice Verify, a project-local skill for Codex and Claude Code.

- Register a ticket with existing unittest or pytest tests. Mark the tests that prove a change and the controls that must keep passing.
- Review related tests left out of the selection. Incomplete evidence produces `Partial` even when every selected test passes.
- Read, verify, and resume a ticket in the same checkout. Saved runs include the revision, host, result, and next case.
- Install or update both adapters with one Python command. Check the installation with `doctor` and the package version with `--version`.
- Build the portable ZIP and SHA-256 checksum with `python -I -B pack.py`.

### Compatibility

Requires Python 3.11 or newer and a regular Git checkout with a commit. Projects using pytest must provide it in the selected interpreter. Test selection is limited to 32 selectors per ticket. Profiles and saved runs stay local to a checkout.

For installations from before 0.1.0, run `install` from the new package, then `doctor`. Review any customized adapter files before upgrading. See the [setup guide](README.md#quick-start) for instructions.
