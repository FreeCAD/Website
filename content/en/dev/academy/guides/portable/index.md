---
title: Publish - Portable
description: Publishing Addons as portable file.
weight: 15
---

You can bundle your addon as a ZIP archive, share the file with others and have them manually install it.

## Use Cases

The `Portable` approach is categorized as `Independent` as you have full control over how and where your addon is distributed.

This approach can be useful if you for example want to install your addon on an offline system or send it to someone by file.

## Creating and installing the archive

1. Archive the addon directory so the ZIP contains one top-level folder, for example `MyAddon/package.xml`.
2. Share the archive with the recipient. Include a checksum if they need to verify the transfer.
3. Extract it into the target installation’s user `Mod` directory. Check that the manifest is at `Mod/MyAddon/package.xml` and restart FreeCAD. See [Installing your addon locally](install).

For a single macro, copy the `.FCMacro` file into the user macro directory instead. See the [macro demo](macro-demo).
