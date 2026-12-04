---
title: Documentation writing
description: Where to document a FreeCAD command, an API, or a contributor workflow.
weight: 8
icon: notebook
---

## Document a command or write a tutorial

Find the workbench or command in the [FreeCAD user manual](/manual/) and try the steps in the FreeCAD version you are documenting. The manual is edited on the wiki. To get editing access, follow the [account request instructions on the FreeCAD forum](https://forum.freecad.org/viewtopic.php?t=6830).

For a new command page, use the manual's **GuiCommand model** as a template. Use the command name shown in FreeCAD, describe what the user must select, and say what they should see after running it. Edit the English page first. Keep existing translation markers with their passages so translators can find the changes. [Translating the user manual](/dev/localization/#user-documentation)

## Document an API

Find the class or function in the [FreeCAD source tree](https://github.com/FreeCAD/FreeCAD/tree/main/src). Update its documentation alongside the implementation and check examples against the branch you are describing. For C++ APIs, the [published source reference](/api/) is generated with Doxygen. Its [build configuration and documentation sources](https://github.com/FreeCAD/FreeCAD/tree/main/src/Doc) live in the application repository.

## Edit this handbook

The English handbook pages and their examples live in [the Website repository](https://github.com/FreeCAD/Website/tree/main/content/en/dev). Edit the relevant page, preview the result with Hugo, and submit a website pull request. When a requirement varies by FreeCAD release, link the file that defines it and tell readers which branch or tag to select. See the [website setup and preview instructions](/dev/web/start/#building).
