---
title: Code - Logging & Console
description: Send diagnostics and user notifications through the FreeCAD console.
weight: 10
---

FreeCAD provides its own console logging facility via `FreeCAD.Console` (also accessible as `App.Console`). Output in the Report view, terminal and log file depends on the [console observer settings](https://github.com/FreeCAD/FreeCAD/blob/main/src/Base/Console.cpp).

## Logging levels

FreeCAD exposes the following [logging methods](https://github.com/FreeCAD/FreeCAD/blob/main/src/Base/FreeCAD.Console.module.pyi). Include a trailing newline to put each message on its own line.

### `PrintMessage`

General informational output. Shown in the Report view as normal text. Use for routine "something happened" notifications that don't require user action.

```py
import FreeCAD
FreeCAD.Console.PrintMessage("Workbench initialized\n")
```

### `PrintLog`

Debug-level logging. Hidden from the Report view unless the user enables the *Log* category in the view's context menu. Use liberally during development; leave the calls in for production so users can surface them when troubleshooting.

```py
FreeCAD.Console.PrintLog(f"Recomputing with {len(sources)} inputs\n")
```

### `PrintWarning`

Warnings that do not prevent the operation from completing. Use when something unexpected happened but the addon continued anyway.

```py
FreeCAD.Console.PrintWarning("No active document; using default\n")
```

### `PrintError`

Errors. Use for conditions that prevented the requested operation from completing successfully. Note that `PrintError` only prints, it does not raise an exception or halt execution.

```py
FreeCAD.Console.PrintError(f"Failed to parse file {path}: {exc}\n")
```

## User-facing messages {#logging-is-not-user-facing-communication}

**Do not use `PrintMessage` or `PrintError` to communicate important decisions or results to the user.** Many users never open the Report view, and even those who do may have it disabled or hidden during normal work. For notifications, see `PrintUserWarning` and `PrintNotification` in the [console API](https://github.com/FreeCAD/FreeCAD/blob/main/src/Base/FreeCAD.Console.module.pyi).

For user-visible feedback, e.g. "Are you sure?", "File saved", "This operation requires a selected face", etc., your addon can use Qt's dialog classes. `QMessageBox` provides ready-made information / warning / critical / question dialogs, and these *should* be translated.

```py
import FreeCAD
import FreeCADGui
from PySide import QtWidgets

translate = FreeCAD.Qt.translate
QtWidgets.QMessageBox.warning(
    FreeCADGui.getMainWindow(),
    translate("MyAddon", "Selection required"),
    translate("MyAddon", "Please select a face before running this command."),
)
```

(where `translate()` is the translation helper -- see [Translations](translate).)

For non-modal feedback, the main window's status bar is often more appropriate than a modal dialog:

```py
import FreeCADGui
FreeCADGui.getMainWindow().statusBar().showMessage(
    translate("MyAddon", "Recomputing..."), 3000  # milliseconds
)
```
