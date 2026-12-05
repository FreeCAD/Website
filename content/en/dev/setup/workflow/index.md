---
title: Contribution workflow and process
description: FreeCAD contribution workflow and process.
weight: 2
---

The [FreeCAD Contribution Process](https://github.com/FreeCAD/FreeCAD/blob/main/CONTRIBUTING.md) defines how pull requests are submitted, reviewed and merged. For implementation decisions, choose the [contributor guidelines](https://github.com/FreeCAD/FreeCAD/tree/main/contrib/guidelines) for the part of FreeCAD you are changing.

## Submitting a PR

1. If your change introduces a new workflow or alters a shared API, start with the [design proposal guide](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/design-proposals.md).
2. Use the guide to [preparing a contribution](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/contributing-changes.md) for PR scope, commit history and local verification. The handbook has the commands for [formatting](/dev/code/formatting) and [running FreeCAD tests](/dev/tech/tests).
3. Push your branch to your fork and open a pull request against the intended upstream branch. Fill in the [FreeCAD pull request template](https://github.com/FreeCAD/FreeCAD/blob/main/.github/pull_request_template.md) and follow the [AI policy](https://github.com/FreeCAD/FreeCAD/blob/main/AI_POLICY.md) for any assisted work.

## PR review process

Authors can follow the [guide to responding to review](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/contributing-changes.md#handle-review-as-one-coherent-round). Anyone can help [review a pull request](/dev/code/review). For a change that needs discussion with maintainers, see [merge meetings](/dev/teams/maintainers/#merge-meetings) and the [project calendar](/community/calendar).

## Rebasing

If the target branch has moved and your branch needs updating, rebase the topic branch on the current upstream tip. For a PR targeting `main` with the upstream repository configured as `upstream`:

```sh
git fetch upstream
git rebase upstream/main
```

Resolve conflicts in the commit where they arise, stage the resolutions and continue with `git rebase --continue`. Use `git rebase --abort` to return to the pre-rebase state. Run the affected build and tests again. If the branch was already published, follow the [guidance on updating shared history](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/contributing-changes.md#handle-review-as-one-coherent-round) before pushing.
