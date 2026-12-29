---
title: Application Module
description: Overview of application module structure.
weight: 4
---

The functionality of FreeCAD is separated into Modules. Some Modules are built into FreeCAD and some are Extension Modules (a form of plug-in).

Application Modules provide specialized functions and may store specialized data. Examples of Application Modules are [BIM](https://github.com/FreeCAD/FreeCAD/tree/main/src/Mod/BIM) (for buildings) and [Sketcher](https://github.com/FreeCAD/FreeCAD/tree/main/src/Mod/Sketcher) (for drawing Sketches).

Application Modules are almost always divided into two parts: [App](https://github.com/FreeCAD/FreeCAD/tree/main/src/Mod/Sketcher/App) which manages the relevant document objects and operations on them, and [Gui](https://github.com/FreeCAD/FreeCAD/tree/main/src/Mod/Sketcher/Gui) which handles the display.

![Application Module Overview](schema.svg)

[Architecture guidelines](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/architecture.md)