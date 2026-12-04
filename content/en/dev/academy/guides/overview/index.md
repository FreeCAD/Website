---
title: Polish - Addon Manager overview page
description:
weight: 18
---

Historically the Addon Manager always displayed an addon's README.md file, which is the main display on sites like GitHub and Codeberg. Most addons still adhere to this convention and simply focus the contents of that README file on their expected users in the Addon Manager. However, this is not *required*, and it's possible to provide a dedicated "overview" file in your addon's repo. This allows README to continue to serve to orient the developer-centric audience on the git host (providing information on how to *develop* the addon), while the overview file is user-focused, with instructions purely intended for an end-user audience.

The overview file is rendered in the right-hand panel of the Addon Manager's Composite view, or using the whole window in either Compact or Expanded views:

![Addon Manager rendering an addon's Overview file](overview.webp)

A good place to put such a document is in `Resources/Documents/Overview.md`:

```
MyAddon/
├─ package.xml
├─ README.md                            (developer-focused, shown on GitHub etc.)
├─ Resources/
│  ├─ Documents/
│  │  └─ Overview.md                    (user-focused, shown in the Addon Manager)
│  └─ Media/
│     ├─ overview.png
│     ├─ property-panel.png
│     └─ feature-demo.gif
└─ freecad/
   └─ MyAddon/
      └─ ...
```

Tell the Addon Manager which file to display by setting the `readme`-typed URL in your [Manifest](manifest) to point at the user-focused file rather than the developer-focused top-level `README.md`.

## Supported Markdown

The Addon Manager displays the fetched document in a Qt text browser. Headings, lists, links, images, tables, and fenced code blocks are good starting points. Preview the overview in FreeCAD after changing it, especially if it contains raw HTML or rich media. See the [Addon Manager overview browser](https://github.com/FreeCAD/AddonManager/blob/main/Widgets/addonmanager_widget_readme_browser.py) and [Qt’s supported HTML subset](https://doc.qt.io/qt-6/richtext-html-subset.html).

## Recommended structure

A good Overview begins with a basic description of your Addon's purpose. Since it's targeted at Addon Manager users there's no need for installation instructions (if they've already gotten as far into the Addon Manager to read your overview, they can figure out how to click the "Install" button). As a second section, consider some screenshots to give users a better idea of what it's going to look like. Finally, consider including some basic "Quick Start"-style documentation. This document is generally not going to be a primary reference, but you want to get your users oriented as quickly as possible.
