---
title: Preferences
description: How to handle, retrieve and update user preferences.
weight: 10
---

FreeCAD stores user parameters in a hierarchy persisted in `user.cfg`. Workbench settings commonly live under `User parameter:BaseApp/Preferences/Mod`. Shared settings also have groups such as `Preferences/View`. A setting can use a default until the user explicitly saves a value.

Users can change exposed settings through the Preferences dialog. The parameter editor also provides direct access to the hierarchy. When adding a preference, reuse the existing group and key conventions so saved settings keep working. [Preferences dialog implementation](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/Dialogs/DlgPreferencesImp.cpp) · [Parameter editor implementation](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/Dialogs/DlgParameterImp.cpp)

## Connect a preference widget

FreeCAD's preference widgets use `prefPath` to identify a group and `prefEntry` to identify a value. In the Part preferences page, `loadSettings()` calls the widgets' `onRestore()` methods and `saveSettings()` calls `onSave()`. [Widget definitions](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/PrefWidgets.h) · [Part preferences implementation](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/Part/Gui/DlgSettingsGeneral.cpp)

## Read a setting in code

Use the typed getter that matches the stored value and choose a default for an absent key. The Draft `get_param` helper shows how Python workbenches centralize defaults and types. TechDraw's `Preferences` class provides C++ examples. [Draft parameters](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/Draft/draftutils/params.py) · [TechDraw preferences](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/TechDraw/App/Preferences.cpp) · [Parameter implementation](https://github.com/FreeCAD/FreeCAD/blob/main/src/Base/Parameter.cpp)
