---
title: WIP Wednesday, 30 December 2026
date: 2026-12-30
draft: false
author: prokoudine
category: update
---

This week in FreeCAD development:

## Sketcher

* chennes fixed a bug in Sketcher where the sketch would be clipped out of the view during its opening animation ([PR#34988](https://github.com/FreeCAD/FreeCAD/pull/34988)).
* RubikaBhyan changed the Scale command’s shortcut from `Z, P, S` to `Z, G` ([PR#34552](https://github.com/FreeCAD/FreeCAD/pull/34552)).

## PartDesign

* chennes fixed a regression in Part to allow unclosed profiles in Lofts ([PR#34502](https://github.com/FreeCAD/FreeCAD/pull/34502)).
* FieteO patched Part Design to purge recomputes of the active feature instead of the whole document ([PR#35272](https://github.com/FreeCAD/FreeCAD/pull/35272)).
* Suraj1215-coder made it possible to set Toroid major and minor radii independently ([PR#35261](https://github.com/FreeCAD/FreeCAD/pull/35261)).
* Ayushjo fixed a bug where a hole would keep the old diameter when the thread class is changed ([PR#35265](https://github.com/FreeCAD/FreeCAD/pull/35265)).

## BIM

* Roy-043 fixed a bug where multiple projects would be added to the same document when running project setup in native mode ([PR#35006](https://github.com/FreeCAD/FreeCAD/pull/35006)).
* eleknader fixed the way width and length changes in the Monolithic covering finish are processed ([PR#35092](https://github.com/FreeCAD/FreeCAD/pull/35092)).

## TechDraw

* Lgt2x fixed a bug in TechDraw where weights would be effectively dropped from control points in rational Bézier curves ([PR#35348](https://github.com/FreeCAD/FreeCAD/pull/35348)).
* WandererFan fixed the incorrect positioning of the vertical dimension text ([PR#34974](https://github.com/FreeCAD/FreeCAD/pull/34974)).

## FEM

* benvial adapted the code to Netgen 6.2.2608 changes ([PR#35090](https://github.com/FreeCAD/FreeCAD/pull/35090)).
* Gspohu patched the code to keep the typed thermal expansion coefficient ([PR#34406](https://github.com/FreeCAD/FreeCAD/pull/34406)).

## Other changes

* YashSuthar983 fixed a crash that would happen when removing a newly inserted component from a subassembly ([PR#35286](https://github.com/FreeCAD/FreeCAD/pull/35286)).

Additional improvements and fixes were contributed by 28arnab, 3x380V, AJRepo, aw-engineer, Ayushjo, chennes, cjmayo, Dikluwe, flaviut, HohoHocCode, jlewin, Lgt2x, mnesarco, noxiouz, PaddleStroke, Pwootage, R-Goc, relikd, Roy-043, ZoeWhisper.

If you want to test the latest weekly build, you can grab it [here](https://github.com/FreeCAD/FreeCAD/releases/tag/weekly-2026.12.30).

## Activity stats

**PR stats**: since the previous report, 81 pull requests have been merged, and 31 new pull requests have been opened.

**Issue stats**: overall, there are 3542 open issues in the tracker, down by 45 from a week ago.
