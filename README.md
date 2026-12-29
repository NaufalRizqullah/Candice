# ![Candice Verify](assets/banner.png)

**[PyPI v0.1.0](https://pypi.org/project/candice-verify/0.1.0/)** · Python 3.11+ · unittest & pytest · [MIT](LICENSE)

**Pick up a code change in a new session and check that it still works.** Candice Verify is a project-local skill for Codex and Claude Code. It connects a ticket ID to a requirement, a set of Python tests, and a history of verification runs.

[Install from PyPI](#install-by-name-from-pypi) · [Install from GitHub](#one-command-setup) · [Install with npx](#install-with-npx-skills) · [Click demo](#replay-a-real-regression) · [Example ticket](#example-ticket) · [Session handoff](#session-handoff) · [Results](#reading-results) · [CLI](#command-line-reference)

## Start with PyPI

With [uv](https://docs.astral.sh/uv/getting-started/installation/), run these commands from a trusted Git project with Python 3.11+, at least one commit, and existing unittest or pytest tests. Replace `APP-42` with a new ticket ID.

```sh
uvx candice-verify init APP-42
uvx candice-verify verify APP-42
```

`init` installs both project skills and registers tests. `verify` runs them. If the ticket already exists, skip `init`. For more than 32 test selectors, [choose the tests explicitly](#example-ticket). Keep your test dependencies in the project's `.venv` or [choose the Python interpreter](#verify-a-ticket).

To install once, run `pipx install candice-verify` and use `candice` in place of `uvx candice-verify`. See the [Python CLI guide](#native-python-cli) for setup and handoffs.

## One-command setup

At the root of a **trusted Git project**, activate your Python 3.11+ environment. Use a regular checkout with at least one commit. Pick one command below to run the [installer from GitHub main](https://github.com/NaufalRizqullah/Candice/blob/main/install.py). No Candice clone or global installation is required.

**Windows · PowerShell**

```powershell
curl.exe -fsSL https://github.com/NaufalRizqullah/Candice/raw/main/install.py | python -IB -
```

**macOS · Zsh** and **Linux · Bash**

```sh
curl -fsSL https://github.com/NaufalRizqullah/Candice/raw/main/install.py | python3 -IB -
```

**Already using uv?** This alternative works without curl and skips project synchronization.

```sh
uv run --no-project https://github.com/NaufalRizqullah/Candice/raw/main/install.py
```

Look for the SHA-256 confirmation and an `OK` line for Codex and Claude Code. Both skills are local to this checkout. A repeat install can report `0 files installed`. If the download fails or the confirmation is missing, stop and check the error.

**Register your first ticket.** The commands above install the skills only. To install and register in one step, append `init APP-42` to your command, keeping the final `-` if you use curl. You can also rerun the command with these arguments later. Replace `APP-42` with your ticket ID. Check the list of tests registered as controls. No tests run during registration. For more than 32 selectors, choose a smaller set with [explicit test selection](#example-ticket).

After registration, open a new session in the same checkout. Ask Codex to `$candice-verify verify APP-42 and save` or Claude Code to `/candice-verify verify APP-42 and save`. Either host can [resume the ticket](#session-handoff).

<details>
<summary><strong>Optional GitHub setup shortcut</strong> · candice_setup init APP-42</summary>

If you prefer the GitHub installer, define this optional setup function once in a new shell. It has a separate name so it can coexist with the Python CLI. It lasts until you close that shell. It downloads the installer on each call and leaves your profile unchanged.

**Windows PowerShell**

```powershell
function candice_setup {
    $installer = curl.exe -fsSL https://github.com/NaufalRizqullah/Candice/raw/main/install.py
    if ($LASTEXITCODE -ne 0 -or !$installer) { throw "Could not download Candice" }
    $installer | python -IB - @args
}
```

**macOS Zsh or Linux Bash**

```sh
candice_setup() {
    local installer
    installer=$(curl -fsSL https://github.com/NaufalRizqullah/Candice/raw/main/install.py) || return 1
    [ -n "$installer" ] || return 1
    printf '%s\n' "$installer" | python3 -IB - "$@"
}
```

Choose the command you need. `init` also installs the skills, so you can start with the second command.

```sh
candice_setup install
candice_setup init APP-42
candice_setup doctor APP-42
```

Use a new ID for `init`. Use `doctor` for an existing ticket.

</details>

<details>
<summary><strong>Review the installer, pin a revision or install offline</strong></summary>

The commands above execute [install.py from main](https://github.com/NaufalRizqullah/Candice/blob/main/install.py). The installer checks the [v0.1.0 ZIP](https://github.com/NaufalRizqullah/Candice/releases/tag/v0.1.0) against a built-in SHA-256 digest before running setup. In a Skills CLI project, the installer separately checks the bundled setup script and skill against a pinned SHA-256 digest before using them with the release core. For a fixed installer, replace `main` in the URL with the full commit ID you reviewed, for example [11adeb324ebf2f06533120e8824d9c21eec2aba4](https://github.com/NaufalRizqullah/Candice/blob/11adeb324ebf2f06533120e8824d9c21eec2aba4/install.py).

The example revision above supports the standalone route only. For offline setup, save the installer and the original `candice-verify-v0.1.0.zip` in the same folder outside your project. Run the saved installer from your project, using `python3` on macOS or Linux.

```sh
python -IB "/path/to/install.py" init APP-42
```

If you already extracted the ZIP, use the [package setup instructions](#quick-start) instead.

</details>

## Install with npx skills

In a trusted Git checkout with a commit, run this from the project root and select **Codex** and **Claude Code**.

```sh
npx skills add NaufalRizqullah/Candice
```

For a non-interactive project install, use `npx skills add NaufalRizqullah/Candice -a codex claude-code -y`. Add `--copy` if you prefer separate folders. Review any custom files in existing skill directories before letting Skills CLI replace them. Use project scope for Candice.

**First ticket.** Skills CLI installs the skill files. It does not execute Python or register a ticket. Open a new session in the same project and enter **one** of these prompts. Replace `APP-42` with your ticket ID.

| Host | Register tests | Verify and save |
|---|---|---|
| Codex | `$candice-verify init APP-42` | `$candice-verify verify APP-42 and save` |
| Claude Code | `/candice-verify init APP-42` | `/candice-verify verify APP-42 and save` |

To register directly in the terminal, activate the project's Python 3.11+ environment and run the bundled setup. On macOS and Linux, use `python3` if needed.

```sh
python -IB .agents/skills/candice-verify/scripts/setup.py init APP-42
```

This installs the local checker, prepares both adapters and registers project tests without running them. Review the selected tests. Use [explicit selection](#example-ticket) for a focused change or more than 32 selectors. For a Claude-only copy, replace `.agents` with `.claude` in the path.

**Already have a ticket?** After adding the skill to a project set up through GitHub, use `install` instead of `init APP-42`, then run `doctor APP-42`. Existing profiles and saved results stay in place. The current [GitHub installer](#one-command-setup) also works after Skills CLI. Use the same version of the skill and installer. Older installers and the original v0.1.0 ZIP alone predate Skills CLI support.

Node.js and npm are only needed for the [Skills CLI](https://github.com/vercel-labs/skills) installation route. Candice runs Python tests with the project's interpreter. To skip Node.js entirely, use [PyPI](#install-by-name-from-pypi) or the GitHub command above.

## Native Python CLI

Candice runs on Python 3.11+ and Git. It includes the verifier and both project skills. It works without Node.js or a model account. Run it in a trusted Git checkout with at least one commit.

### Install by name from PyPI

Choose one way to run [`candice-verify` from PyPI](https://pypi.org/project/candice-verify/) on Windows, macOS or Linux. The package includes the CLI and skills for both Codex and Claude Code.

**Run on demand with uvx**

```sh
uvx candice-verify --version
uvx candice-verify --help
```

For a persistent installation, [pipx](https://pipx.pypa.io/stable/installation/) provides both `candice` and `candice-verify`.

```sh
pipx install candice-verify
candice --version
```

If your terminal cannot find `candice`, run `pipx ensurepath` and reopen the terminal. To switch an existing pipx installation from GitHub to PyPI, run `pipx uninstall candice-verify` and then `pipx install candice-verify`. Project tickets and history stay in the checkout.

### Install the CLI from GitHub

To try the latest code on `main`, choose one of the following commands. For the published package, use [PyPI](#install-by-name-from-pypi).

```sh
uvx --from git+https://github.com/NaufalRizqullah/Candice.git candice-verify --version
```

```sh
pipx install git+https://github.com/NaufalRizqullah/Candice.git
```

From a local Candice source checkout, use `pipx install .` or `uvx --from . candice-verify -C "/path/to/project" doctor APP-42`. You can also use a [built wheel](#build-the-python-package) in place of `.`. Quote paths with spaces, such as `"C:/dev/my project"`.

### Verify a ticket

From the target project, register a **new** ticket once. Skip `init` if you already registered it through GitHub, Skills CLI or uvx.

```sh
candice init APP-42
candice doctor APP-42
candice verify APP-42 --host codex --save
candice read APP-42
candice resume APP-42 --host claude-code --save
```

`verify` and `resume` run the selected tests again. Saving requires an explicit host so the handoff names the right session. Use `candice verify APP-42` for an unsaved check. A host label does not start an AI session. For a focused ticket, see [change and control selection](#example-ticket).

- **Project Python.** Install test dependencies in the project environment. Candice checks an explicit `--python PATH` first, then the project's `.venv`, then `VIRTUAL_ENV`, then the interpreter running Candice. A missing interpreter in a selected environment stops the command. Use `candice --python "/path/to/venv/bin/python" verify APP-42` or `candice --python "C:/dev/app/.venv/Scripts/python.exe" verify APP-42` to override it. Isolated uvx and pipx environments may lack your project's pytest and dependencies.
- **Existing projects.** All installation methods share the same profiles, checker, adapters and handoff history. After `npx skills add`, use `candice install` for an existing checkout or `candice init ID` for a new ticket. An older shell function named `candice` can shadow the executable. Use `candice-verify` or open a fresh terminal.
- **Automation.** Use `candice verify APP-42 --revision 1 --json` for compact JSON or `candice read APP-42 --json` for inspection without running tests. A successful read normally exits with `3` because the current state is unmeasured. See [exit codes](#run-the-checker-directly).
- **Removal.** `pipx uninstall candice-verify` removes the CLI from pipx. It leaves project-local tickets, adapters and saved evidence intact.

## Replay a real regression

An older version of Click shortened “Weigh apples vs. pears.” to “Weigh apples vs.” See what happens when a previously passing ticket encounters that old implementation again.

From the Candice **source checkout**, run the following command with pytest installed. The demo fetches a pinned Click revision from GitHub, runs two upstream tests in a temporary checkout, and removes the checkout on exit.

```sh
python -I -B examples/click_handoff.py
```

| Step | Session | Short help | Filename formatting | Saved result |
|---|---|---|---|---|
| Save the fixed baseline | Codex | Pass | Pass | Verified |
| Bring back the old code | Claude Code | Fail | Pass | Failed |
| Restore the fix | Codex | Pass | Pass | Verified |

Add `--reverse` to start in Claude Code. This is a replay through the CLI with host labels. No model account is needed. For a hands-on walkthrough in your own sessions, see `examples/README.md` in the source checkout.

## How it works

Suppose a checkout change makes standard shipping free at exactly $100. You also need to keep charging for express delivery. Register a test for the new threshold and a control for express delivery. If the next session fixes the threshold but breaks express delivery, Candice checks both and reports the regression.

1. **Register** a ticket in a trusted Git checkout. Candice reads test definitions without importing the project and records the tests you select.
2. **Verify** the current revision. Candice checks the project state, runs the selected tests in separate Python processes, and checks the state again. If relevant inputs change during the run, the result cannot establish a pass.
3. **Save** when you want another session to pick up the work. The local handoff records the revision, run ID, host, results, and what to check next.
4. **Resume** from the same checkout in either host. Candice prioritizes an unresolved case when possible and checks the full selection again. A previously green run is historical evidence.

Use it for a focused fix, a change in requirements, or a handoff between sessions. A `Verified` result applies only to the registered tests. Keep running your broader test suite and CI for project-wide coverage.

## Quick start

Already registered a ticket using `init`? [Open a new session](#3-open-a-new-session-in-your-project). The steps below cover setup from a source checkout or an extracted package.

### 1. Prepare your project

- Use Python 3.11 or newer and Git on your `PATH`. Start with a regular Git checkout that has at least one commit. Shallow clones and linked worktrees are unsupported.
- Activate the target project's Python environment. Install the dependencies its tests need. Candice uses the standard library for `unittest`. For pytest projects, check that `python -I -B -m pytest --version` works.
- Use Codex, Claude Code, or both. Each host needs its own permissions. You can use the command-line checker without a model account.

### 2. Install and register a ticket

Use the source repository or download `candice-verify-v0.1.0.zip` from [Releases](https://github.com/NaufalRizqullah/Candice/releases/tag/v0.1.0). Extract the package outside your project and open the `candice-verify` folder. For a source checkout, open its root. The commands below run from the folder containing `scripts/setup.py`. You can also use the standalone installer above in place of `scripts/setup.py` for `init`, `revise`, `doctor`, and `install`.

To check a download, compare its SHA-256 digest with the adjacent `.zip.sha256` file before extracting. Use `Get-FileHash .\candice-verify-v0.1.0.zip -Algorithm SHA256` in PowerShell, `shasum -a 256 candice-verify-v0.1.0.zip` on macOS, or `sha256sum -c candice-verify-v0.1.0.zip.sha256` on Linux. Check the extracted version with `python -I -B scripts/setup.py --version`.

Replace the example path with the root of **your project**. Choose one command for your platform.

**Windows PowerShell**

```powershell
python -I -B scripts/setup.py init APP-42 -C "C:/dev/my-project"
```

**macOS or Linux**

```bash
python3 -I -B scripts/setup.py init APP-42 -C "$HOME/dev/my-project"
```

`init` installs both project adapters and registers the ticket in one step. No global skill installation is required. By default, Candice registers the supported tests it finds as regression controls. **Check the printed list.** If the project has more than 32 tests or you want to verify a new requirement, use [explicit test selection](#example-ticket) from the start.

### 3. Open a new session in your project

Enter these prompts in the host's **chat**, outside the terminal. Use the ticket ID you registered.

| Goal | Codex | Claude Code |
|---|---|---|
| Read the ticket without running tests | `$candice-verify read APP-42` | `/candice-verify read APP-42` |
| Verify and record the result | `$candice-verify verify APP-42 and save` | `/candice-verify verify APP-42 and save` |
| Recheck without saving | `$candice-verify resume APP-42 without saving` | `/candice-verify resume APP-42 without saving` |
| Require a specific revision | `$candice-verify verify APP-42 revision 2` | `/candice-verify verify APP-42 revision 2` |

A read request uses the existing record and runs no tests. If you specify a revision that differs from the active one, verification stops before executing tests. When more than one ticket exists, include its ID.

## Example ticket

Imagine your project has two tests in `tests/test_shipping.py`. One checks the new free-shipping threshold. The other checks that express delivery still costs money. The test names below stand for tests already in your project. With the [Python CLI](#native-python-cli) installed, run this from the project root. With the optional GitHub shortcut, replace `candice` with `candice_setup`.

```sh
candice init SHIP-17 --scope "Standard shipping is free at or above USD 100" --change test_standard_at_100 --keep test_express_fee
```

For a package checkout, replace `candice` with `python -IB /path/to/Candice/scripts/setup.py`. You can also append the same arguments to your [GitHub install command](#one-command-setup).

- `--scope` describes the intended behavior in up to 180 characters. It is required when registering a ticket with `--change`.
- `--change` selects a test that distinguishes the new behavior from the old behavior. Choose a test that would fail before the fix.
- `--keep` selects a control that should continue to pass.
- Repeat `--change` or `--keep` to add more tests. A ticket can hold up to 32 selectors.

A unique short name works across supported test files. If several tests share a name, use the full selector.

| Test type | Example selector |
|---|---|
| unittest method | `tests/test_shipping.py::ShippingTests.test_express_fee` |
| pytest function | `tests/test_shipping.py::test_standard_at_100` |
| pytest class method | `tests/test_shipping.py::TestShipping::test_express_fee` |

Candice discovers Python files named `test*.py` or `*_test.py`. It supports standard unittest classes, standalone pytest functions, and pytest methods in `Test*` classes. A parameterized pytest function counts as one selector. Candice runs all its parameter cases together.

### Review the scope

For a change ticket, Candice flags omitted tests in the same class or other standalone functions in the same file. Passing selected tests can still produce `Partial` with `manual_pending`. A measured failure still produces `Failed`.

Review the omitted tests. Add a relevant control with the following command.

```sh
candice revise SHIP-17 --keep test_standard_below_100
```

If you have reviewed the omissions and intend to exclude them, run `candice revise SHIP-17 --accept-scope` in the same project. This records a scope decision for the revision. Candice cannot infer missing requirements, find every related test in other files, or determine whether an assertion captures the right behavior.

### Revise a requirement

Keep the same ticket ID. Suppose the threshold changes again and the project now has an additional test for orders worth exactly USD 80.

```sh
candice revise SHIP-17 --scope "Standard shipping is free at or above USD 80" --change test_standard_at_80
```

Existing tests remain controls. Use a new selector for new behavior. If you edited a file that contains a registered test, review its diff before adding `--accept-tests` to the revision. Use `--equivalent` with a revised `--scope` only when the wording changes and the behavior stays the same.

## Session handoff

Both hosts use the same project files. You can also follow these steps across two sessions in a single host.

1. In Codex, enter `$candice-verify verify SHIP-17 and save`. Confirm that the result says `saved` and note the run ID.
2. Open the **same checkout** in Claude Code. Enter `/candice-verify read SHIP-17`. Compare the previous run ID, revision, and next check.
3. After the code changes, enter `/candice-verify resume SHIP-17 and save`. Candice measures the current state and records the new run if permitted.
4. Return to Codex and enter `$candice-verify read SHIP-17` to see the latest handoff.

To go in the other direction, start in Claude Code. No transcript, export, or repeated `init` is needed. A different clone or machine does not automatically receive these local records.

## Reading results

The default report answers four questions. **Changed** describes the requirement. **Preserved** identifies the controls. **Evidence** lists what ran and what happened. **Next** identifies the next action.

An illustrative report for a regression might look like this.

> **SHIP-17 · Revision 1 · Failed**<br>
> **Changed** — Standard shipping is free at USD 100. The boundary test passed.<br>
> **Preserved** — Express delivery must still carry a fee.<br>
> **Evidence** — CASE-1 passed. CASE-2 failed. The run was not saved.<br>
> **Next** — Inspect the express delivery fee calculation, then rerun both checks.

| Status | Meaning | Next step |
|---|---|---|
| `Verified` | The selected checks passed for the measured revision and scope. | Confirm that the selection covers the intended change. |
| `Failed` | At least one measured result contradicted its expected behavior. | Start with the reported failing case. |
| `Partial` | Evidence is incomplete, a review is pending, or an input changed. | Inspect the reasons and resolve the gap before claiming a pass. |
| `Blocked` | The checker could not proceed reliably. | Check the revision, permissions, interpreter, dependencies, and runner errors. |

**Verification and saving have separate outcomes.** Only `"save": "saved"` confirms a new handoff. A local verification can pass even if saving fails. After an interruption or conflict, read the latest run ID before deciding whether to retry.

## Command-line reference

### Setup commands

Use the native `candice` command or the `candice_setup` shell function in your project, append a command to the GitHub installer, or run `python -IB scripts/setup.py` from the extracted package or source root with the command and options. `-C` and `--project` point to the target project. If omitted, the current directory is the target.

| Command | Purpose |
|---|---|
| `init ID` | Install both adapters and register a new ticket. |
| `revise ID` | Update the existing ticket while preserving previous revisions and results. |
| `install` | Install, repair, or upgrade recognized adapter files without registering a ticket. |
| `doctor [ID]` | Check the installation, profile, and handoff files for one ticket or all registered tickets. |

Ticket IDs start with an uppercase letter and use uppercase letters, digits, and single hyphens between groups. The maximum length is 64 characters. Avoid Windows device names.

Use `--input path/to/fixture.json` with `init` or `revise` to include a non-sensitive, Git-ignored project input in the snapshot. Use paths relative to the project root. Run `python -I -B scripts/setup.py --help` for the full option list.

### Native checker commands

| Command | Purpose |
|---|---|
| `candice read ID` or `candice inspect ID` | Inspect scope, prior evidence and the next case without running tests. |
| `candice verify ID` or `candice check ID` | Run a fresh check. Add `--revision N` to require a particular revision. |
| `candice resume ID` | Run a fresh check that prioritizes unresolved cases. |

All three support `-C PATH`, `--python PATH` and `--json`. Add `--save --host codex` or `--save --host claude-code` to a verification to record the result.

### Run the checker directly

Run these commands from the **target project root** after setup. Replace `codex` with `claude-code` for the Claude Code adapter.

```sh
python -I -B .git/candice/check.py inspect --brief --task APP-42 --host codex
python -I -B .git/candice/check.py check --task APP-42 --host codex
python -I -B .git/candice/check.py check --task APP-42 --host codex --save
```

`inspect` returns the current scope, prior history, and next check without executing tests. It can exit with `3` because the current state has not yet been measured. `check` combines inspection and verification and returns compact JSON. Add `--revision N` to require a specific revision.

For a separate review step, use `inspect` and then `verify --basis HEX` with the same task and host. Replace `HEX` with the 64-character `basis` from that inspection. If the snapshot changes, inspect the new state before verifying again.

| Checker exit code | Meaning |
|---|---|
| `0` | Verified |
| `1` | Failed |
| `2` | Blocked or invalid arguments |
| `3` | Partial |
| `4` | Requested save failed or conflicted. Read the JSON for the verification result. |
| `5` | Unexpected checker error. No usable result is guaranteed. |

## Local files and permissions

| Project path | Contents |
|---|---|
| `.agents/skills/candice-verify/` | [Codex skill](https://learn.chatgpt.com/docs/build-skills) and display metadata |
| `.claude/skills/candice-verify/` | [Claude Code skill](https://code.claude.com/docs/en/skills) for explicit invocation |
| `.git/candice/` | Checker, test runners, license, and local ticket profiles |
| `.candice/local/` | Saved handoffs, one JSON file per ticket |

Setup keeps these files out of normal Git tracking. With Skills CLI, Candice leaves the managed packages and the Claude-to-Codex link in place. During `init` or `install`, it adds only the applicable Candice skill paths to `.git/info/exclude` so bundled development tests and links stay out of project discovery. The shared `skills-lock.json` belongs to Skills CLI and may appear in Git status. Candice leaves it unchanged and visible.

Back up the profiles and notes together before replacing the checkout. Profiles record the project root and Git executable. Moving them to a different location can require a new setup.

**Use trusted projects.** Verification executes project tests, which can have side effects. Candice uses isolated Python processes with a limited environment. It disables automatic third-party pytest plugin loading and clears configured `addopts`. Tests that depend on plugins, environment variables, writable temporary directories, or external services may need a separate test run.

Skipped tests, expected failures, and checks without a recognized direct assertion cannot establish a pass. Each selector has a 30-second timeout within a 120-second measurement budget. Keep each ticket focused.

## Troubleshooting

| Symptom | What to do |
|---|---|
| The Skills CLI package differs or is incomplete | Check for custom edits, update the skill and installer together, then run the bundled setup with `install`. |
| The skill does not appear | Open a new session in the target checkout. Check the host's skill permissions and run `doctor`. |
| The project already has an older installation | Run `install`, then `doctor`. The installer preserves custom files and refuses to overwrite tracked assets. |
| A test name is ambiguous | Copy the full selector from the setup message. |
| A test is missing or its file changed | Restore or add the test, inspect the diff, then run `revise`. Approve test changes only after review. |
| pytest is unavailable | Use the project's interpreter for setup and verification. Check `python -I -B -m pytest --version`. |
| Saving failed or a lock exists | Read the latest handoff and check for an active writer. Preserve the existing record while resolving the conflict. |

To upgrade and check an existing installation from the new package, run the following commands.

```sh
python -I -B scripts/setup.py install -C "C:/dev/my-project"
python -I -B scripts/setup.py doctor APP-42 -C "C:/dev/my-project"
```

## Development

The following commands require the **source repository**. The demo creates a disposable Git project and exercises both host labels locally without calling a model.

```sh
python -I -B tests/demo.py --cross-host
python -B -m unittest discover -s tests -v
python -I -B pack.py
```

Install pytest in the development interpreter to run the pytest integration tests. The optional `jsonschema` package enables an additional validation of saved notes.

Until the published ZIP includes Skills CLI support, changes to `scripts/setup.py` or `SKILL.md` require updating `SKILLS_SHA256` in `install.py`. Hash the two files in that order with a single zero byte between them. The installer tests verify this pin.

The build reads `VERSION` and writes a versioned ZIP and its SHA-256 file to `.candice/releases/v0.1.0/`. The package includes this guide, [SKILL.md](SKILL.md), Codex metadata, artwork, four Python scripts, the version, and the [MIT license](LICENSE). Local profiles, saved runs, development tests, and archives stay out of the package. Move an older ZIP and its checksum aside before rebuilding if their contents differ.

### Build the Python package

In a Python 3.11+ development environment, start with a clean `dist/` directory. Build from the repository root and test installation by name without uploading anything.

```sh
python -m pip install build twine uv pipx
python -m build
python -m twine check --strict "dist/*"
python -IB tests/check_distribution.py
```

The check prepares pipx in a temporary directory, then directs both tools to a local package index containing only the new wheel and source archive. It checks `uvx candice-verify`, `pipx install candice-verify` and both installed commands. Tool setup may require internet access.

The package reads its version from `VERSION`. It ships the same setup, checker, test runners, skill template and host assets used by the other installers. The Python CLI has no third-party runtime dependencies. The source distribution and wheel in `dist/` are separate from the GitHub skill ZIP.

Maintainers can follow the [PyPI release guide](.github/PYPI.md) to verify Trusted Publishing settings, preview the packages and authorize a release. Pushes, tags and GitHub releases never trigger a PyPI upload.

## License

Candice Verify is available under the [MIT License](LICENSE).
