---
title: Zones
description: Zones.
weight: 7
---

The circle shown in the image below can be considered a 'hot zone' where a user should be able to focus attention on the work/task being performed.

![Focus](focus.svg)

*Note: the corners have ease of positioning of the mouse cursor. Special use of screen corners should be reserved for global application functionality only and not implemented without careful deliberation.*

Below is the notional zone layout of the FreeCAD user interface. Dock positions, toolbars and the workbench selector can vary with the user’s settings.

![Zones](zones.svg)

**Title Bar:** Any modifications to this area has to be carefully considered because of cross-platform compatibility and should only be done in the core of FreeCAD. Individual workbenches should not attempt to modify it.

**Menu Bar:** There shall be no insertion of non-standard elements (ie. QComboBox) in this area by individual workbenches.

**Global Function Toolbar:** This toolbar is primarily designated for global functions across any workbench. [Toolbar implementation](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/ToolBarManager.cpp)

**Workbench Navigation Bar:** The [workbench selector](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/WorkbenchSelector.cpp) provides tab and drop-down layouts.

**[Main View](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/MainWindow.cpp):** This area is dedicated for displaying the work being performed. Overlaying of minimal elements is allowed. Widgets overlaid in this area should be limited to the outer edges and corners, such elements shall be used sparingly.

**Dock areas:** The [Model panel](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/ComboView.cpp) contains the tree view and property editor. The [Tasks panel](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/TaskView/TaskView.cpp) displays options for the active task.

**Document Tab Bar:** This is used for tab navigation of various document windows only.

**Status Bar:** The status bar provides contextual information about the position of the mouse cursor in relation to the objects in the main view. This section of the UI is also home to some global controls within FreeCAD. It also displays [input hints](/dev/design/hints/).
