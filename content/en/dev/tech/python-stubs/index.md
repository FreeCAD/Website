---
title: Python stubs
description: Python stubs.
weight: 12
---

Type stubs describe the Python API for editors and type checkers. They provide signatures and completion for objects such as `FreeCAD.Document` without loading FreeCAD into the editor. To execute a script that imports FreeCAD, use a matching FreeCAD runtime.

## Installation

Install the project's published stubs into the Python environment used by your editor or type checker.

```sh
python -m pip install freecad-typings
```

The package versions track the Python API. The package description records which FreeCAD release generated the stubs. Consult the package index when selecting a release or pre-release. [freecad-typings on PyPI](https://pypi.org/project/freecad-typings/) · [Versioning and publication](https://github.com/FreeCAD/FreeCAD/blob/main/src/Tools/typing/README.md)

## Generate stubs for your checkout

For a development checkout, run `src/Tools/typing/check-stubs.sh` from the FreeCAD source root in the configured development environment. The helper generates the public stubs and runs smoke checks. You can point your type checker at `src/Tools/typing/generated/stubs` to work against that checkout.

To fix a signature, edit its maintained input. These include declarations beside the C++ source and overlays for APIs that need them. Regenerate the output and rerun the checks. [Stub inputs and generator](https://github.com/FreeCAD/FreeCAD/blob/main/src/Tools/typing/README.md) · [Check script](https://github.com/FreeCAD/FreeCAD/blob/main/src/Tools/typing/check-stubs.sh) · [Binding declarations](/dev/tech/python-binding)
