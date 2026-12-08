---
title: Python Practices
description: Python Practices.
weight: 5
---

## Naming conventions - PEP8

Using well known conventions makes it easier for other developers to understand your code and maintain it in the future.

* [PEP 8 – Style Guide for Python Code](https://peps.python.org/pep-0008/)

## Namespacing

Use proper namespacing to avoid conflicts with existing packages. New-style addons can put their modules under the `freecad` namespace. [Addon layout](/dev/academy/topics/layout/)

- [Python Modules Documentation](https://docs.python.org/3/tutorial/modules.html#packages)
- [Python Packaging Namespace Packages Guide](https://packaging.python.org/en/latest/guides/packaging-namespace-packages/)

## Tooling

[Formatting FreeCAD Python code](/dev/code/formatting/#python)

## Typing

Type hints make the code safer and easier to maintain and refactor.

- [typing cheat sheet](https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html)
- [Python stubs for FreeCAD](/dev/tech/python-stubs/)

## Python versions

[Python configuration](https://github.com/FreeCAD/FreeCAD/blob/main/cMake/FreeCAD_Helpers/SetupPython.cmake) · [Pixi environment](https://github.com/FreeCAD/FreeCAD/blob/main/pixi.toml) · [Addon compatibility](/dev/academy/guides/compatibility/)
