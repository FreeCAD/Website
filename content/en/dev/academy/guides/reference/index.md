---
title: Publish - Reference
description: Publishing Addons as repository URL.
weight: 16
---

You can publish your addon's code in a repository and share the repository URL with others who can use it to install your addon via the Addon Manager.

## Use Cases

The `Reference` approach is categorized as `Independent` as you have full control over how and where your addon is distributed.

Users can still [update the addon](updates) via the Addon Manager.

## Steps

1. Ensure your addon's code is in a publicly accessible repository with `package.xml` at the root.

2. Share the repository's URL and branch with your users to add under [Custom repositories](https://github.com/FreeCAD/AddonManager/blob/main/AddonManagerOptions_AddCustomRepository.ui) in the Addon Manager preferences.

    *The url should be in the form of:*
    `https://<Domain>/<Account>/<Repository>`
