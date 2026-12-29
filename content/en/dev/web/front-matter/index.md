---
title: Front matter
description: Define content metadata and parameters.
weight: 6
---

> [!NOTE]
> The FreeCAD website uses the YAML format for its configuration, [front matter](https://gohugo.io/content-management/front-matter/) and examples.

## What is a front matter?

Content pages can store custom metadata to enhance their semantics. In Hugo, this is achieved via the **front matter** fields. The front matter is defined at the top of every content text file such as Markdown between delimiters, e.g. `---` for YAML.

By default, a `title` front matter field must be provided for each page. Additionally, many more fields can be specified. Field values can be rather minimal, such as a single string, number, boolean, but can also contain lists (also called slices), maps (also called dictionaries), or even a combination of different nested types.

## Front matter fields and values

> [!Note]
> For the fields available in each collection, see the [website CMS configuration](https://github.com/FreeCAD/Website/blob/main/themes/trigo/layouts/home.cms_config.yaml).
> For all custom Trigo theme naming and fields, `snake_case` is used instead to help distinguish from official Hugo syntax.
> CSS classes and IDs use hyphens like `custom-class`.

| Field name | Value type | Example |
|---|---|---|
| `author` | string | See the [author identifiers](https://github.com/FreeCAD/Website/tree/main/content/en/author). |
| `category` | string (options) | See the [categories](https://github.com/FreeCAD/Website/tree/main/content/en/category). |
| `cover` | map | `{image: img.webp, caption: "The finished model"}` |
| `date` | date | 2020-01-02 |
| `description` | string | How to write great articles. |
| `draft` | bool | `false` |
| `icon` | string | [puzzle](https://github.com/FreeCAD/Website/blob/main/themes/trigo/assets/svg/puzzle.svg) |
| `icon_cms` | string | bolt |
| `lastmod` | date | 2021-02-03 |
| `layout` | string | archives |
| `linkTitle` | string | Guide |
| [`redirect`](https://github.com/FreeCAD/Website/blob/main/themes/trigo/layouts/_partials/utils/link_redirect.html) | string | auto |
| `tags` | list[string] | [code, python] (can be inline or block array) |
| `title` | string | A great title |
| `versions` | list[string] | ["1.0", "1.1"] (can be inline or block array) |
| `weight` | int | 1 |

## YAML syntax

| Case | Example | Quote? | Comment |
|:-----|---------|--------|---------|
| Simple string | `title: My Blog` | ❌ No | Safe plain string |
| String with colon + space | `title: "YAML: The Guide"` | ✅ Yes | Key confusion (`YAML: `) |
| String with space + `#` | `description: "Follow step #2"` | ✅ Yes | A space before `#` starts a comment |
| String starting with `*` | `alias: "*draft"` | ✅ Yes | `*` is YAML alias marker |
| String starting with `&` | `key: "&value"` | ✅ Yes | `&` is YAML anchor |
| URL | `baseURL: https://example.com` | ❌ No | Safe URL (`:` not followed by space) |
| URL with fragment | `url: https://example.com/page#intro` | ❌ No | No space before `#` |
| Null value | `field: null` | ❌ No | Proper null |
| Boolean | `draft: true` | ❌ No | Proper boolean |
| Inline array | `tags: [hugo, blog]` | ❌ No | Safe inline list |
