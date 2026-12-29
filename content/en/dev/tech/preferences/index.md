---
title: Preferences
description: How to handle, retrieve and update user preferences.
weight: 10
---

The `user.cfg` XML file contains a hierarchical list of the user parameters saved by FreeCAD.

Workbench preferences commonly have their own branch under `BaseApp/Preferences/Mod`.

There are two ways of updating preferences:

- the [Tools → Edit Parameters](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/Dialogs/DlgParameterImp.cpp) menu entry
  - this is a general purpose preference editor that can change any parameter in the hierarchy. This editor does not perform any validation or suggest valid values.

- [custom preference dialogs](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/Dialogs/DlgPreferencesImp.cpp)
  - [a sample dialog](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/Part/Gui/DlgSettingsGeneral.cpp)
  - these dialogs use [custom FreeCAD widgets](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/PrefWidgets.h) to update preference values.  Each preference widget has two special properties: prefEntry and prefPath.  prefPath identifies the branch of the preference hierarchy and prefEntry identifies the leaf node to be updated.
  - two entries are needed in the dialog for each preference value - onSave() in saveSettings and onRestore() in loadSettings().

Preference values are retrieved (and sometimes set) using functions from [Base/Parameter.cpp](https://github.com/FreeCAD/FreeCAD/blob/main/src/Base/Parameter.cpp).

Good examples of retrieving parameters can be found in:

- Python: [get_param()](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/Draft/draftutils/params.py) in `draftutils/params.py`
- C++: [various methods](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/TechDraw/App/Preferences.cpp) in /Mod/TechDraw/App/Preferences.cpp
