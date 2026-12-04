---
title: Setup and Theme
description: Enhance the website project structure, configuration, and the Trigo Theme.
weight: 9
---

## Website setup

The website and its [Trigo theme](https://github.com/FreeCAD/Website/tree/main/themes/trigo) share a repository. English pages and translated content are under [`content/`](https://github.com/FreeCAD/Website/tree/main/content). The [website workflows](https://github.com/FreeCAD/Website/tree/main/.github/workflows) build previews, publish the site, and update data using [scripts in the repository](https://github.com/FreeCAD/Website/tree/main/tools/workflows).

## Configuration

The [default configuration](https://github.com/FreeCAD/Website/tree/main/config/_default) applies across environments. The [production configuration](https://github.com/FreeCAD/Website/tree/main/config/production) overrides it for publication.

| File | What to change there |
| --- | --- |
| `hugo.yaml` | Menus, permalinks, taxonomies, Markdown rendering, and other Hugo settings |
| `languages.yaml` | Language names, order, and availability |
| `module.yaml` | Content and asset mounts, including the English fallback |
| `params.yaml` | Theme settings such as colors, fonts, image processing, and CMS options |

## Trigo theme for Hugo

### Style

The [main stylesheet](https://github.com/FreeCAD/Website/blob/main/themes/trigo/assets/css/main.css) lists the CSS files in load order. For a color or font change, check the [site style parameters](https://github.com/FreeCAD/Website/blob/main/config/_default/params.yaml) and [theme variables](https://github.com/FreeCAD/Website/blob/main/themes/trigo/assets/css/vars.css). Preview changes in both light and dark mode.

### Layouts

The [layouts directory](https://github.com/FreeCAD/Website/tree/main/themes/trigo/layouts) contains the base template `baseof.html`, the homepage template `home.html`, `list.html` for sections, and `single.html` for regular pages. Look in `_partials/` for shared components, `_markup/` for Markdown render hooks, and `_shortcodes/` for the templates used by the [shortcode examples](shortcodes).

### Code formatting and syntax

Use `snake_case` for custom parameters, partial filenames and template variables. Use hyphens for CSS classes and IDs. Follow the surrounding template's handling of context and whitespace. See [Hugo's template documentation](https://gohugo.io/templates/introduction/).
