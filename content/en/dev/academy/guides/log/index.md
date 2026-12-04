---
title: Code - Logging & Console
description: Send diagnostics and user notifications through the FreeCAD console.
weight: 10
---

FreeCAD sends messages from `FreeCAD.Console` to registered observers. What appears in the Report view, terminal or log file depends on the observer settings. See the [Python console API](https://github.com/FreeCAD/FreeCAD/blob/main/src/Base/FreeCAD.Console.module.pyi) and its [implementation](https://github.com/FreeCAD/FreeCAD/blob/main/src/Base/Console.cpp).

## Logging levels

These four calls cover common addon diagnostics. Include a trailing newline when each message should occupy its own line.

### `PrintMessage`

General informational output. Shown in the Report view as normal text. Use for routine "something happened" notifications that don't require user action.

```py
import FreeCAD
FreeCAD.Console.PrintMessage("Workbench initialized\n")
```

### `PrintLog`

Debug-level logging. Users can enable log messages in the Report view when troubleshooting.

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

When a user needs to know why a command stopped, choose feedback they can see while working. FreeCAD exposes user-facing console methods including `PrintUserWarning` and `PrintNotification`. The available methods for each release are in the [console API](https://github.com/FreeCAD/FreeCAD/blob/main/src/Base/FreeCAD.Console.module.pyi). For a warning dialog, parent the dialog to the FreeCAD main window and translate its text.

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

See [Translations](translate) for extraction and translation of these strings.

For non-modal feedback, the main window's status bar is often more appropriate than a modal dialog:

```py
import FreeCADGui
FreeCADGui.getMainWindow().statusBar().showMessage(
    translate("MyAddon", "Recomputing..."), 3000  # milliseconds
)
```
