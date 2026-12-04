---
title: Layout zones
description: Place controls around the document while respecting customizable layouts.
weight: 7
---

A user editing a sketch or positioning a part needs to see the result while adjusting it. Keep the central document area clear and place task-specific controls within easy reach of the work.

![Central area of focus around the document](focus.svg)

The illustration shows a reference arrangement for discussing where a control belongs. Dock positions, toolbar orientation, icon size and the workbench selector can vary with the user's settings, platform and theme. Use Qt layouts and check the result with a narrower window and scaled fonts. [Toolbar implementation](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/ToolBarManager.cpp) · [Workbench selector](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/WorkbenchSelector.cpp)

![Reference layout showing document area, toolbars, dock areas and status bar](zones.svg)

| Area | Design considerations |
| --- | --- |
| Main view and document tabs | Reserve space for modeling, drawing pages and other document views. Keep overlays near the edges and check that they leave selection and navigation usable. |
| Model and Tasks panels | The Model panel presents the document tree and properties. The Tasks panel holds controls for the active operation. Users can dock these together or separately. |
| Menus and toolbars | Put workbench commands in logical groups and keep global actions recognizable across workbench switches. Respect the user's toolbar positions. |
| Workbench selector | FreeCAD supports tab and drop-down presentations. Keep both usable when adding a workbench. |
| Status bar | Use [input hints](/dev/design/hints/) to show which actions are available at the current step. |

In the GUI source, the [main window](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/MainWindow.cpp) manages document views, the [Model panel](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/ComboView.cpp) combines the tree and property editor, and the [Tasks view](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/TaskView/TaskView.cpp) hosts the active task dialog.

Proposals for changing these areas belong in a design discussion. For example, the November 2026 DWG meeting explored tabbed panels and recorded no decision to adopt them. [DWG meeting minutes](https://github.com/FreeCAD/Meetings/blob/main/meetings/dwg/2026-11-11/minutes.md)
