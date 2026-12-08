---
title: Publish - Portable
description: Publishing Addons as portable file.
weight: 15
---

You can bundle your addon as a ZIP archive, share the file with others and have them manually install it.

## Use Cases

The `Portable` approach is categorized as `Independent` as you have full control over how and where your addon is distributed.

This approach can be useful if you for example want to install your addon on an offline system or send it to someone by file.

## Steps

1. Locate your addon's repository folder.

2. Create a ZIP archive of the folder.

    *Make sure no additional sub-folder is added, e.g. `MyAddon/package.xml`.*

3. Provide the archive to your users.

    *Preferably with its checksum for security*

4. Extract the archive into the [user `Mod` directory](install) and restart FreeCAD. For a single macro, use the [user macro directory](macro-demo).
