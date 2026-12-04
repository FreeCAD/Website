---
title: Publish - Reference
description: Publishing Addons as repository URL.
weight: 16
---

To distribute an addon directly, publish the source repository and give users its clone URL and the branch to install. The Addon Manager can check that repository for updates.

1. Put `package.xml` at the root of the branch you want to distribute.
2. Ask users to open the Addon Manager preferences and add the URL and branch under **Custom repositories**.
3. Refresh the Addon Manager, select the addon, and install it.

See the [custom repository dialog](https://github.com/FreeCAD/AddonManager/blob/main/AddonManagerOptions_AddCustomRepository.ui) and [maintaining addon updates](updates).
