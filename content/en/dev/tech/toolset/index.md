---
title: FreeCAD development tool set
description: FreeCAD development tool set.
weight: 1
---

FreeCAD uses C++ and Python. Qt provides application and GUI facilities, Open CASCADE Technology supplies the geometry kernel and Coin3D renders the scene graph. Python code can access Qt through PySide and Coin through Pivy. [Dependencies and build configuration](/dev/setup/dependencies) · [Source tree](/dev/tech/src)

## Modifying FreeCAD

- To build the application, start with the [build environment](/dev/setup/build).
- To change a built-in feature, find its owning module and how it registers application and GUI behavior. [Architecture guidelines](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/architecture.md) · [Feature checklist](/dev/tech/checklist)
- To make an addon or a Python workbench, follow the [Addon Academy](/dev/academy).
- To submit a fix, follow the [contribution workflow](/dev/setup/workflow) and the [FreeCAD Contribution Process](https://github.com/FreeCAD/FreeCAD/blob/main/CONTRIBUTING.md).

## API references

- [Open CASCADE documentation](https://dev.opencascade.org/doc/overview/html/index.html)
- [Qt documentation](https://doc.qt.io/)
- [FreeCAD’s Python API signatures](/dev/tech/python-stubs/) · [Python bindings in the core](/dev/tech/python-binding/)
