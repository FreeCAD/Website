---
title: Maintainers guide
description: How maintainers review contributions, coordinate merges and support contributors.
weight: 1
---

Maintainers review and merge contributions to the FreeCAD application. Administrators manage repository access following the maintainers' decisions. The contribution process defines these roles and the active project groups FEP explains how to become a maintainer and request reconsideration of a decision. [FreeCAD contribution process](https://github.com/FreeCAD/FreeCAD/blob/main/CONTRIBUTING.md) · [Project groups and accountability](https://github.com/FreeCAD/FreeCAD-Enhancement-Proposals/blob/master/FEPs/FEP-0008-project-group-structure/README.md#maintainers)

## The current team of maintainers

The public roster published on 4 December 2026 lists maintainer and administrator profiles. For current membership, FEP-0008 points to the FreeCAD organization's Maintainers team, which requires GitHub sign-in and team visibility. Anyone can reach maintainers on a public issue or pull request. [Public roster and profiles](https://github.com/FreeCAD/Website/blob/bafc1cb3500e23d9c50ac0582f9377d786f4bb16/content/en/dev/teams/maintainers/index.md#the-current-team-of-maintainers) · [GitHub Maintainers team](https://github.com/orgs/FreeCAD/teams/maintainers) · [FPA source code access procedure](https://fpa.freecad.org/handbook/process/source_code_access.html)

## Code review process

Anyone can review a contribution. Use the [repository review guide](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/reviewing-changes.md#review-in-passes) to examine the patch and the [testing guidelines](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/testing-and-validation.md) to assess the evidence. For licensing, attribution and authorship, consult the [contribution requirements](https://github.com/FreeCAD/FreeCAD/blob/main/CONTRIBUTING.md#5-contribution-requirements) and [AI policy](https://github.com/FreeCAD/FreeCAD/blob/main/AI_POLICY.md).

When a proposal affects the interface or an engineering workflow, give the [relevant working groups](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/design-proposals.md#involve-the-responsible-working-groups) an opportunity to review it.

### Taking responsibility for a review

Each open pull request should have a maintainer following it. Self-assign when you take responsibility for moving it forward. If a pull request has been waiting without an assignee, its author can ask for a maintainer in the conversation. Invite someone familiar with the affected workbench if the change depends on domain knowledge. If a review stalls, summarize the open technical question and the evidence needed to resolve it. Ask another maintainer to help when there is disagreement about how the contribution process applies.

### Helping a new contributor

A first-time contributor may know how to fix the bug and still be unfamiliar with a fork, CI failure or review request. Point them to the specific failing check, the test that exercises the behavior or a nearby example of the project convention. Identify optional cleanup separately so they know what needs to change before the fix can merge.

## Merge process

Use GitHub's pull request interface to accept or reject a contribution. The contribution process describes when to request another maintainer's review, when a draft or the **On hold** label is appropriate, and the exceptions for merging one's own work. When GitHub asks for approval to run a fork's workflows, inspect the proposed changes before starting them. [FreeCAD contribution process](https://github.com/FreeCAD/FreeCAD/blob/main/CONTRIBUTING.md#6-process) · [GitHub's guide to approving workflow runs](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/approve-runs-from-forks)

The handbook recommends a merge commit by default to preserve the contributor's commit history and any signatures. For a small, single-commit change, rebase-and-merge can keep the history linear. Squashing is useful when several checkpoints implement a single change. Both rebase and squash create new commit identities. Consider which history helps a future reader understand or revert the change. [GitHub merge methods](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/about-merge-methods-on-github)

## Merge meetings

Merge meetings are open to everyone. Authors can join to answer reviewers' questions about the code or design. Outside release stabilization, the moderator normally starts with the newest open pull requests. The group decides which can merge and which need more work. Consult the project calendar for the time and joining instructions. Record conclusions on the pull request so contributors in other time zones can follow up. [FreeCAD events calendar](/community/calendar) · [Developer meeting records](https://github.com/FreeCAD/Meetings/tree/main/meetings/developers)

### Working with the release manager

During stabilization, start with release blockers and their fixes, then review regressions, approved changes and other bug fixes. Confirm the target milestone and agree with the release manager who will create the branch, merge version changes and tag releases. Record the tagged commit and published release URL in the coordination issue so the packaging and website contributors can verify the downloads. The priorities used for 26.3 are documented in the October 2026 developer meeting agenda. [Release priority view](https://github.com/orgs/FreeCAD/projects/40/views/11) · [Developer meeting agenda](https://github.com/FreeCAD/FreeCAD-developer-meetings/blob/main/Agendas/agenda-2026-10-04.md) · [Release manager checklist](/dev/tech/release-manager)

## Reverting

If a merged change causes a regression, record the affected revision and a reproducer, then notify the merging maintainer and original contributor in the issue or pull request. Give them the opportunity to identify a fix and discuss any revert with other maintainers first. If neither can be reached promptly and the change risks serious data loss, several maintainers should agree on the revert. Link the follow-up pull request to the original change so later readers can see why it was necessary.
