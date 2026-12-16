---
title: WIP Wednesday, 16 December 2026
date: 2026-12-16
draft: false
author: prokoudine
category: update
---

This week in FreeCAD development:

## CAM

* tarman3 added a Finish Depth option to the Profile operation ([PR#34758](https://github.com/FreeCAD/FreeCAD/pull/34758)) and the Handle Multiple Features option to the Pocket Shape operation ([PR#33038](https://github.com/FreeCAD/FreeCAD/pull/33038)).
* Dimitris75 fixed several issues in Planar Surface ([PR#33834](https://github.com/FreeCAD/FreeCAD/pull/33834)).
* Connor added a possibility to add a job-level WCS to avoid model shifts in some situations ([PR#34709](https://github.com/FreeCAD/FreeCAD/pull/34709)) and a Face Mill toolbit shape ([PR#34817](https://github.com/FreeCAD/FreeCAD/pull/34817)).
* sliptonic switched the toolpath storage form to binary for performance’s sake and added two pieces of data to the toolpath model: Tool axis and operation-level annotations ([PR#34606](https://github.com/FreeCAD/FreeCAD/pull/34606)). He also redesigned ([PR#32044](https://github.com/FreeCAD/FreeCAD/pull/32044)) the asset manager to make it support non-local stores (or tool servers, if you will).
* davidgilkaufman fixed a bug where the adaptive operation would generate some moves with too high a cut load ([PR#34144](https://github.com/FreeCAD/FreeCAD/pull/34144)).
* jkvfc added a new machine-level Trim Trailing Zeros preference to trim unnecessary trailing zeros from formatted axis and angle values in postprocessor output ([PR#34571](https://github.com/FreeCAD/FreeCAD/pull/34571)).
* Rimas2200 fixed a bug where arc moves could be missing in the 3D view after a recompute ([PR#33148](https://github.com/FreeCAD/FreeCAD/pull/33148)).

## BIM

* syedmustafan separated Beam and Column presets so that selecting one doesn’t affect the other due to shared StructurePreset ([PR#34642](https://github.com/FreeCAD/FreeCAD/pull/34642)).
* Roy-043 fixed a bug where some commands would ignore the AutoGroup setting ([PR#34696](https://github.com/FreeCAD/FreeCAD/pull/34696)).
* eleknader fixed a design issue where undoing “Add Component” would require a recompute ([PR#35079](https://github.com/FreeCAD/FreeCAD/pull/35079)).

## Other changes

* UnKabaraQuiDev improved the user interface of Point Pattern in Part Design ([PR#34713](https://github.com/FreeCAD/FreeCAD/pull/34713)).
* timaydin added object type display in the project tree tooltips ([PR#32752](https://github.com/FreeCAD/FreeCAD/pull/32752)).

Additional improvements and fixes were contributed by 3x380V, andretorresdg, Ayushjo, chennes, Connor, davidgilkaufman, flaviut, gudnimg, ipatch, jsquaredz, Lgt2x, maxwxyz, mnesarco, paullee0, Roy-043, tarman3, and wwmayer.

If you want to test the latest weekly build, you can grab it [here](https://github.com/FreeCAD/FreeCAD/releases/tag/weekly-2026.12.16).

## Activity stats

**PR stats**: since the previous report, 53 pull requests have been merged, and 64 new pull requests have been opened.

**Issue stats**: overall, there are 3590 open issues in the tracker, up by 21 from a week ago.
