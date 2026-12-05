---
title: Interface elements
description: Design toolbars and task panels that work across FreeCAD workbenches.
weight: 6
---

## Toolbars

Keep frequently used commands within reach and group related actions together. When several commands have similar functions, a grouped action can expose the common choice directly and keep the alternatives in its menu. See [FreeCAD actions](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/Action.h) and the [guidelines on reusing command groups](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/gui-and-translations.md#reuse-quantity-preference-and-command-widgets).

Design for both vertical and horizontal placement. A workbench switch can change which toolbars are visible, and users can customize the layout. A new tool should remain usable at different icon sizes and alongside other toolbars. If a custom widget is needed, check its keyboard interaction, theme and scaling with the [Design Working Group](/dev/teams/design-group/). [Toolbar manager](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/ToolBarManager.cpp) · [Toolbar customization dialog](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/Dialogs/DlgToolbarsImp.cpp)

## Dock windows

A dock window can move, float or share a dock area with other panels. Group controls by the task they support and keep their layout usable at different widths. Allow users to expand secondary settings while keeping common inputs visible. [Layout zones](/dev/design/zones)

### Task panels

For a command that edits the document, use the task dialog framework's standard buttons and accept/reject handling. The base dialog supplies OK and Cancel and defaults to controls at the top. The framework also supports task-specific button sets and positions. Explain what accepting will commit and verify that canceling restores the previous state. [TaskDialog interface](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/TaskView/TaskDialog.h) · [Default position](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/TaskView/TaskDialog.cpp) · [Task view implementation](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/TaskView/TaskView.cpp)

For dimension fields, follow the [quantity widget example](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/gui-and-translations.md#reuse-quantity-preference-and-command-widgets) to set the unit and bind the control to a property.
