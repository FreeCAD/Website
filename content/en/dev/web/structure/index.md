---
title: Structure
description: How to organize the website files.
weight: 3
---

## Directory structure

The English site starts in [`content/en/`](https://github.com/FreeCAD/Website/tree/main/content/en). A directory containing `_index.md` is a section. A directory containing `index.md` is a single page that can have its own images and downloads. Each Markdown file starts with [YAML front matter](front-matter).

For example, these files produce the handbook and its website introduction:

```text
content/en/dev/
├── _index.md                → /dev/
└── web/
    ├── _index.md            → /dev/web/
    └── start/
        └── index.md         → /dev/web/start/
```

The [site configuration](https://github.com/FreeCAD/Website/blob/main/config/_default/hugo.yaml) sets exceptions to the normal path rules, including the URLs for news articles. For language directories and English fallback, see [translations and languages](locales).

## Page bundles and shared resources

Put an image or downloadable example beside the Markdown page that uses it. For example, `content/en/dev/web/markdown/PartDesign.webp` belongs to the [Markdown guide](markdown), which can refer to it by filename:

```markdown
![Part Design workbench](PartDesign.webp)
```

For a new page with resources, create a directory named for the page and place its `index.md` and resources inside it. See [Hugo page bundles](https://gohugo.io/content-management/page-bundles/).

Place site-wide files that need a fixed public URL in [`static/`](https://github.com/FreeCAD/Website/tree/main/static) and files used by Hugo's asset pipeline in [`assets/`](https://github.com/FreeCAD/Website/tree/main/assets). This site's [mount configuration](https://github.com/FreeCAD/Website/blob/main/config/_default/module.yaml) also makes static files available to the asset pipeline.
