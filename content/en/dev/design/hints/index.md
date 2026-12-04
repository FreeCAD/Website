---
title: Input Hints
description: Input Hints Guidelines.
weight: 8
---

Input hints show the available actions in the status bar.

![Input Hints Preview](input-hints-preview.webp)

Technically the hint consists of the displayed message with placeholders (`%1`, `%2`, ...)
corresponding to each key sequence, and key sequences. One hint can contain one sequence (`[M]
change mode`) or multiple ones (`[U]/[J] increase / decrease number of sides`). Each sequence can
consist of one or more keys (for example `[shift][M]`). Placeholders can be placed anywhere in the
hint message, however hints should follow `[key] action` convention. Available keys are defined
in the [`Gui::InputHint::UserInput` enum](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/InputHint.h).

Messages for hints should follow the [input hints guidelines in FEP-0007](https://github.com/FreeCAD/FreeCAD-Enhancement-Proposals/blob/master/FEPs/FEP-0007-consistent-language/README.md#4-input-hints-guidelines). See the [Sketcher circle tool](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/Sketcher/Gui/DrawSketchHandlerCircle.h) for an example.
