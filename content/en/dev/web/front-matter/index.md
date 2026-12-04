---
title: Front matter
description: Define content metadata and parameters.
weight: 6
---

## What is front matter?

Each website page starts with YAML between two lines of `---`. Hugo reads this metadata before rendering the Markdown body. For example, a handbook section can set its title, the shorter title used in navigation, and its position among sibling pages:

```yaml
---
title: Getting started with a workbench
linkTitle: Getting started
description: Build and test your first workbench.
weight: 1
---
```

## Front matter fields and values

| Fields | Use |
| --- | --- |
| `title`, `linkTitle`, `description` | Set the page title, optional navigation label and summary. |
| `weight` | Order handbook pages within the same section. Use an integer. |
| `date`, `draft` | Set the publication date and draft status for news. See [Publishing news](publish). |
| `author`, `category`, `tags` | Classify a news post. Use the author and category identifiers from the [author](https://github.com/FreeCAD/Website/tree/main/content/en/author) and [category](https://github.com/FreeCAD/Website/tree/main/content/en/category) directories. |
| `cover` | Provide an `image` filename and an optional `caption` for the page cover. |
| `icon`, `icon_cms` | Set the theme icon and the CMS icon where used. Choose the theme icon from [Trigo's SVG directory](https://github.com/FreeCAD/Website/tree/main/themes/trigo/assets/svg). |
| `aliases` | Keep old page URLs working after a move. Use a list of paths. |
| `redirect` | Set a navigation destination. Trigo handles URL, page and automatic redirects in the [link template](https://github.com/FreeCAD/Website/blob/main/themes/trigo/layouts/_partials/utils/link_redirect.html). |

Hugo documents its [standard fields](https://gohugo.io/content-management/front-matter/). For the fields offered for a particular collection, see the [website CMS template](https://github.com/FreeCAD/Website/blob/main/themes/trigo/layouts/home.cms_config.yaml).

## YAML syntax

Use quotes around text containing a colon followed by a space or a space followed by a hash. An embedded hash in `C#` or a URL fragment can stay unquoted. Use real booleans for switches and lists for fields that accept multiple values.

```yaml
title: "Part Design: Create a pocket"
description: "Follow step #2 in the sketch."
draft: false
tags: [sketcher, partdesign]
cover:
  image: pocket.webp
  caption: The pocket after recomputing the body
```
