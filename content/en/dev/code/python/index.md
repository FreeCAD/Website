---
title: Python Practices
description: Python Practices.
weight: 5
---

## Naming and packaging

Follow the module's naming conventions and preserve existing public names that macros or addons may call. Start with PEP 8 for new internal Python code. New-style addons can place their package under the `freecad` namespace. Core workbenches also expose established top-level modules, such as `Part`, which scripts import directly. [Writing code for FreeCAD](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/writing-code.md) · [PEP 8](https://peps.python.org/pep-0008/) · [Addon layout](/dev/academy/topics/layout)

## Tooling

For Python files in the FreeCAD repository, see the [formatting hook and setup instructions](/dev/code/formatting/#python). Addon repositories can configure their own tooling.

## Typing

Add type hints when they clarify what a public method accepts or returns. FreeCAD publishes stubs for the C++ APIs exposed to Python. Type checking can catch a wrong argument type before you run a workbench in FreeCAD. [Installing or generating FreeCAD stubs](/dev/tech/python-stubs)

## Python versions

Use the Python interfaces available in the FreeCAD versions your code targets. The core build checks the interpreter and development headers in CMake, while a Pixi checkout installs its own selected interpreter. [Python configuration](https://github.com/FreeCAD/FreeCAD/blob/main/cMake/FreeCAD_Helpers/SetupPython.cmake) · [Pixi environment](https://github.com/FreeCAD/FreeCAD/blob/main/pixi.toml) · [Addon compatibility](/dev/academy/guides/compatibility)
