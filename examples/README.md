# When “vs.” ended a sentence

One of Click's tests uses the sentence “Weigh apples vs. pears.” An older version stopped at “vs.” and dropped the final word. This demo runs the same tests against the [fix](https://github.com/pallets/click/commit/f67c2bb6c2f055c1c7a57cd46c3697fc26a7742e) and the implementation from its [parent](https://github.com/pallets/click/commit/6d5bac5c712195cbfa9666ba0ecbf0573cdea356). You can see how a saved pass becomes stale and how the next session finds out.

## Run it in the terminal

From the Candice source directory, choose either command. Use Git, Python 3.11+ and an interpreter with pytest available to `python -I -B -m pytest --version`. Each command fetches Click from GitHub, runs its tests in a fresh temporary repository, and removes that temporary repository on exit. Only run upstream code you trust.

```sh
python -I -B examples/click_handoff.py
python -I -B examples/click_handoff.py --reverse
```

The first replay goes **Codex → Claude Code → Codex**. The second goes **Claude Code → Codex → Claude Code**. Every read and verification starts a separate checker process. The labels select the CLI host. No model, API key, or conversation transcript is involved.

| Revision 1 of CLI-17 | Short help | Filename formatting | Saved run |
|---|---|---|---|
| Fixed implementation | Pass | Pass | Verified |
| Parent implementation, current tests | Fail | Pass | Failed |
| Fixed implementation restored | Pass | Pass | Verified |

The two registered selectors are [short help](https://github.com/pallets/click/blob/f67c2bb6c2f055c1c7a57cd46c3697fc26a7742e/tests/test_utils/test_make_default_short_help.py) and [filename formatting](https://github.com/pallets/click/blob/f67c2bb6c2f055c1c7a57cd46c3697fc26a7742e/tests/test_utils/test_format_filename.py). The first has 36 parameter cases. The second is a control in the same module. A separate pytest run across those two files measured 37 passes, then 6 failures and 31 passes, then 37 passes. Candice reports one outcome per selector.

## Try it with your own sessions

### 1. Make a new practice checkout

Run this from the Candice source directory. Choose a new sibling directory. The command refuses an existing target and leaves the new checkout available for your sessions.

```sh
python -I -B examples/click_handoff.py --prepare ../candice-click-demo
cd ../candice-click-demo
```

Use **only this disposable checkout** for the restore commands below. They replace the working copy of `src/click/utils.py`. Keep both hosts in this same folder with access to the same Python environment. Setup has already registered `CLI-17`.

### 2. Save the baseline in Codex

Open a new Codex session and enter this in chat.

```text
$candice-verify verify CLI-17 and save
```

Look for revision 1, `Verified`, and `saved`. Copy the run ID. In the demo terminal, bring back just the old implementation. The tests stay fixed.

```sh
git restore --source=6d5bac5c712195cbfa9666ba0ecbf0573cdea356 -- src/click/utils.py
git diff --stat
```

### 3. Read, then recheck in Claude Code

Open a fresh Claude Code session in the demo checkout.

```text
/candice-verify read CLI-17
```

Compare the previous run ID with the one from Codex. A read executes no tests. The previous result was `Verified` and the implementation has since changed. Ask for a fresh measurement.

```text
/candice-verify resume CLI-17 and save
```

Expect `Failed` on CASE-1 and a pass on CASE-2. Save the new run ID. Return the implementation to the fixed revision in the demo terminal.

```sh
git restore --source=HEAD -- src/click/utils.py
```

### 4. Resume in a fresh Codex session

Enter the prompts separately. Check that the first reply carries the failed run ID from Claude Code before asking for a new verification.

```text
$candice-verify read CLI-17
```

```text
$candice-verify resume CLI-17 and save
```

The final run should say `Verified` with a new ID. Confirm `git status --short` is empty. To start with Claude Code instead, use a fresh practice folder and swap the hosts and their prompt prefixes. If you only have Codex, use a second Codex session for step 3 with the `$candice-verify` prefix.

## Inspect the evidence yourself

These commands work in the practice checkout without a model. A read can return exit code 3 (`Partial`) because it did not measure the current state. A failed verification returns 1. Look at `history.id`, `history.status`, `run.id`, and `save` in the JSON.

```sh
python -I -B .git/candice/check.py inspect --brief --task CLI-17 --host claude-code
python -I -B .git/candice/check.py check --task CLI-17 --host claude-code --save
```

If a check is blocked, confirm that pytest is available, then run the following command from the practice checkout. Use the actual path of your Candice source folder.

```sh
python -I -B "/path/to/Candice/scripts/setup.py" doctor CLI-17
```

The ticket and its history stay in this checkout. They do not follow a Git push. The demonstration covers two selected tests and makes no claim about the rest of Click's suite.
