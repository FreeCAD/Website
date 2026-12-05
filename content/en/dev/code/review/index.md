---
title: Code Review Guide
description: How to take part in a FreeCAD pull request review.
weight: 2
---

Anyone can test a change or review its code. Maintainers decide whether to merge it under the [FreeCAD Contribution Process](https://github.com/FreeCAD/FreeCAD/blob/main/CONTRIBUTING.md). For the technical review, use the repository’s [review checklist](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/reviewing-changes.md#review-in-passes).

## Reviewing a pull request

| Task | Where to start |
| --- | --- |
| Understand what the author intended and what changed | Read the linked issue and the completed [pull request template](https://github.com/FreeCAD/FreeCAD/blob/main/.github/pull_request_template.md). For regressions, [trace the change back to its intent](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/reviewing-changes.md#follow-a-regression-back-to-its-intent). |
| Test the result in FreeCAD | Follow the handbook’s [build instructions](/dev/setup/build/) and [test commands](/dev/tech/tests/). The repository explains [how to assess the evidence](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/reviewing-changes.md#check-the-evidence-itself). |
| Give the author feedback | Comment on the relevant lines of the pull request. The [review findings examples](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/reviewing-changes.md#make-findings-actionable) show how to describe a reproducible problem. |
| Request another reviewer or bring the change to a merge meeting | See the [maintainer guide](/dev/teams/maintainers/) and [contribution workflow](/dev/setup/workflow/). |
