---
title: Design introduction
description: Plan and review interface changes across FreeCAD workbenches.
weight: 1
---

FreeCAD workbenches share menus, toolbars, document views and task panels. Start with the [interaction design guidelines](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/gui-and-translations.md#design-the-interaction-before-its-controls) when adding or changing a command.

## How to use this guide

Use the [design principles](/dev/design/principles) to review an interaction, the [interface elements](/dev/design/elements) and [zones](/dev/design/zones) to place controls, and the [naming guide](/dev/design/naming) to write text. FEP-0007 defines the English text conventions for FreeCAD's GUI. [Consistent language across FreeCAD](https://github.com/FreeCAD/FreeCAD-Enhancement-Proposals/blob/master/FEPs/FEP-0007-consistent-language/README.md)

## Accessibility and layout

The [zones illustration](/dev/design/zones) shows one layout at 1920 × 1080. When testing your own layout, use the repository’s [accessibility and rendering checks](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/gui-and-translations.md#check-accessibility-layout-and-rendering).

## Reviewing an interface change

For a GUI change, consult the [working-group review guidance](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/design-proposals.md#involve-the-responsible-working-groups) and include the before-and-after evidence requested by the [pull request template](https://github.com/FreeCAD/FreeCAD/blob/main/.github/pull_request_template.md).