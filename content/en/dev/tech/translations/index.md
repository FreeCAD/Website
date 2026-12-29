---
title: Code for Translation
description: How to write code with strings that should be translated.
weight: 7
---

In most cases, any user-visible text in FreeCAD should be made translatable. Exceptions to this general rule are:
1. Text that only appears as log-level messages in the Report View
2. Internal names used to register Python commands.

[GUI and translation guidelines](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/gui-and-translations.md)

## Basic Usage

### UI Files

When you add a string to a *.ui file, by default it is set to be translated. For most UI strings this is the appropriate choice. If you need to indicate that a string should *not* be translated, you can either disable translation in Designer via the checkbox that controls the "translatable" property, or you can add `notr="true"` as an XML attribute on the string element in the raw text of the UI file, e.g.
```xml
<string notr="true">FreeCAD</string> <!-- No need to translate the word "FreeCAD" -->
```

If the string is ambiguous when displayed by itself to translators, please add "disambiguation" to the element. In Qt Designer:
* Select a widget with the text property.
* If the "Disambiguation" field is not visible, click the "Option" arrow next to the "Text" property in the Property Editor.
* Enter your explanatory remarks in the "disambiguation" field.

### C++

All classes derived from `QObject` have access to the `tr()` method from that class, which is the simplest way of ensuring a string gets translated:
```cpp
QPushButton myButton(tr("Do great things"));
```
Note that the argument to `tr()` is a *string literal* -- it cannot be a variable, or a formatted string, etc. If you would like to provide translators with additional information about the string, you can add a comment on the immediately preceding line beginning with a `//:`, e.g.
```
//: Runs the function
QPushButton myButton(tr("Execute"));
```

If you need to do string replacements, provide translators with the whole string, and and use the `QString::arg` method to fill in the placeholders:
```
label.setText(tr("%1 of %2 files copied. Copying: %3")
                  .arg(done)
                  .arg(total)
                  .arg(currentFile));
```

[Qt translation functions](https://doc.qt.io/qt-6/i18n-source-translation.html)

### Python

In your Python code, import FreeCAD and use `translate`:

```python
import FreeCAD

translate = FreeCAD.Qt.translate
```

It then gets used similarly to `tr()` in C++, but with a manually-specified "context":

```python
print(translate("MyMod", "This will get translated"))
```

[FreeCAD.Qt API](https://github.com/FreeCAD/FreeCAD/blob/main/src/Base/FreeCAD.Qt.module.pyi)

## Advanced Translation

The NOOP-versions of the Qt translation functions extract the string for translation purposes, but *do not* replace the string in place with its translated equivalent. A later call to `tr()` or `translate()` is always required in these cases.

For strings in a Python command’s `GetResources`, use the registered command name as the translation context. [Draft Line command](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/Draft/draftguitools/gui_lines.py) · [C++ command implementation](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/Command.cpp)

## Translating plurals

Pass the count to Qt and use `%n` in the source string so the translator can supply the plural forms required by the language. For example, `tr("%n edge(s) selected", nullptr, count)` selects the appropriate available form. [Qt plural handling](https://doc.qt.io/qt-6/i18n-plural-rules.html)

## Testing your strings

The translation process has several steps, each of which you can examine during the development process.

### String extraction

To determine whether your strings are being correctly extracted, you can directly run the `lupdate` command on the file you are working on, using a dummy TS output file. `lupdate` is included in your Qt installation.

```bash
lupdate MySourceCodeFile.cpp -ts test.ts
```

Examine `test.ts` to ensure your string appears with the expected context.

For a workbench-wide check, use the [extraction script](https://github.com/FreeCAD/FreeCAD/blob/main/src/Tools/updatets.py).

### String replacement

Use a copy of a catalog for a language you can test. Enter a translation, remove its `unfinished` marker and compile it with `lrelease`. Preserve the module and locale name used by that catalog (for example, `PartDesign_es-ES.qm`). Put the QM file in the `translations` subdirectory of FreeCAD's user application data directory. Find the directory from the Python console with `FreeCAD.getUserAppDataDir()`. Select the language and exercise the affected command. Remove the local override when finished. [Part Design catalogs](https://github.com/FreeCAD/FreeCAD/tree/main/src/Mod/PartDesign/Gui/Resources/translations) · [Translation search paths](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/Language/Translator.cpp)

## Manually Synchronizing Translations with CrowdIn

In most cases the GitHub-Actions based workflow for synchronizing translations is used, and no manual intervention is required. [Push Crowdin Translations](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/push_crowdin_translations.yml) · [Fetch Crowdin Translations](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/fetch_crowdin_translations.yml) · [Crowdin synchronization tool](https://github.com/FreeCAD/FreeCAD/blob/main/src/Tools/updatecrowdin.py)
