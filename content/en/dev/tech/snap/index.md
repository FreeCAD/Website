---
title: Snap package
description: Maintaining the Snap package.
weight: 20
---

<span id="important-links"></span>Snap is a downstream package. Its maintainers build and publish it from a dedicated repository, independently of the official FreeCAD GitHub Release builds. Share the upstream tag with them and coordinate the target Snap Store channel. [FreeCAD Snap repository](https://github.com/FreeCAD/FreeCAD-snap) · [FreeCAD on the Snap Store](https://snapcraft.io/freecad)

## Publish a release or release candidate

1. <span id="routine-maintenance"></span>Update the FreeCAD part's `source-tag` in `snap/snapcraft.yaml` on the packaging repository's `stable` branch. Review the dependency snap channel for that build. The [26.3rc2 packaging change](https://github.com/FreeCAD/FreeCAD-snap/pull/321) shows both changes together.
2. Merging recipe changes to `stable` starts the **Publish Release** workflow. Its default store channel is **candidate**, including for builds from the `stable` branch. The workflow also accepts a packaging ref and a target channel when started manually. [Release-branch publishing workflow](https://github.com/FreeCAD/FreeCAD-snap/blob/stable/.github/workflows/publish-release.yml)
3. Check the candidate's upstream version and available architectures. For a stable release, coordinate publication to **stable** with the Snap maintainers and confirm the version in the [Snap Store](https://snapcraft.io/freecad).

Development builds use **edge**. The packaging repository also has a workflow to promote an edge revision to **beta**. Check whether that workflow is enabled before relying on a weekly promotion. [Snap channels](https://github.com/FreeCAD/FreeCAD-snap#channels) · [Packaging workflows](https://github.com/FreeCAD/FreeCAD-snap/actions)

## Packaging dependencies

<span id="dependencies"></span>The release recipe declares its Ubuntu base, KDE extension and dependency snap channels. Check the FreeCAD part's `source-tag` to identify which upstream release or candidate the recipe builds. When updating OCCT or Gmsh, check both the dependency build and the channel consumed by the FreeCAD recipe. [Release recipe](https://github.com/FreeCAD/FreeCAD-snap/blob/stable/snap/snapcraft.yaml) · [26.3 dependency changes](https://github.com/FreeCAD/FreeCAD-snap/pull/321)
