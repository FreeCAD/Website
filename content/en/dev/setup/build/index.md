---
title: Build environment
description: Set up a build environment for contributing to FreeCAD.
weight: 1
---

## Setting up for development

Fork [FreeCAD on GitHub](https://github.com/FreeCAD/FreeCAD). Clone your fork, including its submodules, and switch into the source directory. Replace `YOUR-USERNAME` with your GitHub account name.

```sh
git clone --recurse-submodules https://github.com/YOUR-USERNAME/FreeCAD.git
cd FreeCAD
git remote add upstream https://github.com/FreeCAD/FreeCAD.git
git switch -c my-change
```

## Pixi

On Linux, macOS and Windows, [install Pixi](https://pixi.sh/latest/installation/). Windows also needs the [Visual Studio build tools](#pixi-on-windows). Run the following from the root of your checkout. Configuration initializes the submodules, CMake writes the build files, and the build compiles FreeCAD. The launch task selects the executable for your platform. See the [tasks and supported platforms](https://github.com/FreeCAD/FreeCAD/blob/main/pixi.toml) and [CMake presets](https://github.com/FreeCAD/FreeCAD/blob/main/CMakePresets.json) for the branch you checked out.

```sh
pixi run configure
pixi run build
pixi run freecad
```

To limit parallel jobs in the default build, run `pixi run cmake --build build/relWithDebInfo --parallel 4`. After switching branches, configure again if submodules or build settings changed. The default `RelWithDebInfo` configuration includes debugging symbols. For a debug build use the corresponding `configure-debug`, `build-debug` and `freecad-debug` tasks.

Install the commit hooks once in your clone with `pixi run pre-commit install`. Run the relevant [tests](/dev/tech/tests) before [opening a pull request](/dev/setup/workflow). [Formatting and hook coverage](/dev/code/formatting)

### Pixi on Windows

Install the Visual Studio C++ build tools with the **Desktop development with C++** workload and a Windows SDK. Match the MSVC toolchain to the one supported by the checkout's environment. The Pixi CI workflow shows the Windows runner used to build FreeCAD. [Windows Pixi build](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/sub_buildPixi.yml)

## Build environment

For a native build, install the compiler and [development dependencies](/dev/setup/dependencies) for your platform. On macOS, install the Xcode command line tools and an SDK. Configure a separate build directory and pass that same directory to the build command. From the source root, a single-configuration generator can be used as follows.

```sh
cmake -S . -B build/native -DCMAKE_BUILD_TYPE=RelWithDebInfo
cmake --build build/native --parallel
```

For a multi-configuration generator such as Visual Studio, select the configuration at build time with `cmake --build build/native --config RelWithDebInfo`. Windows LibPack builds also need the LibPack location and settings. [Windows LibPack instructions](/dev/tech/libpack) · [VS Code setup](/dev/setup/vscode) · [CLion setup](/dev/setup/clion)
