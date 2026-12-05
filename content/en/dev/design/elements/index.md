---
title: Interface Primary Elements
description: Interface Primary Elements.
weight: 6
---

## Toolbars

Toolbar management in complex technical software such as CAD poses unique challenges as there are often hundreds of potential tools, functions, or features which may require ready access within the GUI. The [Pareto-Principle](principles#pareto-principle) (80/20 rule) should be the basis for how toolbars are populated.

**Toolbar Organization Guidelines:**

- In accordance with the [Pareto Principle](principles#pareto-principle), where a group of related functions consist of one which covers a majority of cases, a [menu button](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/Action.h) should be formed to group those related functions into a single toolbar slot. The most common or likely to be used function should be presented as the default from that group on the toolbar.

- Toolbars should be broken into logical groupings, both visually (iconography), and functionally. Avoid use of many specialized toolbars in favor of more moderate sized toolbars. See the [toolbar manager](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/ToolBarManager.cpp) and [toolbar customization dialog](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/Dialogs/DlgToolbarsImp.cpp).

**Toolbar Buttons:**

- Use the [existing command and menu widgets](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/gui-and-translations.md#reuse-quantity-preference-and-command-widgets). Other widgets may be used in special circumstances. The developer must ensure that the introduced widget is visually consistent and does not stand out above other tools. Review custom toolbar widgets with the [Design Working Group](/dev/teams/design-group/).

- Toolbars which toggle/indicate a functional state can do so via change in icon (color or inclusion of an indicator)

## Dock Windows

These are the dockable panels that typically reside docked to the left, right or bottom edges of the FreeCAD UI.

### Task panels

These panels are a quintessential component of FreeCAD's interface. A task panel is the means by which a user interacts with the current task being performed. Tasks range from controlling sketch elements to defining parameters for a feature such as a Chamfer or setting up CNC machining.

The [task dialog](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/TaskView/TaskDialog.h) provides OK and Cancel by default. Its [default button position](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/TaskView/TaskDialog.cpp) is at the top of the panel.

- Minimize the width of the panel as much as possible through good use of space, arrangement of widgets, and [naming](naming).

- Follow the [80/20 rule](principles#pareto-principle), and by default only expose the most commonly needed controls/data to avoid overwhelming users with information/settings when they are not needed. This allows the user to expand more advanced settings, controls or information when the need arises.
