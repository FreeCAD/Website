---
title: Release process
description: How FreeCAD schedules releases, stabilizes a branch and decides when to ship.
weight: 14
---

<span id="major-and-minor-releases"></span>FreeCAD creates three release branches each year. Each branch goes through stabilization, public release candidates (RCs), a stable release and, when fixes are available, patch releases. FEP-0003 defines the schedule and release decisions. The [core contribution process](https://github.com/FreeCAD/FreeCAD/blob/main/CONTRIBUTING.md#7-branches-and-releases) specifies branch creation, tags and release titles. Use the [release manager duties and checklist](release-manager) to plan and coordinate the cycle, the [communication templates](release-messages) to prepare announcements, and [release builds and packages](packages) to prepare a tag and verify its downloads. [FEP-0003 — FreeCAD Release Schedule and Process](https://github.com/FreeCAD/FreeCAD-Enhancement-Proposals/blob/master/FEPs/FEP-0003-release-schedule/README.md)

## Plan from the branch date

<span id="major-releases"></span><span id="announcement-preparation"></span><span id="announcement-milestone"></span><span id="final-feature-submission-stage"></span>Work back from the branch date to [prepare the release](release-manager#before-branching). The [branch announcement](release-messages#branch-announcement) tells contributors when to flag release-relevant changes and which branch to test.

| Branch date | Release series | Focus |
| --- | --- | --- |
| 31 January | `YY.1` | Quality and stability. Announce a four-week light feature freeze on `main` before branching. Improvements to merged work, bug fixes and low-risk features can land during the freeze. Defer large or speculative features. |
| 31 May | `YY.2` | Regular release with features and fixes. Development on `main` continues without a general feature freeze. |
| 30 September | `YY.3` | Regular release under the same rules as `YY.2`. |

`YY` is the two-digit year of the January branch in that cycle. Use the two-part series name for planning and milestones. Use three numbers (`YY.N.P`) for the stable version, its Git tag and the GitHub Release title. The first release of the 27.1 series is `27.1.0` (tag `27.1.0`, title **FreeCAD 27.1.0**). Its first patch is `27.1.1`. The January release has the same normal support window as the other two. [FreeCAD's introduction to calendar versioning](/news/2026/06/new-freecad-versioning-scheme-and-development-cycle/)

## Stabilize and decide when to ship

- <span id="pr-review-milestone"></span><span id="pr-merge-phase"></span>**After branching**, maintainers prioritize blockers, regressions and fixes for the release branch in [PR triage](release-manager#stabilization-and-pr-triage). Allow two to four weeks for stabilization. Publish RC1 by the end of that period even if blockers remain. Give testers the exact RC and the list of known issues.
- <span id="release-candidates"></span>**At RC1**, freeze the user interface on all active release branches. Plan subsequent candidates about two weeks apart. The overall target is two or three candidates and a stable release roughly four to six weeks after branching. Update the public estimate as testing progresses. [Preparing and publishing a candidate](release-manager#release-candidates)
- **For a regular release**, aim to ship after RC3. The release manager reviews outstanding blockers with maintainers. In exceptional cases a noncritical fix may be deferred. A blocker that causes data loss cannot be deferred.
- **For a quality-focused release**, address every blocker before shipping. Fix it or explicitly remove its blocker designation with a documented reason. FEP-0003 leaves the general definition of a blocker open.
- <span id="final-release"></span><span id="release-announcement"></span>**When the release is ready**, [publish the stable release and verify the downloads](release-manager#stable-release-and-build-verification), then give the [channel owners](release-messages#handoff-to-channel-owners) the signal to announce it.
- <span id="minor-releases"></span><span id="creation-of-release-milestone"></span><span id="create-a-backport-pr"></span><span id="creating-the-minor-version-release"></span>**After stable**, collect [backports](release-manager#stabilization-and-pr-triage) on the supported release branch. Plan one [patch release](release-manager#patch-releases) per month if backports have landed since the last release. Normal support ends when the next release branches. [FEP-0003 specification](https://github.com/FreeCAD/FreeCAD-Enhancement-Proposals/blob/master/FEPs/FEP-0003-release-schedule/README.md#specification)

## How the 26.3 series shipped {#how-263-shipped}

The first CalVer branch was scheduled for 30 September. On 1 October the coordinator reported creating the branch that day. While `releases/FreeCAD-26-3` stabilized, weeklies from `main` already identified themselves as `27.1.0-dev`. RCs appeared on 8 October, 18 October and 27 November. RC3 reported an empty blocker list. The team shipped stable on 3 December after allowing more time for reports. [Branch-day report](https://github.com/FreeCAD/Assets/issues/12#issuecomment-5933225729) · [RC testing and decisions on DevTalk](https://devtalk.freecad.org/t/freecad-26-3-release-candidates/7249)

During stabilization, developers discussed an OCCT problem affecting older files and a possible FreeCAD workaround. The release coordinator tracked blocker status through the candidates. [21 November developer meeting minutes](https://github.com/FreeCAD/Meetings/blob/main/meetings/developers/2026-11-21/minutes.md)

The candidate tags were `26.3rc1`, `26.3rc2` and `26.3rc3`. The initial stable version was `26.3.0`. The team planned `26.3.1` as the first patch. Publishing the stable GitHub Release started the builds. The team coordinated the public announcement as downloads became available. [26.3 coordination issue and announcement drafts](https://github.com/FreeCAD/Assets/issues/12) · [26.3.0 build run](https://github.com/FreeCAD/FreeCAD/actions/runs/47134836267)
