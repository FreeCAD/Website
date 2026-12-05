---
title: Roadmap
description: Follow FreeCAD development priorities, design proposals and release plans.
weight: 4
icon: map
---

## Find work planned for a release

Start with the milestones in the application repository. Each milestone collects issues and pull requests targeted for that series. Follow the individual pull request to see whether it has merged, and consult the published release to see what users can download. The release schedule defines when branches are cut and how stabilization works. [FreeCAD milestones](https://github.com/FreeCAD/FreeCAD/milestones) · [Published releases](https://github.com/FreeCAD/FreeCAD/releases) · [Release schedule (FEP-0003)](https://github.com/FreeCAD/FreeCAD-Enhancement-Proposals/blob/master/FEPs/FEP-0003-release-schedule/README.md)

## Working on longer-term objectives

| Objective from the development roadmap | Where a contributor can start |
| --- | --- |
| Keep models stable as designs change | Reproduce the failure on an existing document. Check how recompute, links and subelement references behave when geometry changes. [Documents and geometry guide](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/documents-and-geometry.md) |
| Improve assembly and materials workflows | Compare the workflow with the built-in implementations, identify the missing behavior, and check the relevant FEP before proposing an API change. [Assembly module](https://github.com/FreeCAD/FreeCAD/tree/main/src/Mod/Assembly) · [Material module](https://github.com/FreeCAD/FreeCAD/tree/main/src/Mod/Material) |
| Make common tasks easier to learn | Trace a task from command discovery to its result. Look for inconsistent terminology, redundant steps and problems recovering from errors. [Design guide](/dev/design/intro) |
| Make addons work reliably with FreeCAD | Exercise the workflow through the addon API and check the effect on existing addons. Document any necessary migration in the pull request. [Contribution requirements](https://github.com/FreeCAD/FreeCAD/blob/main/CONTRIBUTING.md#5-contribution-requirements) · [Addon Academy](/dev/academy/) |
| Help people find and maintain documentation | Update user instructions with the feature they describe and include examples for contributors when the API changes. [Documentation writing](/dev/writing/) |

## Propose a change

Use the [design proposal guide](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/design-proposals.md#choose-a-proportionate-discussion) to decide whether your change needs an issue, a working-group discussion or a FreeCAD Enhancement Proposal. Look for earlier decisions in the [FEP index](https://github.com/FreeCAD/FreeCAD-Enhancement-Proposals#feps) and [developer meeting records](https://github.com/FreeCAD/Meetings/tree/main/meetings/developers).

The CAD Working Group and Design Working Group look after the CAD and UX/UI roadmaps respectively. See their [charters in FEP-0008](https://github.com/FreeCAD/FreeCAD-Enhancement-Proposals/blob/master/FEPs/FEP-0008-project-group-structure/README.md#current-working-groups).

## Funding priorities

The FreeCAD Project Association publishes an annual report and a plan for its funding. For example, its 2026 plan gives priority to maintenance work including bug fixes, documentation, testing, refactoring and translation. Contributors choose what to work on, and maintainers review changes through the project's contribution process. Funding applications follow the FPA's grant rules. [FPA annual report and 2026 plan](https://fpa.freecad.org/annualreports/2026.html) · [FPA grant program](https://fpa.freecad.org/handbook/process/grant-program-rules.html)

## Historical roadmap and the 1.0 release

The original roadmap set long-term goals for model stability, assembly, usability, extensibility and documentation. Its four priorities for FreeCAD 1.0 were topological naming mitigation, a built-in Assembly workbench, a unified materials system and a better first-run experience. FreeCAD 1.0 shipped in November 2024. Read the original objectives for the design rationale and the release notes for the changes that shipped. [Original roadmap](https://github.com/FreeCAD/DevelopersHandbook/blob/main/roadmap/index.md) · [Original 1.0 goals](https://github.com/FreeCAD/DevelopersHandbook/blob/main/roadmap/next.md) · [FreeCAD 1.0 release notes](/releases/1-0/)
