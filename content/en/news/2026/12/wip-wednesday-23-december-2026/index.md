---
title: WIP Wednesday, 23 December 2026
date: 2026-12-23
draft: false
author: prokoudine
category: update
---

This week in FreeCAD development:

## Sketcher

* UnKabaraQuiDev patched the workbench to consider coincident and tangent constraints when creating fillets ([PR#34581](https://github.com/FreeCAD/FreeCAD/pull/34581)).
* B0cho fixed a bug where a newly created sketch attached to the plane face of a linked Part would attach to the original Part instead of the link ([PR#27988](https://github.com/FreeCAD/FreeCAD/pull/27988)).

## PartDesign

PaddleStroke added a two-sided mode for Helix ([PR#31065](https://github.com/FreeCAD/FreeCAD/pull/31065)):

![New Two-sided option for Helix in PartDesign](pasted-image-1798108205582.webp)

## Assembly

* matt-taylor-git fixed the degrees of freedom counting for grouped objects ([PR#35159](https://github.com/FreeCAD/FreeCAD/pull/35159)).
* clidefrog excluded redundant constraints from degrees of freedom counting ([PR#35105](https://github.com/FreeCAD/FreeCAD/pull/35105)).

## CAM

* awgrover patched the opensbp post-processor to allow "K0" in a G2/G3 ([PR#35017](https://github.com/FreeCAD/FreeCAD/pull/35017)).
* tarman3 fixed adding groups to operations ([PR#32224](https://github.com/FreeCAD/FreeCAD/pull/32224)), patched Boundary 2 dress-up producing extra loops ([PR#33275](https://github.com/FreeCAD/FreeCAD/pull/33275)), fixed a couple of MillFacing’s rectangular spiral issues ([PR#33969](https://github.com/FreeCAD/FreeCAD/pull/33969)) and a bug in Drilling ([PR#34456](https://github.com/FreeCAD/FreeCAD/pull/34456)).

## BIM

* Ads9115 patched ArchCovering: the parametric pattern now creates two copies of the pattern wireframe, one for the top face and one for the bottom face ([PR#34337](https://github.com/FreeCAD/FreeCAD/pull/34337)).
* Ayushjo fixed the WebGL export freezing on detailed shapes ([PR#35030](https://github.com/FreeCAD/FreeCAD/pull/35030)).
* yorikvanhavre separated Window and Door presets  ([PR#34963](https://github.com/FreeCAD/FreeCAD/pull/34963), cherry-picked by Roy-043).
* Roy-043 fixed an issue where adding objects to Arch_Space using Add to Group or drag-and-drop in the project tree would not work ([PR#35033](https://github.com/FreeCAD/FreeCAD/pull/35033)). He also fixed several issues related to IFC importing and saving ([PR#34499](https://github.com/FreeCAD/FreeCAD/pull/34499), [PR#35066](https://github.com/FreeCAD/FreeCAD/pull/35066), and [PR#35171](https://github.com/FreeCAD/FreeCAD/pull/35171)). 

## Other changes

* Roy-043 improved the autogroup function to correctly handle hosted objects in Draft ([PR#34694](https://github.com/FreeCAD/FreeCAD/pull/34694)).
* ABDELRAHMAN-ELRAYES fixed the GUI freeze on deleting a view while HLR worker was running ([PR#35183](https://github.com/FreeCAD/FreeCAD/pull/35183)).
* Gspohu turned the ReducedIntegration property of the CalculiX solver into the Element Formulation drop-down list with “standard”, “reduced integration”, and “incompatible mode” options ([PR#33828](https://github.com/FreeCAD/FreeCAD/pull/33828)).
* Roy-043 enabled Draft’s Snap and Scale widgets ([PR#34912](https://github.com/FreeCAD/FreeCAD/pull/34912)).
* wwmayer added a Preferences option to hide FCBak files in the File Open dialog ([PR#35112](https://github.com/FreeCAD/FreeCAD/pull/35112)).
* Kuzma30 added an option to remove a single Recent Files entry without clearing the entire list ([PR#32177](https://github.com/FreeCAD/FreeCAD/pull/32177)).
* 3x380V contributed a metric ton of fixes for the progress bar, warnings, and tests ([PR#35151](https://github.com/FreeCAD/FreeCAD/pull/35151), [PR#35069](https://github.com/FreeCAD/FreeCAD/pull/35069))
* noxiouz patched FreeCAD to drop unused cache to speed up box selection of faces ([PR#35189](https://github.com/FreeCAD/FreeCAD/pull/35189)).

Additional improvements and fixes were contributed by 007stevendigar-lgtm, 3x380V, Ayushjo, chennes, Connor, flaviut, forbes-0023, ipatch, ItsYoshiSaikono, Lgt2x, matt-taylor-git, Nitin-verma15, PaddleStroke, Roy-043, TheBhowmik, tonyalaribe, tritao, WilliamGao1130.

If you want to test the latest weekly build, you can grab it [here](https://github.com/FreeCAD/FreeCAD/releases/tag/weekly-2026.12.23).

## Activity stats

**PR stats**: since the previous report, 68 pull requests have been merged, and 44 new pull requests have been opened.

**Issue stats**: overall, there are 3587 open issues in the tracker, down by 3 from a week ago.
