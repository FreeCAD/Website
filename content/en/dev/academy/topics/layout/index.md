---
title: Addon layout
description: How to structure an Addon directory.
weight: 4
---

There are two common ways to lay out a FreeCAD addon: a **Modern**, namespaced structure used by the current addon templates, and a **Legacy** structure that keeps Python files at the top level with `Init.py` and `InitGui.py`.

New addons should use the Modern layout -- this is what the [Addon-Template](https://github.com/FreeCAD/Addon-Template) produces if it is used to create the addon from scratch (the recommended workflow). It places the addon's code in its own namespace rather than in FreeCAD's global namespace, and it opens up the possibility of using standard Python packaging tools (such as `pip` and `uv`) for installing the addon and managing its development dependencies.

The two layouts at a glance:

```
Modern (recommended)          Legacy
MyAddon/                      MyAddon/
├─ package.xml                ├─ package.xml
└─ freecad/                   ├─ Init.py
   └─ MyAddon/                └─ InitGui.py
      ├─ __init__.py
      └─ init_gui.py
```

The remaining sections detail each side.

## Modern

In the Modern layout, all of the addon's Python code lives under a `freecad/<ModName>/` subdirectory, a namespace package under the shared `freecad` import namespace. The top of the repository contains only metadata, documentation, resources, and packaging files; no Python source sits at the top level.

A typical Modern addon looks like this:

```
MyAddon/
├─ freecad/
│  └─ MyAddon/
│     ├─ __init__.py
│     ├─ init_gui.py
│     ├─ commands.py
│     └─ resources/
│        ├─ icons/
│        │  └─ Logo.svg
│        ├─ media/
│        ├─ data/
│        └─ translations/
├─ Documentation/
├─ LICENSE-Code
├─ LICENSE-Assets
├─ README.md
├─ package.xml
└─ pyproject.toml
```

### Code

- `freecad/MyAddon/__init__.py` initializes the package when it is imported. FreeCAD also imports the optional `freecad/MyAddon/init.py` during application startup. Register application-only features there so headless sessions can use them. See the [FreeCAD module loader](https://github.com/FreeCAD/FreeCAD/blob/main/src/App/FreeCADInit.py).
- `freecad/MyAddon/init_gui.py` is the optional GUI entry point. Register workbenches and other GUI integrations there. See the [GUI module loader](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/FreeCADGuiInit.py).

Additional Python modules for the addon's tools and commands also live inside `freecad/MyAddon/`.

### Metadata & packaging

- `package.xml`: the [addon manifest](manifest) read by the Addon Manager.
- `pyproject.toml`: standard Python project metadata; consumed by `pip`, `uv`, or any PEP 517-compatible tool, typically to install development dependencies such as `freecad-stubs` and `pyside6`.
- `CHANGELOG.md`, `README.md`, and license files. It is conventional to split licenses by what they cover, e.g. `LICENSE-Code` and `LICENSE-Assets` (see [Licensing](license)).

## Legacy

The legacy layout predates the namespaced packaging and is still supported for legacy addons. New Addons should use the Modern layout to ensure their commands do not pollute the global namespace.

The startup scripts go at the top level of the addon folder in the user `Mod` directory:

```
MyWorkbench/
├─ Init.py
├─ InitGui.py
└─ package.xml
```

Of course any real workbench will likely have many more files, subdirectories, resources, etc., but none of that is dictated by FreeCAD. Any additional Python files sit alongside `Init.py` and `InitGui.py` at the top level of the addon folder.

- [`Init.py`](https://github.com/FreeCAD/FreeCAD/blob/main/src/App/FreeCADInit.py): executed even when FreeCAD is running in console mode; typically used for file importers, exporters, and other non-GUI setup.
- [`InitGui.py`](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/FreeCADGuiInit.py): executed only when FreeCAD starts in GUI mode; registers the Workbench class with FreeCAD's UI.

## Related

- [Addon Manifest](manifest): the `package.xml` file read by the Addon Manager.
