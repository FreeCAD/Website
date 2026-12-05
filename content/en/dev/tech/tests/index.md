---
title: Automated Testing
description: Automated Testing.
weight: 6
---

FreeCAD uses Python workbench suites, Google Test for C++ code, and Qt tests for GUI behavior. For help choosing a test, see [coverage by change type](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/testing-and-validation.md#choose-coverage-from-the-failure-and-the-risk).

## Python testing

Add the case to the workbench suite that already exercises the feature. For example, Part Design installs its test files through CMake, imports them into its suite and registers the suite at startup. If you create a new file, check both installation and test discovery. Register GUI-only suites during GUI initialization so the command-line application can load the headless suite. [Part Design tests](https://github.com/FreeCAD/FreeCAD/tree/main/src/Mod/PartDesign/PartDesignTests) · [CMake source list](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/CMakeLists.txt) · [Suite imports](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/TestPartDesignApp.py) · [App registration](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/Init.py) · [GUI registration](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/InitGui.py)

With the executables from your build on the path, run the registered suite by name. These examples run the Part Design application and GUI suites respectively.

```sh
FreeCADCmd -t TestPartDesignApp
FreeCAD -t TestPartDesignGui
```

For a worked geometry test, see the [shape assertions and document cleanup example](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/testing-and-validation.md#make-tests-discriminate-between-correct-and-incorrect-results).

## C++ testing

Configure your build with `ENABLE_DEVELOPER_TESTS=ON` and build the affected target. CTest discovers the registered tests, which depend on the workbenches and GUI options you enabled. In a Pixi default build, list the tests, then use a name or pattern from that list to run a subset.

```sh
pixi run ctest --test-dir build/relWithDebInfo -N
pixi run ctest --test-dir build/relWithDebInfo -R Sketcher --output-on-failure
```

Use `pixi run test` for the configured CTest suite. For a native build, run `ctest --test-dir` with your own build directory. A new Google Test case belongs beside the existing module tests and must appear in that target's CMake source list. Follow a neighboring Qt test when the behavior needs widgets or an event loop. [C++ test tree](https://github.com/FreeCAD/FreeCAD/tree/main/tests/src) · [Qt and Google Test registration](https://github.com/FreeCAD/FreeCAD/blob/main/tests/CMakeLists.txt)

For a concrete example, the Base `Axis.TestMove` case moves an axis and checks both its new base point and its unchanged direction. To run this one Google Test directly, start the `Base_tests_run` executable from your build with `--gtest_filter=Axis.TestMove`. [Axis test fixture](https://github.com/FreeCAD/FreeCAD/blob/main/tests/src/Base/Axis.cpp)

## What CI runs

FreeCAD CI selects jobs for the change. The Ubuntu workflow shows how it runs C++ tests, headless Python tests and GUI-registered Python tests. When reporting local results, identify the suites you ran and the configurations they cover. [Primary CI](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/CI_primary.yml) · [Label-gated platform builds](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/CI_approved.yml) · [Ubuntu test jobs](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/sub_buildUbuntu.yml) · [GUI suite runner](https://github.com/FreeCAD/FreeCAD/blob/main/.github/scripts/run_gui_tests.py)
