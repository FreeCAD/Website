---
title: Application Module
description: Overview of application module structure.
weight: 4
---

FreeCAD modules provide application functionality. For example, Sketcher supplies sketch objects and constraints, and BIM supplies building-modeling tools. A workbench exposes commands, menus and toolbars for a set of tasks. A module can provide objects or services used by several workbenches. [Built-in modules](https://github.com/FreeCAD/FreeCAD/tree/main/src/Mod) · [Architecture guidelines](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/architecture.md)

For a C++ module, App typically owns document objects and operations that also work without a GUI. Gui contains commands, dialogs and view providers that display or edit those objects. Python modules can express the same division through their imports and separate startup scripts. [Sketcher App](https://github.com/FreeCAD/FreeCAD/tree/main/src/Mod/Sketcher/App) · [Sketcher Gui](https://github.com/FreeCAD/FreeCAD/tree/main/src/Mod/Sketcher/Gui) · [BIM sources](https://github.com/FreeCAD/FreeCAD/tree/main/src/Mod/BIM)

![Application module with App and Gui components](schema.svg)
