---
title: Code - Translations (i18n)
description:
weight: 9
---

*Adapted from the FreeCAD wiki contributors' [Translating an external workbench](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Translating_an_external_workbench.md) for the modern addon layout.*

Use a consistent, case-sensitive translation context for your addon. The command and property examples below show where FreeCAD expects particular contexts.

## What to translate, and what not to

Translate visible text such as menu items, status messages, property descriptions and object labels. Keep the identifiers used by scripts or saved documents stable, including internal command IDs and property names. For user notifications and developer diagnostics, see [Logging & console](log).

## Marking strings in code

### `translate()` vs `QT_TRANSLATE_NOOP`

Use `translate()` for text displayed immediately. Use `QT_TRANSLATE_NOOP` when FreeCAD will translate a string later, as it does for a command’s menu text and tooltip. The context at lookup must match the context used for extraction. See the [FreeCAD translation guidelines](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/gui-and-translations.md#marking-text-is-not-translating-it).

### In every Python file

Use the standard Python alias so Qt’s extraction tool recognizes the call:

```py
import FreeCAD
translate = FreeCAD.Qt.translate
```

Pass literal context and source text when marking new strings for extraction:

```py
dialog.setText(translate("MyAddon", "My text"))
```

If you use `.ui` files from Qt Designer, nothing special needs to be done. Qt's tooling extracts strings from `.ui` files automatically.


### In `init_gui.py`

Import `QT_TRANSLATE_NOOP` near the top:

```py
from PySide.QtCore import QT_TRANSLATE_NOOP
```

Use `"Workbench"` as the context for menu and toolbar names:

```py
self.appendMenu(QT_TRANSLATE_NOOP("Workbench", "My menu"), [...])
self.appendToolbar(QT_TRANSLATE_NOOP("Workbench", "My toolbar"), [...])
```

Register your translations directory so FreeCAD can find the compiled `.qm` files. In a Modern (namespaced) addon, `init_gui.py` lives under `freecad/<ModName>/` and has a valid `__file__`:

```py
import os
import FreeCADGui
FreeCADGui.addLanguagePath(
    os.path.join(os.path.dirname(__file__), "resources", "translations")
)
FreeCADGui.updateLocale()
```


### Inside each FreeCAD command class

Import `QT_TRANSLATE_NOOP` and wrap the command's `MenuText` and `ToolTip` with it. Use the command's registered name as the context:

```py
from PySide.QtCore import QT_TRANSLATE_NOOP

class My_Command_Class:
    def GetResources(self):
        return {
            'Pixmap':   "path/to/icon.svg",
            'MenuText': QT_TRANSLATE_NOOP("CommandName", "My Command"),
            'ToolTip':  QT_TRANSLATE_NOOP("CommandName", "Describes what the command does"),
            'Accel':    "Shift+A",
        }
```

where `"CommandName"` is the name of the command, defined by:

```py
FreeCADGui.addCommand('CommandName', My_Command_Class())
```

FreeCAD looks up the command text when it displays the command. To check that the catalog contains the expected context and strings, see [Checking extracted strings](#technical-details).

### Object property descriptions

Don't translate property names. Wrap the description with `QT_TRANSLATE_NOOP`, using the special context `"App::Property"`:

```py
obj.addProperty(
    "App::PropertyBool",
    "MyProperty",
    "PropertyGroup",
    QT_TRANSLATE_NOOP("App::Property", "This is what My Property does"),
)
```

Use `"App::Property"` as the context rather than your own addon name; it's the convention FreeCAD relies on for property descriptions.


### Object names vs labels

When creating new objects, do not translate the object's `Name`. Translate the `Label` instead. A `Name` is unique and stays the same throughout the object's life; a `Label` is user-visible and can be changed by the user as desired.

## Directory layout and file naming

Conventional directory layouts:

- **Modern** (Addon-Template, SheetMetal, most current addons): `Resources/translations/` at the repository root.
- **Cookiecutter**: `freecad/<ModName>/resources/translations/`.

Either works. Pick one and make sure your `addLanguagePath` call in `init_gui.py` points to it.

Within that directory, name files `<AddonName>_<locale>.ts` (and correspondingly `<AddonName>_<locale>.qm`), e.g. `SheetMetal_de.ts`, `SheetMetal_pt-BR.ts`. The locale-agnostic template, what `lupdate` populates before per-language translations exist, is `<AddonName>.ts`.

Ship *both* `.ts` and `.qm` files in the repository. `.qm` files are what FreeCAD loads at runtime; the `.ts` files let translators rebase without re-extracting from source.

## Generating the `.ts` files

### Recommended tooling

The Academy ships two wrapper scripts that you can drop into your addon's `Resources/translations/` folder. They serve different use cases, so which one (or both) to adopt depends on your situation.

#### Python: full Crowdin release cycle

[**`run_translation_cycle.py`**](run_translation_cycle.py) runs an end-to-end cycle in a single invocation: downloads the latest translations from Crowdin, compiles the `.qm` files, re-extracts source strings via `lupdate`, and uploads the updated master `.ts` back to Crowdin. Uses only the Python standard library plus the Qt6 `lupdate` / `lrelease` tools on `PATH`, so it's cross-platform (Linux, macOS, and Windows).

This script is derived from [FreeCAD Telemetry's `run_translation_cycle.py`](https://github.com/FreeCAD/FreeCAD-Telemetry/blob/main/Resources/translations/run_translation_cycle.py), which is itself descended from FreeCAD core's `updatecrowdin.py`.

Edit a handful of constants at the top for your addon:

```py
CROWDIN_PROJECT_NAME = "YourAddon"
CROWDIN_FILE_NAME = f"{CROWDIN_PROJECT_NAME}.ts"
MIN_TRANSLATION_THRESHOLD = 0.5
```

Requires a Crowdin API token with write access to the `freecad-addons` project, supplied via the `CROWDIN_API_TOKEN` environment variable or a `~/.crowdin-freecad-token` file. Typically reserved for addon maintainers.

#### Shell: partial workflows, day-to-day iteration

[**`update_translation.sh`**](update_translation.sh) is a bash script with sub-commands for partial workflows, useful for iterating on a single locale locally, or for contributors who don't have Crowdin write access. Maintained by the [SheetMetal workbench](https://github.com/shaise/FreeCAD_SheetMetal/tree/master/Resources/translations) and vendored here (change the `WB="YourAddon"` variable at the top of the script).

Flags:

- `-u <locale>`: create or update a single locale's `.ts`.
- `-U`: update *all* `.ts` files from source.
- `-r <locale>`: compile a single locale's `.qm`.
- `-R`: compile all `.qm` files.
- `-N`: normalize Crowdin's locale-name quirks.

No API token needed; uploads and downloads happen via Crowdin's web UI. [SheetMetal's translations README](https://github.com/shaise/FreeCAD_SheetMetal/blob/master/Resources/translations/README.md) documents the translator and maintainer workflows in detail.

#### Which to use

- **Maintainer with Crowdin write access:** the Python script, for a one-command full release cycle.
- **Non-maintainer contributor, or local-only iteration:** the shell script.
- **Addon not yet on Crowdin:** the shell script. The Python one is Crowdin-specific.
- **Windows host without WSL or Git Bash:** the Python script. The shell script needs a Unix-like shell.

### Manual Qt6 invocation

Use Qt Linguist’s extraction and compilation tools from the Qt installation you build against. From the addon root, pass the source directory so the extractor visits nested Python modules and Designer forms. Create the output directory first.

```shell
lupdate -extensions py,ui freecad -ts translations/MyModule.ts
lrelease translations/MyModule.ts -qm translations/MyModule.qm
```

Qt for Python also supplies `pyside6-lupdate` and `pyside6-lrelease`. Executable names and installation paths vary by distribution. See [Qt for Python’s extraction tool](https://doc.qt.io/qtforpython-6/tools/pyside-lupdate.html) and the [Qt Linguist manual](https://doc.qt.io/qt-6/linguist-manager.html).

## Translation workflow

### Using Crowdin (preferred)

FreeCAD hosts a dedicated Crowdin project for addons: [**freecad-addons**](https://crowdin.com/project/freecad-addons), a separate project from the core [freecad](https://crowdin.com/project/freecad) Crowdin. To add your addon:

1. Coordinate with the FreeCAD i18n team via the [FreeCAD forum](https://forum.freecad.org/) or the addons repository.
2. Once your addon is listed on Crowdin, upload your `<AddonName>.ts` template.
3. Translators contribute there without touching your codebase.
4. Pull completed translations back into `Resources/translations/` as part of your release cycle.

Many addons (SheetMetal included) have moved to Crowdin-only and no longer accept pull requests against `.ts` files, since those would be overwritten by the next Crowdin sync.

### Using your own account

You can also host translations yourself on [Crowdin](https://crowdin.com/) or [Transifex](https://www.transifex.com/). Some platforms integrate with GitHub for automated upload and download. If you go that route you cannot share the FreeCAD Crowdin project; you need your own account.

## Merging and compiling translations

Once your `.ts` files have been translated (via Crowdin or locally), place all the `<AddonName>_<locale>.ts` files, together with your base `<AddonName>.ts` template, in the translations folder.

Run `lrelease` on each locale file to produce the `.qm` binary FreeCAD loads at runtime:

```shell
lrelease "translations/MyModule_de.ts"
lrelease "translations/MyModule_fr.ts"
lrelease "translations/MyModule_pt-BR.ts"
```

Or in a loop:

```shell
for f in translations/*_*.ts; do
    lrelease "$f"
done
```

You should get one `.qm` file for each translated `.ts` file. The wrapper script above collapses this into `./update_translation.sh -R`.

Note that certain parts of your workbench cannot be translated on-the-fly if the user switches languages; they will need to restart FreeCAD for the new language to take effect.

## Testing translations

1. Switch FreeCAD to a language you have translated (for example, German).
2. Ensure your addon calls `FreeCADGui.addLanguagePath("/path/to/translations")` during startup.
3. Test by evaluating a known translated string, for example:
    ```py
    FreeCAD.Qt.translate("your context", "some string")
    ```

If you get the expected translation back, the basic setup is working. If not, verify that both the *context* and the *string* you're testing actually exist in the `.ts` / `.qm` file; a typo in either will silently return the English original.

## Checking extracted strings {#technical-details}

To check one addon file, extract its strings into a temporary catalog and inspect the contexts and source text:

```shell
lupdate myfile.py -ts outfile.ts
```

The file `outfile.ts` will contain the set of strings that would be uploaded for translation.

## Further reading

- [SheetMetal translation README](https://github.com/shaise/FreeCAD_SheetMetal/blob/master/Resources/translations/README.md): the reference implementation for the script-based workflow.
- [Localization and translations](/dev/localization/) explains how to contribute translations to FreeCAD itself.
- Why and how to translate `openCommand()` functions: [forum thread](https://forum.freecad.org/viewtopic.php?f=10&t=55869).
- [Translating external workbenches](https://forum.freecad.org/viewtopic.php?f=10&t=36413): forum discussion.
