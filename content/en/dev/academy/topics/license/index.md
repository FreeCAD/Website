---
title: Licensing
description: All about licensing Addons.
weight: 7
---

Which license(s) to choose for your Addon is a complicated, and personal, decision. It depends on many factors, including whether you would like core FreeCAD to ever include content from your Addon, how much you are concerned about commercial re-use, etc. This document does not, and cannot, serve as legal advice: it is meant to provide practical guidance to Addon authors, but only from the standpoint of the practical points of Addon distribution and re-use.

## Basic recommendation

FreeCAD uses `LGPL-2.1-or-later` for much of its source. If you intend to contribute addon code upstream, check the project license and the headers of the files you plan to modify. See [FreeCAD’s license](https://github.com/FreeCAD/FreeCAD/blob/main/LICENSE) and the [GNU LGPL 2.1 text](https://www.gnu.org/licenses/old-licenses/lgpl-2.1.html).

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

Include the applicable license texts and notices with your addon and point to them from the manifest. Check each license for its distribution requirements.

## Common license pitfalls in the FreeCAD Addon Manager

Use the SPDX identifier from the license that covers the file. The Addon Manager recognizes some older spellings for display. It cannot infer the author’s licensing intent. See the [license reader](https://github.com/FreeCAD/AddonManager/blob/main/addonmanager_licenses.py) and the [SPDX license list](https://spdx.org/licenses/).
