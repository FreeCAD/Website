---
title: Code - Icons & Resources
description:
weight: 8
---

FreeCAD addons include icon and asset files alongside their code. This page covers how to organize those files and make them visible to FreeCAD at runtime.

## Use SVG

Use SVG for every icon in your addon. SVG is the only format that:

- Scales cleanly to any display density, including HiDPI screens.
- Covers toolbar, menu, and tree-view contexts from a single file, with no need for separate raster sizes.

Avoid bitmap formats (PNG, JPEG, WebP) for icons. They look blurry at non-native resolutions, do not adapt to themes, and need multiple files to cover the contexts SVG handles in one. WebP in particular depends on an optional Qt plugin that is not always present, so it can fail to display on some FreeCAD installations even when other bitmap formats work.

## Where icons go

We recommend placing icons under a resources module `freecad/MyAddon/resources/icons/` in your addon repository, for example:

```
freecad/MyAddon/resources/
├── icons/
│   └── MyGreatLogo.svg
├── screenshots/
│   └── WowLookAtThisThing.png
└── data/
    └── TableOfStuff.csv
```

## Choosing a resource format

Plain SVG files work across the FreeCAD builds your addon supports and are easy to inspect. Ship them with the addon and register their directory as shown below.

If you use Qt resources, register the bundle before loading a form that references a path such as `:/icons/foo.svg`. Generated Python modules import a specific Qt binding. For binary bundles, check that the target Qt runtime supports the resource format and compression used by your build. See [Qt’s resource system](https://doc.qt.io/qt-6/resources.html).

## Registering icons at runtime

Add your addon's icon directory to FreeCAD's icon search path at startup, typically in `init_gui.py`:

```py
import os
import FreeCADGui
FreeCADGui.addIconPath(
    os.path.join(os.path.dirname(__file__), "resources", "icons")
)
```

Once registered, commands and other consumers can refer to icons by bare filename (e.g. `"MyCommand.svg"`), and FreeCAD resolves them against the registered paths. Absolute paths computed from `__file__` also work if you prefer explicit references.

## Common consumers

**Commands.** The `Pixmap` entry in a command's `GetResources()` dictionary takes a filename (resolved against registered icon paths) or an absolute path:

```py
def GetResources(self):
    return {
        "Pixmap":   "MyCommand.svg",
        "MenuText": "My Command",
        "ToolTip":  "Describes what the command does",
    }
```

**Addon Manager.** The `<icon>` tag in your [Manifest](manifest) points at a path relative to `package.xml`. This icon is shown next to your addon in the Addon Manager listing. A common choice is `freecad/MyAddon/resources/icons/Logo.svg`.

**Preferences pages.** If your addon contributes a preferences page, FreeCAD looks for a file named `preferences-<modulename>.svg` (all lowercase) on the icon search path to use as that page's sidebar icon. Place it somewhere on a path you have registered with `addIconPath()`.
