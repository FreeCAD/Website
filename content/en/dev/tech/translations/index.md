---
title: Code for Translation
description: How to write code with strings that should be translated.
weight: 7
---

The [GUI contributor guidelines](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/gui-and-translations.md#marking-text-is-not-translating-it) explain when to mark a string and when to translate it. The examples below show how to do both in FreeCAD and verify what reaches the translation catalog.

## Basic usage

### UI files

Text in a Qt Designer `.ui` form is translatable by default. Set `notr="true"` on a proper name or other literal that must remain unchanged. When a short label is ambiguous, add a disambiguation or translator comment in Designer.

```xml
<string comment="a geometric taper" extracomment="Label for the angle input">Draft angle</string>
```

### C++

Use `tr()` with a literal in a class with a translation context. Keep the placeholder inside the translatable string and insert the value afterwards.

```cpp
label->setText(tr("Edge %1 of %2").arg(currentEdge).arg(edgeCount));
```

Use a `//:` comment immediately before the call to give translators more information. [Qt translation functions](https://doc.qt.io/qt-6/i18n-source-translation.html)

### Python

The `FreeCAD.Qt.translate` function looks up a string at runtime. Use a call name and literal arguments that Qt's extraction tool recognizes. Substitute values after translation. Named fields also let translators change their order. [FreeCAD.Qt API](https://github.com/FreeCAD/FreeCAD/blob/main/src/Base/FreeCAD.Qt.module.pyi)

```python
import FreeCAD

translate = FreeCAD.Qt.translate

message = translate("MyWorkbench", "Edge {edge} of {total}").format(
    edge=current_edge, total=edge_count
)
```

### Working with translators

A change to the source wording or context can invalidate an existing translation. Keep the context stable when the meaning stays the same and coordinate late string changes with the release manager. For a translation error, contact the language team on Crowdin. For missing or incorrectly extracted source text, use the project translation issue instructions. [FreeCAD on Crowdin](https://crowdin.com/project/freecad) · [Translation issue instructions](https://github.com/FreeCAD/FreeCAD-translations) · [Release process](/dev/tech/release)

## Advanced translation

### Context

Qt uses the context, source string and optional disambiguation to look up a translation. The word *Draft* can refer to a workbench or a taper. Give translators enough information to distinguish those meanings. Use a command ID or another stable identifier when storing a selection in code. Translate the label when constructing or refreshing the UI.

### Mark text for later lookup

Use `QT_TRANSLATE_NOOP` when a table or command stores a source string and translates it later. The marker lets `lupdate` extract it. At display time, use the same context for the lookup. Built-in C++ commands typically mark menu and tooltip text in their constructor and let the command framework translate the action. [Command implementation](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/Command.cpp) · [Part Design commands](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/Gui/Command.cpp)

#### Python commands

For strings in a Python command's `GetResources`, use the registered command name as the translation context. This excerpt uses the same name at registration and extraction. The Draft Line implementation shows a complete command, including its icon and activation behavior. [Draft Line command](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/Draft/draftguitools/gui_lines.py)

```python
from PySide.QtCore import QT_TRANSLATE_NOOP
import FreeCADGui as Gui

class InspectEdge:
    def GetResources(self):
        return {
            "MenuText": QT_TRANSLATE_NOOP("Example_InspectEdge", "Inspect Edge"),
            "ToolTip": QT_TRANSLATE_NOOP("Example_InspectEdge", "Shows the selected edge"),
        }

    # Implement Activated() for the command's action.

Gui.addCommand("Example_InspectEdge", InspectEdge())
```

### Translating plurals

Pass the count to Qt and use `%n` in the source string so the translator can supply the plural forms required by the language. For example, `tr("%n edge(s) selected", nullptr, count)` selects the appropriate available form. [Qt plural handling](https://doc.qt.io/qt-6/i18n-plural-rules.html)

## Testing your strings

### String extraction

Use `lupdate` from the Qt tools for the branch. For a quick C++ check, run the following on a source file, then inspect the context, source string, comment and placeholders in the temporary catalog.

```sh
lupdate MyCommand.cpp -ts test.ts
```

For a workbench-wide check, follow the repository's extraction script, which also handles Python sources. [Extraction script](https://github.com/FreeCAD/FreeCAD/blob/main/src/Tools/updatets.py) · [Tool versions used for Crowdin](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/push_crowdin_translations.yml)

### String replacement

Use a copy of a catalog for a language you can test. Enter a translation, remove its `unfinished` marker and compile it with `lrelease`. Preserve the module and locale name used by that catalog (for example, `PartDesign_es-ES.qm`). Put the QM file in the `translations` subdirectory of FreeCAD's user application data directory. Find the directory from the Python console with `FreeCAD.getUserAppDataDir()`. Select the language and exercise the affected command. Remove the local override when finished. [Part Design catalogs](https://github.com/FreeCAD/FreeCAD/tree/main/src/Mod/PartDesign/Gui/Resources/translations) · [Translation search paths](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/Language/Translator.cpp)

## Synchronizing with Crowdin {#manually-synchronizing-translations-with-crowdin}

The **Push Crowdin Translations** workflow gathers source strings and uploads them. **Fetch Crowdin Translations** requests a translation build, downloads and installs the catalogs, then opens a pull request against its configured branch. Check `TRANSLATION_REF`, the schedule and the commands in both workflow files when coordinating a release or a manual run. [Push workflow](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/push_crowdin_translations.yml) · [Fetch workflow](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/fetch_crowdin_translations.yml) · [Crowdin synchronization tool](https://github.com/FreeCAD/FreeCAD/blob/main/src/Tools/updatecrowdin.py)
