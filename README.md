# ![Candice Verify](assets/banner.png)

**v0.1.0** · Python 3.11+ · unittest & pytest · [MIT](LICENSE)

**Pick up a code change in a new session and check that it still works.** Candice Verify is a project-local skill for Codex and Claude Code. It connects a ticket ID to a requirement, a set of Python tests, and a history of verification runs.

Suppose a checkout change makes standard shipping free at exactly $100. You also need to keep charging for express delivery. Register a test for the new threshold and a control for express delivery. If the next session fixes the threshold but breaks express delivery, Candice checks both and reports the regression.

[One-command setup](#one-command-setup) · [Click demo](#replay-a-real-regression) · [Example ticket](#example-ticket) · [Session handoff](#session-handoff) · [Results](#reading-results) · [CLI](#command-line-reference)

## One-command setup

From the root of a **trusted Python project**, run the standalone `install.py` from this source checkout. Use Python 3.11+ and a regular Git checkout with at least one commit. Replace the script path and ticket ID.

```sh
python -I -B "/path/to/Candice/install.py" init APP-42
```

This installs both project-local skills and registers the tests Candice discovers. It runs no tests. Check the printed list before starting a new session. For a large suite, select tests explicitly as in the [example ticket](#example-ticket). When you register a ticket with `--change`, describe the expected behavior with `--scope`. To install the skills without registering a ticket, omit `init APP-42`.

The standalone script downloads the [v0.1.0 release ZIP](https://github.com/NaufalRizqullah/Candice/releases/tag/v0.1.0), checks its pinned SHA-256, and runs setup from a temporary folder. It needs only Python and Git. For offline use, keep the original `candice-verify-v0.1.0.zip` beside `install.py`. The script checks the local file first and stops if it differs. Already extracted the release? Use the [package commands](#quick-start) below.

In a new **Codex** chat, enter `$candice-verify verify APP-42 and save`. In **Claude Code**, enter `/candice-verify read APP-42` in the same checkout to recover that run. Either host can go first.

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

1. **Register** a ticket in a trusted Git checkout. Candice reads test definitions without importing the project and records the tests you select.
2. **Verify** the current revision. Candice checks the project state, runs the selected tests in separate Python processes, and checks the state again. If relevant inputs change during the run, the result cannot establish a pass.
3. **Save** when you want another session to pick up the work. The local handoff records the revision, run ID, host, results, and what to check next.
4. **Resume** from the same checkout in either host. Candice prioritizes an unresolved case when possible and checks the full selection again. A previously green run is historical evidence.

Use it for a focused fix, a change in requirements, or a handoff between sessions. A `Verified` result applies only to the registered tests. Keep running your broader test suite and CI for project-wide coverage.

## Quick start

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

Imagine your project has two tests in `tests/test_shipping.py`. One checks the new free-shipping threshold. The other checks that express delivery still costs money. The test names below stand for tests already in your project.

```sh
python -I -B scripts/setup.py init SHIP-17 -C "C:/dev/my-project" --scope "Standard shipping is free at or above USD 100" --change test_standard_at_100 --keep test_express_fee
```

- `--scope` describes the intended behavior in up to 180 characters.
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
python -I -B scripts/setup.py revise SHIP-17 -C "C:/dev/my-project" --keep test_standard_below_100
```

If you have reviewed the omissions and intend to exclude them, run `revise SHIP-17 --accept-scope` with the same project path. This records a scope decision for the revision. Candice cannot infer missing requirements, find every related test in other files, or determine whether an assertion captures the right behavior.

### Revise a requirement

Keep the same ticket ID. Suppose the threshold changes again and the project now has an additional test for orders worth exactly USD 80.

```sh
python -I -B scripts/setup.py revise SHIP-17 -C "C:/dev/my-project" --scope "Standard shipping is free at or above USD 80" --change test_standard_at_80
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

Run these from the extracted package or source root. `-C` and `--project` point to the target project. If omitted, the current directory is the target.

| Command | Purpose |
|---|---|
| `init ID` | Install both adapters and register a new ticket. |
| `revise ID` | Update the existing ticket while preserving previous revisions and results. |
| `install` | Install, repair, or upgrade recognized adapter files without registering a ticket. |
| `doctor [ID]` | Check the installation, profile, and handoff files for one ticket or all registered tickets. |

Ticket IDs start with an uppercase letter and use uppercase letters, digits, and single hyphens between groups. The maximum length is 64 characters. Avoid Windows device names.

Use `--input path/to/fixture.json` with `init` or `revise` to include a non-sensitive, Git-ignored project input in the snapshot. Use paths relative to the project root. Run `python -I -B scripts/setup.py --help` for the full option list.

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

Setup keeps these files out of normal Git tracking. Back up the profiles and notes together before replacing the checkout. Profiles record the project root and Git executable. Moving them to a different location can require a new setup.

**Use trusted projects.** Verification executes project tests, which can have side effects. Candice uses isolated Python processes with a limited environment. It disables automatic third-party pytest plugin loading and clears configured `addopts`. Tests that depend on plugins, environment variables, writable temporary directories, or external services may need a separate test run.

Skipped tests, expected failures, and checks without a recognized direct assertion cannot establish a pass. Each selector has a 30-second timeout within a 120-second measurement budget. Keep each ticket focused.

## Troubleshooting

| Symptom | What to do |
|---|---|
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

The build reads `VERSION` and writes a versioned ZIP and its SHA-256 file to `.candice/releases/v0.1.0/`. The package includes this guide, [SKILL.md](SKILL.md), Codex metadata, artwork, four Python scripts, the version, and the [MIT license](LICENSE). Local profiles, saved runs, development tests, and archives stay out of the package. Move an older ZIP and its checksum aside before rebuilding if their contents differ.

## License

Candice Verify is available under the [MIT License](LICENSE).
