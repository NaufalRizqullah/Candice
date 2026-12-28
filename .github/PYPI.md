# Release Candice Verify to PyPI

The Python distribution is `candice-verify`. Its commands are `candice` and `candice-verify`. The first planned version is `0.1.0`, read from [VERSION](../VERSION). The existing GitHub skill ZIP and tag are independent of this release.

## Preview without publishing

1. Use a clean checkout and follow [Build the Python package](../README.md#build-the-python-package). The local test resolves the package name against a temporary index and prints the two file digests.
2. Once the workflow is on GitHub, open **Actions → Prepare or publish to PyPI → Run workflow**. Select `main` and leave **publish_version** blank.
3. Check Ubuntu, macOS and Windows. Download the `python-distributions` artifact from that run and compare the SHA-256 digests with the Linux job log. Expect one wheel and one source archive. The publish job must be skipped.

The preview needs no PyPI account. Pushes, pull requests, tags and GitHub releases cannot start the publish job.

## Set up trust before the first public upload

1. In [GitHub Environments](https://github.com/NaufalRizqullah/Candice/settings/environments), create `pypi`. Under **Deployment branches and tags**, allow only the branch `main`. Set a required reviewer for release approval. For a solo project, keep self-review available if you are the only reviewer.
2. Sign in to the intended PyPI owner account. Confirm that the project name is still available. Open [Publishing](https://pypi.org/manage/account/publishing/) and add a pending GitHub publisher using the fields below. If this project already belongs to you, use the project's publishing settings instead. Stop if another account owns the name.

| PyPI field | Value |
| --- | --- |
| PyPI project name | `candice-verify` |
| Owner | `NaufalRizqullah` |
| Repository name | `Candice` |
| Workflow name | `publish.yml` |
| Environment name | `pypi` |

Use the filename of [the publishing workflow](workflows/publish.yml). The reusable test workflow only builds and checks the distributions. The publish job alone has `id-token: write`. GitHub supplies a short-lived identity for [Trusted Publishing](https://docs.pypi.org/trusted-publishers/using-a-publisher/). Leave API tokens, passwords and repository secrets out of this setup.

A [pending publisher](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/) creates the project on first publication. It does not reserve the name.

## Publish only after approval

1. Review the intended commit on `main`, its version and the preview. Confirm the version is unused on PyPI. A fresh run rebuilds the distributions, so check the commit and hashes of **that run** before approving it.
2. Run **Prepare or publish to PyPI** from `main`. Enter the exact contents of `VERSION` in **publish_version**, without a leading `v`. This requests a real PyPI upload. A different version fails validation.
3. Wait for all three test jobs to pass. Review the artifact from this run and approve the `pypi` deployment. Only the two files built and checked in that run are published. The publish job never checks out or builds the project.
4. Verify the files and their SHA-256 digests on the [PyPI project page](https://pypi.org/project/candice-verify/). In a clean environment using the public index, run the following commands.

```sh
uvx --refresh candice-verify --version
pipx install candice-verify
candice --version
candice-verify --version
```

Confirm all commands report the released version. Update the README availability note and changelog after the public checks pass.

If a run fails, inspect the job log and PyPI files before retrying. Never replace an existing distribution or silently skip a duplicate. For a corrected release, use a new version and recheck the GitHub installer and Skills CLI compatibility.
