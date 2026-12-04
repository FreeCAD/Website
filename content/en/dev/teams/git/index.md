---
title: Reviewing a pull request locally
description: Fetch a FreeCAD pull request to build and test the proposed revision.
weight: 6
---

From a FreeCAD checkout with the official repository configured as `upstream`, replace `1234` with the pull request number. Fetch its head, then check out that revision with a clean working tree.

```bash
git fetch upstream refs/pull/1234/head
git switch --detach FETCH_HEAD
```

Run the relevant build or tests on that revision. If the author pushes new commits, repeat the fetch and switch. When you finish reviewing, switch back to the branch you were working on with `git switch <branch-name>`. [GitHub's guide to checking out pull requests locally](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/checking-out-pull-requests-locally)

## Fetching pull requests as remote references

If you review many pull requests and want to browse them in Git tools, add this fetch rule once to the existing `upstream` remote. This fetches a reference for every pull request.

```bash
git config --add remote.upstream.fetch '+refs/pull/*/head:refs/remotes/upstream/pr/*'
git fetch upstream
git switch --detach upstream/pr/1234
```

Check `git remote -v` for your remote names. If you cloned your fork and have no remote for the FreeCAD repository, configure one with `git remote add upstream https://github.com/FreeCAD/FreeCAD.git`.
