---
title: Contribution workflow and process
description: FreeCAD contribution workflow and process.
weight: 2
---

## Submitting a PR

The basic process is:

1. Write some code (and possibly some unit tests)
2. `git add file1.cpp file2.cpp`
3. `git commit -m "Sketcher: Fixed bug in constraints" -m "Added foo to bar. Fixes #1234."`
  - With our [pre-commit hooks](/dev/code/formatting/) installed, `git commit` runs them to check your code. If the scripts had to make changes, you will have to `git add` the changed files and run `git commit` again.
4. `git push` to send your changes to GitHub
5. Visit [the FreeCAD repository](https://github.com/FreeCAD/FreeCAD) -- at the top of the screen you should see a yellow banner suggesting you create a Pull Request. Follow the instructions on the site to get the process started.

[Contribution process](https://github.com/FreeCAD/FreeCAD/blob/main/CONTRIBUTING.md) · [Preparing a contribution](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/contributing-changes.md) · [Pull request template](https://github.com/FreeCAD/FreeCAD/blob/main/.github/pull_request_template.md) · [AI policy](https://github.com/FreeCAD/FreeCAD/blob/main/AI_POLICY.md)

## PR Review Process

[Responding to review](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/contributing-changes.md#handle-review-as-one-coherent-round) · [Code review guide](/dev/code/review/) · [Merge meetings](/dev/teams/maintainers/#merge-meetings)

## Rebasing

If the target branch has moved and your branch needs updating, rebase the topic branch on the current upstream tip. For a PR targeting `main` with the upstream repository configured as `upstream`:

```sh
git fetch upstream
git rebase upstream/main
```

Resolve conflicts in the commit where they arise, stage the resolutions and continue with `git rebase --continue`. Use `git rebase --abort` to return to the pre-rebase state.
