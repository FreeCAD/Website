---
title: WIP Wednesday, 9 December 2026
date: 2026-12-09
draft: false
author: prokoudine
category: update
---

As usual, this series of posts focuses on changes in the main development branch. The dev team will continue merging some of the fixes to the stable branch for future updates to version 26.3. There have been 19 such backports in the last 7 days.


## CAM



* Connor added basic 3+2 simulation support ([PR#34173](https://github.com/FreeCAD/FreeCAD/pull/34173)), added tool holders to tool bits ([PR#33379](https://github.com/FreeCAD/FreeCAD/pull/33379)), and applied various fixes ([PR#34783](https://github.com/FreeCAD/FreeCAD/pull/34783), [PR#34814](https://github.com/FreeCAD/FreeCAD/pull/34814), ([PR#34899](https://github.com/FreeCAD/FreeCAD/pull/34899), [PR#34903](https://github.com/FreeCAD/FreeCAD/pull/34903), [PR#34838](https://github.com/FreeCAD/FreeCAD/pull/34838), [PR#34901](https://github.com/FreeCAD/FreeCAD/pull/34901), [PR#34904](https://github.com/FreeCAD/FreeCAD/pull/34904), [PR#34906](https://github.com/FreeCAD/FreeCAD/pull/34906), [PR#34905](https://github.com/FreeCAD/FreeCAD/pull/34905)). 
* sliptonic reduced Toolpath saving time by 30% on larger files ([PR#34605](https://github.com/FreeCAD/FreeCAD/pull/34605)) and removed unused precision post-processor properties ([PR#34582](https://github.com/FreeCAD/FreeCAD/pull/34582)).
* Dimitris75 fixed Z-Level's Adaptive cut pattern in Planar Surface to reduce the number of collisions to pretty much zero ([PR#33338](https://github.com/FreeCAD/FreeCAD/pull/33338)).
* tarman3 made job selection in CommandPathPost more convenient ([PR#34490](https://github.com/FreeCAD/FreeCAD/pull/34490)) and applied several minor fixes and improvements ([PR#34556](https://github.com/FreeCAD/FreeCAD/pull/34556), [PR#34468](https://github.com/FreeCAD/FreeCAD/pull/34468), [PR#34835](https://github.com/FreeCAD/FreeCAD/pull/34835)).


## BIM

Roy-043 fixed propagating clipped views to new 3D views ([PR#31104](https://github.com/FreeCAD/FreeCAD/pull/31104)). He also fixed the importing of 2D circular edges in IFC files ([PR#31598](https://github.com/FreeCAD/FreeCAD/pull/31598)) and the exporting of arrays to IFC ([PR#33346](https://github.com/FreeCAD/FreeCAD/pull/33346)), and applied a few more fixes ([PR#31685](https://github.com/FreeCAD/FreeCAD/pull/31685), [PR#34851](https://github.com/FreeCAD/FreeCAD/pull/34851), [PR#34852](https://github.com/FreeCAD/FreeCAD/pull/34852), [PR#34833](https://github.com/FreeCAD/FreeCAD/pull/34833), [PR#31562](https://github.com/FreeCAD/FreeCAD/pull/31562)).


## Other changes



* davidgilkaufman improved the accuracy of heuristics in toBiArc in both Part and CAM ([PR#34603](https://github.com/FreeCAD/FreeCAD/pull/34603)).
* Ayushjo fixed a crash when attempting to transform features outside a body ([PR#34827](https://github.com/FreeCAD/FreeCAD/pull/34827)).
* Lgt2x activated and fixed all tests in FEM ([PR#34435](https://github.com/FreeCAD/FreeCAD/pull/34435)).

Additional improvements and fixes were contributed by Ads9115, Ayushjo, chennes, DanDucky, flaviut, gmenche, howtion0, kotovasia5120, maxwxyz, noxiouz, Roy-043, syedmustafan, tritao, .

If you want to test the latest weekly build, you can grab it[ here](https://github.com/FreeCAD/FreeCAD/releases/tag/weekly-2026.12.09).


## Activity stats

**PR stats**: since the previous report, 75 pull requests have been merged, and 47 new pull requests have been opened.

**Issue stats**: overall, there are 3569 open issues in the tracker, up by 25 from two weeks ago.
