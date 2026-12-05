---
title: VSCode guide
description: Guide for getting started with VSCode.
weight: 4
---

Open your FreeCAD source checkout in Visual Studio Code. The repository provides example extension recommendations, build tasks and debugger configurations in `contrib/.vscode`. Copy that directory to `.vscode` at the root of your clone if you want to use them. [VS Code configuration](https://github.com/FreeCAD/FreeCAD/tree/main/contrib/.vscode) · [Build environment](/dev/setup/build)

## Select build configuration

{{< video src="configure.mp4" >}}

In a Pixi checkout, run `pixi run configure` from the source root first. To use CMake Tools, open VS Code in the same development environment (for example, start `pixi shell` and then run `code .`). Use **CMake: Select Configure Preset** and choose the preset matching the checkout's platform and desired configuration. The recordings illustrate the controls. Preset names and paths come from your branch. [CMake presets](https://github.com/FreeCAD/FreeCAD/blob/main/CMakePresets.json) · [Recommended extensions](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/.vscode/extensions.json)

## First build

{{< video src="build.mp4" >}}

Use `pixi run build` in the integrated terminal for the default Pixi configuration. If you selected a preset in CMake Tools, use its build command or the **CMake: build** task for that configuration. [Repository tasks](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/.vscode/tasks.json)

## Launching the built executable and debugging

{{< video src="debug.mp4" >}}

Open **Run and Debug** and select the configuration for the executable you built. The example **Debug FreeCAD** configuration combines C/C++ debugging with a Python debugger attached to FreeCAD's embedded interpreter. Check its executable path, pre-launch tasks and debugger settings against your build directory and platform. To launch without debugging in the default Pixi build, use `pixi run freecad`. [Launch configurations](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/.vscode/launch.json)

## Running tests

{{< video src="testing.mp4" >}}

Use CMake Tools' test explorer or `ctest --test-dir` against your configured build directory to discover tests. The example VS Code tasks may refer to an older `Tests_run` executable. Select a test from CTest or point the debugger at the actual per-module test target in your build. Python workbench tests run through FreeCAD's own test runner. [Running tests](/dev/tech/tests) · [CMake test targets](https://github.com/FreeCAD/FreeCAD/blob/main/tests/CMakeLists.txt)
