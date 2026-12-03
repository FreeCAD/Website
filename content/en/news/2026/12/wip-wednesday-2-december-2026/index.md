---
title: WIP Wednesday, 2 December 2026
date: 2026-12-02
author: prokoudine
draft: false
category: update
tags:
  - WIP
cover:
  image:
  caption:
---

The FreeCAD team has been eliminating blocking issues in preparation for the v26.3 release. Of the 50 pull requests merged in the last 7 days, 12 have been backports from the main development branch to the dedicated 26.3 release branch. This overview focuses on the work in the main branch only.

## Draft

- syedmustafan fixed grid transparency updates ([PR#34631](https://github.com/FreeCAD/FreeCAD/pull/34631)) and hyperlink detection for paths with dashes ([PR#34643](https://github.com/FreeCAD/FreeCAD/pull/34643)).
- latekvo stopped the wire tracker rebuilding the full vertex list on each read and made it reuse previous results instead, which improved performance quite a bit ([PR#34632](https://github.com/FreeCAD/FreeCAD/pull/34632)).

## Part & PartDesign

- UnKabaraQuiDev fixed a bug where PathPattern would place all instances on the XZ plane regardless of what the user selected ([#34680](https://github.com/FreeCAD/FreeCAD/issues/34680)).
- Ayushjo added a warning for when an object attached to a datum line moves on file opening ([PR#34665](https://github.com/FreeCAD/FreeCAD/pull/34665)). He also fixed a release blocker where mapping a plane would work incorrectly in certain scenarios ([PR#34454](https://github.com/FreeCAD/FreeCAD/pull/34454)).

## CAM

Connor fixed the LinuxCNC post-processor ([PR#34718](https://github.com/FreeCAD/FreeCAD/pull/34718)) and patched Adaptive helical entry to use RampFeed so that there’s a way to have separate feed rates for the helical plunge and the adaptive clearing ([PR#34505](https://github.com/FreeCAD/FreeCAD/pull/34505)).

## BIM

Roy-043 fixed IFC exporting for cases where doors and windows were omitted when they were parts of an assembly ([PR#31636](https://github.com/FreeCAD/FreeCAD/pull/31636)). He also removed user-visible references to several workbenches that are no longer relevant for various reasons ([PR#34616](https://github.com/FreeCAD/FreeCAD/pull/34616)).

## Other changes

- alfrix improved the way FreeCAD calculates the width of the on-view parameter boxes in Sketcher so that the number and the unit are always visible and not cut off ([PR#32710](https://github.com/FreeCAD/FreeCAD/pull/32710)).
- PaddleStroke fixed a STEP exporting crash that occurred when passing color components to OCCT (cherry-picked by maxwxyz, [PR#34188](https://github.com/FreeCAD/FreeCAD/pull/34188)).
- oursland fixed six use-after-free crashes in the property editor and task view ([PR#32007](https://github.com/FreeCAD/FreeCAD/pull/32007)).

Additional improvements and fixes were contributed by Ayushjo, chennes, Lgt2x, maxwxyz, oursland, and PaddleStroke.

If you want to test the latest weekly build, you can grab it [here](https://github.com/FreeCAD/FreeCAD/releases/tag/weekly-2026.12.02).

## Activity stats

**PR stats**: since the previous report, 50 pull requests have been merged, and 52 new pull requests have been opened.

**Issue stats**: overall, there are 3544 open issues in the tracker, up by 9 from two weeks ago. There are currently zero unresolved blocker issues for v26.3, so the v26.3 release can happen any day now.
