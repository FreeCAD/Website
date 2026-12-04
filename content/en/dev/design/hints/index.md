---
title: Input hints
description: Show actions that are available in the current tool state.
weight: 8
---

Input hints appear in the status bar. For example, a circle tool can tell the user which mouse input picks the center and then change the hint when the next click sets the radius.

![Status bar showing inputs and the actions they perform](input-hints-preview.webp)

Each hint contains a translated message and a sequence for each numbered placeholder. Put the input first, then a short lowercase action, as in `%1 pick radius`. Supplying the input separately lets FreeCAD display the appropriate key or mouse symbol and lets translators reorder the placeholders. [InputHint definition and examples](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/InputHint.h) · [Sketcher circle tool](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/Sketcher/Gui/DrawSketchHandlerCircle.h)

Show only actions available at the current step. Keep common actions visible between steps, group related inputs, and put modifiers before mouse inputs and ordinary keys. FEP-0007 gives the full ordering, wording and punctuation guidance. [Input hints in FEP-0007](https://github.com/FreeCAD/FreeCAD-Enhancement-Proposals/blob/master/FEPs/FEP-0007-consistent-language/README.md#4-input-hints-guidelines)
