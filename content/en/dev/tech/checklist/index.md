---
title: Feature checklist
description: Checklist for adding a new feature to an existing workbench in C++.
weight: 5
---

The checklist itemizes the tasks involved in adding a wholly new feature to an
existing module (workbench). It assumes that the existing workbench
and the new feature are written in C++.

The module code is divided into an App portion that deals with the document and
its objects and a Gui portion that deals with visual aspects.

## App changes

- Add the feature’s [declaration](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/App/FeatureFillet.h) and [implementation](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/App/FeatureFillet.cpp) to the module’s [CMakeLists.txt](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/App/CMakeLists.txt).
- Add includes and init calls for new objects in the [module initialization](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/App/AppPartDesign.cpp). For a new Python binding, see [Python Binding](/dev/tech/python-binding/).

## Gui changes

- Add the [ViewProvider](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/Gui/ViewProviderFillet.cpp) and, if needed, a [task dialog](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/Gui/TaskFilletParameters.cpp) and [Qt Designer form](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/Gui/TaskFilletParameters.ui).
- Add init calls for new objects in [Gui initialization](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/Gui/AppPartDesignGui.cpp).
- Add the [command](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/Gui/Command.cpp), [menu and toolbar entry](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/Gui/Workbench.cpp) and [icon resource](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/Gui/Resources/PartDesign.qrc).

## Test changes

- Add a [test for the new feature](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/PartDesignTests/TestFillet.py). Add the file to the module’s CMakeLists.txt and [register the test](/dev/tech/tests/#python-testing).

## Documentation changes

- Add the [command documentation](/dev/writing/) and an entry in the workbench overview.
