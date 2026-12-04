---
title: Windows LibPack
description: Maintaining the FreeCAD LibPack for Windows.
weight: 19
---

The LibPack supplies prebuilt dependencies for compiling FreeCAD on Windows.

## Use a published LibPack

Choose a release for the intended FreeCAD branch, processor architecture, compiler toolset and build configuration. [LibPack releases](https://github.com/FreeCAD/FreeCAD-LibPack/releases) · [CI archive selection](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/actions/windows/getLibpack/action.yml)

Extract the archive and set `FREECAD_LIBPACK_DIR` to the extracted library directory when configuring FreeCAD with CMake. To run directly from a build tree, use the copy settings in the LibPack instructions. [Using the LibPack](https://github.com/FreeCAD/FreeCAD-LibPack/blob/main/Readme.md)

## Update or build a LibPack

[Building the LibPack](https://github.com/FreeCAD/FreeCAD-LibPack#building-the-libpack) · [Component definitions](https://github.com/FreeCAD/FreeCAD-LibPack/blob/main/config.json) · [Build recipes](https://github.com/FreeCAD/FreeCAD-LibPack/blob/main/compile_all.py)
