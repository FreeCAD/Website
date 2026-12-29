---
title: Types of Addon
description: All the different types of FreeCAD Addons.
weight: 1
---

FreeCAD supports many different types of Addon. Where a type has substantive details of its own, this page links to a dedicated detail page. On this page the "type" corresponds to the [XML tags available in the Manifest file](https://github.com/FreeCAD/FreeCAD/blob/main/src/App/Metadata.cpp). For example, there is no "theme" XML tag, but a theme is a specific type of Preference Pack.

## Workbench addon

Adds a set of related tools centered on a particular topic (architecture, sheet metal, boat design, etc.). A Workbench generally has its own toolbars and menus when activated, and is added to the Workbenches menu in FreeCAD. This is the most complex and sophisticated Addon type, and one of the original addon types. In many cases older addons are labeled "workbenches" even if they do not actually implement a FreeCAD Workbench in the technical sense of a class that derives from `Workbench`.

## Macro

Conceptually, a macro is a short Python snippet in a `.FCMacro` file that adds a one-off tool or automates a specific task. Nothing in FreeCAD or the Addon Manager enforces this definition, and in reality the line between a "macro" and a "workbench" is blurry, with some macros consisting of multiple files and complex UI elements.

The Addon Manager [copies the `.FCMacro` files it finds](https://github.com/FreeCAD/AddonManager/blob/main/addonmanager_installer.py) into your User Macros directory so they appear in the Macros dialog when it is launched. Packages containing preference packs are exempt so their setup macros stay private. Note that there are multiple ways of distributing a Macro: as a standalone Addon is one option (the one that gives the author the most control over it), but macros can also be submitted to the [FreeCAD Macros](https://github.com/FreeCAD/FreeCAD-Macros) repository. This is particularly useful for small single-file macro projects that don't need or want the extended infrastructure of a full Addon.

## Preference pack

A distributable bundle of FreeCAD user preferences that other users can apply in one click. Themes and stylesheets are distributed as a specialized kind of preference pack; see [Themes](themes) for the full pattern.

## Bundle

An addon that serves only to install other Addons (and their dependencies). No direct content on its own.

## Machine

A definition of a physical CNC machine, used by the CAM workbench for multi-axis operations and machine-based postprocessing. A Machine addon ships one or more `.fcm` files: JSON documents describing the machine's kinematics and axis configuration, its working envelope, the recommended postprocessor, and any G-code customization options. The `<machine>` content item in `package.xml` points at a subdirectory where the `.fcm` files live, and CAM discovers them when it loads available machine definitions. The canonical example is the community-curated [FreeCAD/Machines](https://github.com/FreeCAD/Machines) repository. See [Machines](machines) for the full pattern.

## CAM postprocessor

A CAM postprocessor converts toolpaths into output for a particular controller. In a build that supports addon postprocessor discovery, declare `<Postprocessor>` under `<content>` with a `<subdirectory>` pointing to the folder containing the postprocessor scripts. Use the capital P shown here. CAM checks this exact name when constructing its search path. See [CAM’s postprocessor path discovery](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/CAM/Path/Preferences.py).

## Other

The Addon content system is open-ended: addons with the `other` type are simply unzipped into the User App Data Mod directory, but the Addon Manager takes no further action with them. This is also true of any unrecognized content item type, allowing the Addon Manager to be forwards-compatible with future types that have not been codified at the time of its creation.
