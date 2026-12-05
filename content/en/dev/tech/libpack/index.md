---
title: Windows LibPack
description: Maintaining the FreeCAD LibPack for Windows.
weight: 19
---

The LibPack supplies prebuilt dependencies for compiling FreeCAD on Windows. It also lets developers test changes to individual libraries. For a standard development environment using the packages selected by FreeCAD, see [building with Pixi](/dev/setup/build#pixi).

## Use a published LibPack

Choose a release for the intended FreeCAD branch, processor architecture, compiler toolset and build configuration. The LibPack release notes list the available archives. For the combination tested by FreeCAD CI, consult the Windows job and its download action on the branch you are building. [LibPack releases](https://github.com/FreeCAD/FreeCAD-LibPack/releases) · [Windows build job](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/sub_buildWindows.yml) · [CI archive selection](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/actions/windows/getLibpack/action.yml)

Extract the archive and set `FREECAD_LIBPACK_DIR` to the extracted library directory when configuring FreeCAD with CMake. To run directly from a build tree, use the copy settings in the LibPack instructions. [Using the LibPack](https://github.com/FreeCAD/FreeCAD-LibPack/blob/main/Readme.md)

## Update or build a LibPack

The LibPack repository maintains prerequisites, source versions, patches and build commands. To change a library, update its entry in `config.json` and adjust the corresponding build method in `compile_all.py` if needed. Use `create_libpack.py` with the documented options for the target architecture and build mode. Build FreeCAD against the resulting pack before updating the archive used by CI. [Build instructions](https://github.com/FreeCAD/FreeCAD-LibPack#building-the-libpack) · [Component definitions](https://github.com/FreeCAD/FreeCAD-LibPack/blob/main/config.json) · [Build recipes](https://github.com/FreeCAD/FreeCAD-LibPack/blob/main/compile_all.py)
