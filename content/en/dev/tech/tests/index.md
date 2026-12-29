---
title: Automated Testing
description: Automated Testing.
weight: 6
---

The Python `unittest` system hooks directly into the FreeCAD Test Workbench. The standalone Google Test C++ framework generates individual executables for each part of the test suite. FreeCAD also uses Qt tests for GUI behavior.

[FreeCAD testing guidelines](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/testing-and-validation.md)

## Python Testing

Most Python workbenches in FreeCAD already have at least a rudimentary test suite. If you add a file, list it in [CMakeLists.txt](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/CMakeLists.txt) and [import it into the test suite](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/TestPartDesignApp.py). Register application suites in [Init.py](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/Init.py) and GUI-only suites in [InitGui.py](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/InitGui.py).

With the executables from your build on the path, run the registered suite by name. These examples run the Part Design application and GUI suites respectively.

```sh
FreeCADCmd -t TestPartDesignApp
FreeCAD -t TestPartDesignGui
```

[Shape assertions and document cleanup example](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/testing-and-validation.md#make-tests-discriminate-between-correct-and-incorrect-results)

## C++ Testing

Configure your build with `ENABLE_DEVELOPER_TESTS=ON` and build the affected target. CTest discovers the registered tests, which depend on the workbenches and GUI options you enabled. In a Pixi default build, list the tests, then use a name or pattern from that list to run a subset.

```sh
pixi run ctest --test-dir build/relWithDebInfo -N
pixi run ctest --test-dir build/relWithDebInfo -R Sketcher --output-on-failure
```

While you can write a series of standalone tests, it is often more convenient to group them together into a "test fixture." This is a class that your test is derived from, which can
be used both to do setup and teardown, as well as to easily run all tests in the fixture without running the entire suite. [MappedElement test fixture](https://github.com/FreeCAD/FreeCAD/blob/main/tests/src/App/MappedElement.cpp)

Use `pixi run test` for the configured CTest suite. To run a single Google Test directly, start the module’s test executable, for example `Base_tests_run --gtest_filter=Axis.TestMove`. [Axis test fixture](https://github.com/FreeCAD/FreeCAD/blob/main/tests/src/Base/Axis.cpp) · [Qt and Google Test registration](https://github.com/FreeCAD/FreeCAD/blob/main/tests/CMakeLists.txt)

## What CI runs

[Primary CI](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/CI_primary.yml) · [Ubuntu test jobs](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/sub_buildUbuntu.yml) · [GUI suite runner](https://github.com/FreeCAD/FreeCAD/blob/main/.github/scripts/run_gui_tests.py)
