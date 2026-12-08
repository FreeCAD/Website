---
title: Python stubs
description: Python stubs.
weight: 12
---

Stub files allow an IDE to suggest names for imported classes or methods and a type checker to check their signatures.

## Installation

It is possible to install stubs directly from
[PyPI](https://pypi.org/project/freecad-typings/):

```shell
python -m pip install freecad-typings
```

## Generate stubs for your checkout

Run [`src/Tools/typing/check-stubs.sh`](https://github.com/FreeCAD/FreeCAD/blob/main/src/Tools/typing/check-stubs.sh) from the FreeCAD source root. See the [stub generator instructions](https://github.com/FreeCAD/FreeCAD/blob/main/src/Tools/typing/README.md) for the inputs and generated files.
