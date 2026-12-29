---
title: Structure
description: How to organize the website files.
weight: 3
---

The website is structured and managed in a [git version-controlled repository](https://github.com/FreeCAD/Website). The files are organized in main root directories, such as `/content` for the website content (list and single pages, translations, resources such as illustrations), `/config`, `/data`, `/themes`, etc.

## Directory Structure

By default, Hugo looks for Markdown files in the `/content` directory, and the structure of the directory determines the final output structure of your website.

Take this site as an example:

```text
content/en/dev/
├── _index.md                → /dev/
└── web/
    ├── _index.md            → /dev/web/
    └── start/
        └── index.md         → /dev/web/start/
```

Each `_index.md` file is the **List** page for the corresponding Section. The other Markdown `index.md` or `my-page.md` files are regular **Single** pages, placed directly in the section directory, or nested in their own sub-directory.

- **Single** (`index.md`) pages are in general where most changes are made.
- **List** (`_index.md`) pages in general gather content from related **Single** pages and need little changes.

Content files are mostly written with Markdown and contain a metadata header called the [Front Matter](front-matter) at the top of the file in-between the YAML `---` characters. The content of **Single** and **List** pages is then generated into HTML by Hugo templates in the [Theme](theme).

The [site configuration](https://github.com/FreeCAD/Website/blob/main/config/_default/hugo.yaml) sets the permalink rules for news articles.

## Resources

In addition to text content, Hugo supports a wide range of additional resources, such as images, animations, vector graphics, videos, PDF, JSON, CSV, and many more medias and data formats.

> [!NOTE]
> For the FreeCAD website, page bundles are used, so it is easier to organize large amount of content and resources in a nested structure.
>
> Additionally, each language is organized into its own root content directory (e.g `/content/en/`). Resources only need to go into the default language site (`en` for English), as other languages are linked automatically.

### Page bundles

To add linked resources for a specific page, the easiest way is to place these files together in the same folder as the page Markdown file.

The method called [page bundles](https://gohugo.io/content-management/page-bundles/#leaf-bundles) is a Hugo feature that allows to organize content and resource files neatly and makes relative links easy. To achieve that, turn the `my-page.md` file into a directory `my-page`, put the content into a Markdown file named `index.md`, and put the resource files inside the `my-page` directory.

For example, add an image file `image.webp` alongside `index.md`, then use the following Markdown syntax:

```markdown
![alt](image.webp "title")
```

### Static and Assets

Place site-wide files that need a fixed public URL in [`static/`](https://github.com/FreeCAD/Website/tree/main/static) and files used by Hugo's asset pipeline in [`assets/`](https://github.com/FreeCAD/Website/tree/main/assets). This site's [mount configuration](https://github.com/FreeCAD/Website/blob/main/config/_default/module.yaml) also makes static files available to the asset pipeline.
