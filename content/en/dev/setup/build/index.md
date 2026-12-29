---
title: Build environment
description: Set up a build environment for contributing to FreeCAD.
weight: 1
---

## Setting up for Development

1. Fork [FreeCAD](https://github.com/FreeCAD/FreeCAD) on GitHub
2. Clone your fork: for example, on the command line, you can use `git clone --recurse-submodules https://github.com/YourUsername/FreeCAD FreeCAD-src`
3. Change into your FreeCAD clone, e.g. `cd FreeCAD-src`. Set up the upstream repository with `git remote add upstream https://github.com/FreeCAD/FreeCAD.git` and create a branch with `git switch -c my-change`.

## Pixi

One of the easiest ways of creating a standalone FreeCAD build environment with its dependencies in a way that does not affect the rest of your system is to use
[Pixi](https://pixi.sh/latest/).

1. [Install Pixi](https://pixi.sh/latest/installation/).
2. Configure FreeCAD for Linux, macOS or Windows. There are additional steps necessary on Windows, outlined in [Pixi on Windows](#pixi-on-windows).

    `pixi run configure`

3. Build FreeCAD

    `pixi run build`

    If your computer has less RAM than is necessary to run a compiler per processor core, then you can reduce the number of parallel compiler jobs.  For example, if you wish to limit to 4 parallel compiler processes, use the following command:

    `pixi run cmake --build build/relWithDebInfo --parallel 4`

4. Run FreeCAD

    `pixi run freecad`

For the build and debug tasks on your branch, see [pixi.toml](https://github.com/FreeCAD/FreeCAD/blob/main/pixi.toml) and [CMakePresets.json](https://github.com/FreeCAD/FreeCAD/blob/main/CMakePresets.json). Set up the [commit hooks](/dev/code/formatting/#setting-up-pre-commit) with `pixi run pre-commit install`.

### Pixi on Windows

On Windows, Microsoft Visual C++ must match the version used by conda-forge. Select **Desktop development with C++** and a Windows SDK in the Visual Studio Installer. [Windows Pixi build](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/sub_buildPixi.yml)

## Build Environment

To work on FreeCAD, you will need CMake, git, a code editor, a C++ compiler, and a Python interpreter. Install the [development dependencies](/dev/setup/dependencies/) for your platform. On macOS, install the Xcode command line tools.

We **strongly** recommend doing an out-of-source build, that is, building FreeCAD and putting all generated files in a separate directory. Otherwise, the build files will be spread all over the source code, and it will be much harder to sort out one from the other. From the source directory:

```sh
cmake -S . -B build/native -DCMAKE_BUILD_TYPE=RelWithDebInfo
cmake --build build/native --parallel
```

For a multi-configuration generator such as Visual Studio, select the configuration at build time with `cmake --build build/native --config RelWithDebInfo`. Windows LibPack builds also need the LibPack location and settings. [Windows LibPack instructions](/dev/tech/libpack) · [VS Code setup](/dev/setup/vscode) · [CLion setup](/dev/setup/clion)
