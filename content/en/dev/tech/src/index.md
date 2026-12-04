---
title: Source Tree
description: A picture of the most commonly encountered branches of the FreeCAD Source Tree.
weight: 3
---

The source directory separates shared infrastructure from workbench modules. Use the repository tree for the full list on the branch you are changing. [FreeCAD source tree](https://github.com/FreeCAD/FreeCAD/tree/main/src)

![Partial FreeCAD source tree showing Base, App, Gui and Mod](sourcetree.svg)

| Directory | What you will find |
| --- | --- |
| [`src/Base`](https://github.com/FreeCAD/FreeCAD/tree/main/src/Base) | Shared types and utilities such as vectors, placements, units and parameters |
| [`src/App`](https://github.com/FreeCAD/FreeCAD/tree/main/src/App) | Documents, document objects, properties and recomputation |
| [`src/Gui`](https://github.com/FreeCAD/FreeCAD/tree/main/src/Gui) | Application windows, commands, selection and view providers |
| [`src/Mod`](https://github.com/FreeCAD/FreeCAD/tree/main/src/Mod) | Built-in modules such as BIM, Draft, Part and Sketcher |
| [`src/Tools`](https://github.com/FreeCAD/FreeCAD/tree/main/src/Tools) | Developer tools including binding generation and translations |
| [`tests`](https://github.com/FreeCAD/FreeCAD/tree/main/tests) | C++ and Qt test suites. Python workbench tests usually live alongside their module. |

The [architecture guide](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/architecture.md) explains which layer should own new behavior.
