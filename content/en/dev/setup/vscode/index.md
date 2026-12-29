---
title: VSCode guide
description: Guide for getting started with VSCode.
weight: 4
---

A convenient way of working with the FreeCAD source code is to use an IDE or Integrated Development Environment. The FreeCAD repository contains [a VSCode configuration](https://github.com/FreeCAD/FreeCAD/tree/main/contrib/.vscode) which makes it particularly easy to get started with.

After [cloning your fork](/dev/setup/build/), open VSCode and select `File > Open Folder`, then select the folder where you have cloned your fork of the repo.

Be sure to copy the `.vscode` folder inside `/contrib` to the root directory of the repo (`/.vscode`).

VSCode will probably ask to install the recommended extensions: say `yes`. If it doesn’t, use the [extension recommendations](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/.vscode/extensions.json).

## Select build configuration

{{< video src="configure.mp4" >}}

In a Pixi checkout, launch VSCode from `pixi shell` with `code .`. Use **CMake: Select Configure Preset** to select the [preset for your platform and build type](https://github.com/FreeCAD/FreeCAD/blob/main/CMakePresets.json).

## First build

{{< video src="build.mp4" >}}

To build, either:

- Run `pixi run build`, or
- Press `Ctrl + Shift + B`, or
- Click the build button with the cog icon in the status bar, or
- Run the [`CMake: build` task](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/.vscode/tasks.json)

**NOTE:** The first build takes a while.

**NOTE:** If you change configuration (see step above) you will have to build again.

## Launching the built executable and debugging

{{< video src="debug.mp4" >}}

On the left panel go to the debug section and click the little green play button. Alternatively press `F5`. Select the [launch configuration](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/.vscode/launch.json) for your build directory.

## Running tests

{{< video src="testing.mp4" >}}

The IDE supports running FreeCAD tests as well. On the left panel go to the testing section and click the play button. A build takes place and then all the tests are run and results reported.

The example VS Code tasks may refer to an older `Tests_run` executable. Select a test from CTest or point the debugger at the actual per-module test target in your build. Python tests run from the Test workbench or [FreeCAD’s test runner](/dev/tech/tests/).
