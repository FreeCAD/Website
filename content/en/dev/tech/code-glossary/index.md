---
title: Developer's Glossary
description: Some terms that a developer may run across.
weight: 2
---

Note that there may be subtle differences in how some terms are used by developers vs how they are used by users.

* Binding: the mechanism for linking C++ functionality to and from Python.
* CI (Continuous Integration): the mechanism by which Pull Requests are automatically built and unit tested.
* Feature: generally, an object derived from App::DocumentObject.  Also used to refer to a single step in the evolution of a PartDesign Body.
* LibPack: a library of FreeCAD dependencies used on the Windows platform.
* Preference: a setting, often stored as a user parameter. See [preferences](/dev/tech/preferences).
* Quarter: the integration that displays Coin3D scene graphs in a Qt view. [QuarterWidget](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/Quarter/QuarterWidget.h)
* Pull Request: how a contributor indicates that they have a change to be merged
* ViewProvider: the GUI object that represents an application object and can control its display, selection and editing. [View provider interface](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/ViewProvider.h)

## See Also

* [Addon Academy glossary of document, workbench and addon terms](/dev/academy/topics/glossary/)
* [Contributing](https://github.com/FreeCAD/FreeCAD/blob/main/CONTRIBUTING.md)
