---
title: Design introduction
description: Introduction to Design in FreeCAD.
weight: 1
---

This *Design Guide* is intended to present developers/designers a series of [concepts and guidelines](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/gui-and-translations.md#design-the-interaction-before-its-controls) through which they may expand, extend and improve FreeCAD through improved user interactions and general consistency of appearance, structure, and behavior. As such, this should be considered a living document which may change to meet the needs of developers, designers, and users. It can potentially also help those who write documentation use consistent terminology.

This guide is the product of a Design Working Group consisting of community members; ensuring decisions made regarding the User Interface and User Experience are consistent with the needs of people who actually use FreeCAD in both professional and hobbyist environments. This working group is also involved with [review of interface/experience related changes](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/design-proposals.md#involve-the-responsible-working-groups) to FreeCAD to provide input to developers and maintainers regarding the merits and consistency of features which may impact interaction and/or workflows.

*The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as described in [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119.txt).*

## How to use this guide

Newcomers to FreeCAD, and this Design Guide, should familiarize themselves with the [design principles](/dev/design/principles/) and [layout zones](/dev/design/zones/) which were used as the foundation on which these guidelines were built before progressing to more targeted content. See the [accessibility and layout checks](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/gui-and-translations.md#check-accessibility-layout-and-rendering) when testing an interface change.
