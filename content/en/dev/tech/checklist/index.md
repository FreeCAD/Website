---
title: Feature checklist
description: Checklist for adding a new feature to an existing workbench in C++.
weight: 5
---

Use a neighboring feature in the same workbench to identify which pieces your change needs. Part Design's Fillet is a complete example of a C++ document feature with a task panel and automated tests.

## App changes

- Define the document object, its persistent properties and its recompute behavior in the workbench's App layer. Keep it usable by headless clients. [Fillet declaration](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/App/FeatureFillet.h) · [Fillet implementation](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/App/FeatureFillet.cpp)
- Add the files to the build and register the type where the module initializes its other features. If you expose a new Python API, follow the [binding guide](/dev/tech/python-binding). [App build rules](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/App/CMakeLists.txt) · [Type registration](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/App/AppPartDesign.cpp)

## Gui changes

- Add a view provider when the feature requires its own representation or editing behavior. A task panel can use a Qt Designer form. [Fillet view provider](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/Gui/ViewProviderFillet.cpp) · [Task panel implementation](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/Gui/TaskFilletParameters.cpp) · [Designer form](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/Gui/TaskFilletParameters.ui)
- Register the view provider, command, icons and toolbar or menu entry as needed. Mark user-visible strings for [translation](/dev/tech/translations). [GUI initialization](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/Gui/AppPartDesignGui.cpp) · [Commands](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/Gui/Command.cpp) · [Workbench menus and toolbars](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/Gui/Workbench.cpp) · [Qt resources](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/Gui/Resources/PartDesign.qrc)

## Test changes

Add a test that builds a model, executes the new operation and verifies an observable result. Include the behavior for changed inputs or an invalid selection when relevant. Register new test files and run the suite from the build that includes your change. [Fillet tests](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/PartDesignTests/TestFillet.py) · [Running and registering tests](/dev/tech/tests)

## Documentation changes

Document the command's inputs, result and any selection requirements in the user documentation. Link the new command from its workbench overview and describe user-visible changes in the release notes. Include the before and after UI in the pull request when applicable. [Writing command documentation](/dev/writing/) · [Contribution requirements](https://github.com/FreeCAD/FreeCAD/blob/main/CONTRIBUTING.md)
