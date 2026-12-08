---
title: Licensing
description: All about licensing Addons.
weight: 7
---

Which license(s) to choose for your Addon is a complicated, and personal, decision. It depends on many factors, including whether you would like core FreeCAD to ever include content from your Addon, how much you are concerned about commercial re-use, etc. This document does not, and cannot, serve as legal advice: it is meant to provide practical guidance to Addon authors, but only from the standpoint of the practical points of Addon distribution and re-use.

## Basic recommendation

If you have no other preferences, the majority of code in the FreeCAD project is licensed [`LGPL-2.1-or-later`](https://github.com/FreeCAD/FreeCAD/blob/main/LICENSE). Using the `LGPL-2.1-or-later` license would make it easy to incorporate your code into FreeCAD's core if that was a desirable outcome at some future time.

## Non-code contributions

Assets can have their own license. For example, CC BY-SA 4.0 covers attribution and sharing adaptations under the same terms. See the [Creative Commons license](https://creativecommons.org/licenses/by-sa/4.0/).

## Separate licenses for code and assets

Because code and assets are often licensed differently (e.g. LGPL code alongside CC-BY-SA assets), it's common to ship two license files in the addon repository: `LICENSE-Code` and `LICENSE-Assets`, as the [Addon-Template](https://github.com/FreeCAD/Addon-Template) does. Declare both with separate `<license>` tags in the [Manifest](manifest), each with a `file` attribute pointing to the correct file.

## SPDX headers in source files

In addition to the addon-wide license declaration in the manifest, it's common practice in the FreeCAD ecosystem to add an SPDX identifier to the top of each source file so the license of an individual file is unambiguous when it's viewed in isolation. For example:

```py
# SPDX-License-Identifier: LGPL-2.1-or-later
```

The [Addon-Template](https://github.com/FreeCAD/Addon-Template) uses this convention for every file it ships.

## Alternative licenses

There are *many* licenses in the world, each designed to fit a particular use-case. A good place to start if the recommendations above don't fit your situation is [choosealicense.com](https://choosealicense.com/), which walks through the common open-source licenses and their trade-offs. For an exhaustive list of standardized identifiers, see the [SPDX license list](https://spdx.org/licenses/).

## Including the license file

You should almost always include a `LICENSE` file (or `LICENSE-Code` and `LICENSE-Assets` per the section above) in your repository and reference it from your [Manifest](manifest)'s `<license>` entry via the `file` attribute. Check the distribution requirements of the license you choose.

## Common license pitfalls in the FreeCAD Addon Manager

Due to the long history of FreeCAD addons, many of which pre-date the SPDX standard, the Addon Manager attempts to [normalize](https://github.com/FreeCAD/AddonManager/blob/main/addonmanager_licenses.py) license strings that don't follow that standard. Use the identifier from the [SPDX license list](https://spdx.org/licenses/) that matches the license on the file.
