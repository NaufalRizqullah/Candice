# Release Candice Verify to PyPI

The Python distribution is `candice-verify`. Its commands are `candice` and `candice-verify`. The [first PyPI release](https://pypi.org/project/candice-verify/0.1.0/) used [Trusted Publishing](https://github.com/NaufalRizqullah/Candice/actions/runs/52413541636).

Use [CLI_VERSION](../candice_verify/CLI_VERSION) for the Python package and both CLI commands. The root [VERSION](../VERSION) identifies the bundled skill and the GitHub ZIP. Keep it unchanged for Python-only releases so existing Skills CLI installations stay compatible.

The PyPI description lives in `[project.readme]` in [pyproject.toml](../pyproject.toml). Before publishing, check that each image URL returns the expected public image. Changes to the description require a new package version.

## Preview without publishing

1. Use a clean checkout and follow [Build the Python package](../README.md#build-the-python-package). The local test resolves the package name against a temporary index and prints the two file digests.
2. Once the workflow is on GitHub, open **Actions → Prepare or publish to PyPI → Run workflow**. Select `main` and leave **publish_version** blank.
3. Check Ubuntu, macOS and Windows. Download the `python-distributions` artifact from that run and compare the SHA-256 digests with the Linux job log. Expect one wheel and one source archive. The publish job must be skipped.

The preview needs no PyPI account. Pushes, pull requests, tags and GitHub releases cannot start the publish job.

## Verify the existing publisher

1. In [GitHub Environments](https://github.com/NaufalRizqullah/Candice/settings/environments), check that `pypi` allows deployments only from the `main` branch and requires reviewer approval. For a solo project, keep self-review available if you are the only reviewer.
2. Sign in to PyPI as a project owner and check the existing GitHub publisher under [project publishing settings](https://pypi.org/manage/project/candice-verify/settings/publishing/). Confirm it matches the fields below.

| PyPI field | Value |
| --- | --- |
| PyPI project name | `candice-verify` |
| Owner | `NaufalRizqullah` |
| Repository name | `Candice` |
| Workflow name | `publish.yml` |
| Environment name | `pypi` |

Use the filename of [the publishing workflow](workflows/publish.yml). The reusable test workflow only builds and checks the distributions. The publish job alone has `id-token: write`. GitHub supplies a short-lived identity for [Trusted Publishing](https://docs.pypi.org/trusted-publishers/using-a-publisher/). Leave API tokens, passwords and repository secrets out of this setup.

PyPI converted the [pending publisher](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/) on the first publication. Reuse the project publisher for later releases.

## Publish only after approval

1. Review the intended commit on `main`, its version and the preview. Confirm the version is unused on PyPI. A fresh run rebuilds the distributions, so check the commit and hashes of **that run** before approving it.
2. Run **Prepare or publish to PyPI** from `main`. Enter the exact contents of `candice_verify/CLI_VERSION` in **publish_version**, without a leading `v`. This requests a real PyPI upload. A different version fails validation.
3. Wait for all three test jobs to pass. Review the artifact from this run and approve the `pypi` deployment. Only the two files built and checked in that run are published. The publish job never checks out or builds the project.
4. Verify the files and their SHA-256 digests on the [PyPI project page](https://pypi.org/project/candice-verify/). In a clean environment using the public index, run the following commands.

```sh
uvx --refresh candice-verify --version
pipx install candice-verify
candice --version
candice-verify --version
```

Confirm all commands report the released version. Update the README version link and changelog after the public checks pass.

If a run fails, inspect the job log and PyPI files before retrying. Never replace an existing distribution or silently skip a duplicate. For a corrected release, use a new version and recheck the GitHub installer and Skills CLI compatibility.
