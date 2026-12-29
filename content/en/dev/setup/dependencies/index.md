---
title: Dependencies
description: Information about the dependencies in FreeCAD.
weight: 3
---

## Overview

Like most software projects, FreeCAD depends on many other packages. Most critical among these is [Open CASCADE Technology](https://occt3d.com/open-cascade-technology/),
the actual CAD kernel that FreeCAD is built upon.

## Supported versions

Use the files from the branch or release tag you intend to build:

- [CMake minimum and Qt major](https://github.com/FreeCAD/FreeCAD/blob/main/CMakeLists.txt) · [C++ compiler settings](https://github.com/FreeCAD/FreeCAD/blob/main/cMake/FreeCAD_Helpers/CompilerChecksAndSetups.cmake) · [Build options](https://github.com/FreeCAD/FreeCAD/blob/main/cMake/FreeCAD_Helpers/InitializeFreeCADBuildOptions.cmake)
- [Pixi environment](https://github.com/FreeCAD/FreeCAD/blob/main/pixi.toml) · [Resolved package versions](https://github.com/FreeCAD/FreeCAD/blob/main/pixi.lock)

## Major dependencies

### OpenCASCADE

OCCT is a set of C++ libraries that provide functionality required by a CAD application:

* A geometry kernel.
* A topological data model and needed functions to work with shapes (cut, fuse, extrude, and many others).
* Standard import and export processors for files like STEP, IGES, VRML.

[OCCT version check](https://github.com/FreeCAD/FreeCAD/blob/main/cMake/FreeCAD_Helpers/SetupOpenCasCade.cmake)

### Python

In FreeCAD, Python is used during compilation and also at runtime in different ways. [Python version check](https://github.com/FreeCAD/FreeCAD/blob/main/cMake/FreeCAD_Helpers/SetupPython.cmake)

### Qt

FreeCAD uses this toolkit to draw the interface of the program, as well as to provide some advanced networking functionality
and translation facilities. [Qt components](https://github.com/FreeCAD/FreeCAD/blob/main/cMake/FreeCAD_Helpers/SetupQt.cmake)

### PySide and Shiboken

Shiboken is the Python binding generator that Qt for Python uses to create the PySide module, in other words, it is the system that
is used to expose the Qt C++ API to the Python language. FreeCAD's Python code uses the PySide library to draw its user interface elements. [PySide and Shiboken setup](https://github.com/FreeCAD/FreeCAD/blob/main/cMake/FreeCAD_Helpers/SetupShibokenAndPyside.cmake)

### Coin3D

The dependencies Coin, Quarter, and Pivy are collectively part of the Coin3D library system. Coin3D is a high-level 3D graphics library
with a C++ application programming interface. It uses scenegraph data structures to render real-time graphics suitable for all kinds
of scientific and engineering visualization applications. [Quarter sources](https://github.com/FreeCAD/FreeCAD/tree/main/src/Gui/Quarter)

## Installing dependencies

Each OS uses different mechanisms to supply dependencies. These mechanisms are typically designed such that installing a single dependency
also automatically installs all of *its* dependencies, eliminating the need for you to manually install every single dependency by hand.

- [Building with Pixi on Linux, Windows and macOS](/dev/setup/build/#pixi)
- Linux packages: [Ubuntu install script](https://github.com/FreeCAD/FreeCAD/blob/main/package/ubuntu/install-apt-packages.sh) · [Ubuntu CI job](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/sub_buildUbuntu.yml) · [Fedora spec](https://github.com/FreeCAD/FreeCAD/blob/main/package/fedora/freecad.spec)
- [Windows LibPack](/dev/tech/libpack/)
