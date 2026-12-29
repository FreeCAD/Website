---
title: Setup and Theme
description: Enhance the website project structure, configuration, and the Trigo Theme.
weight: 9
---

## Website setup

The FreeCAD website is organized in a single git repository. External Hugo or git modules are not used yet.

The Trigo theme lives in the [`themes` directory](https://github.com/FreeCAD/Website/tree/main/themes/trigo) and, apart from a few needed configuration parameters, works as a standalone system.

The FreeCAD website content is developed specifically along the Trigo theme.
That means that features only provided by the Trigo theme will not be available if using another theme.
This includes custom front matter fields, metadata, shortcodes, layouts, languages fallbacks, assets, styling, etc.

As explained in the [structure page](structure), the `/content` directory uses a multilingual structure with the language key as top-level folder (e.g. `en`, `zh`).
The homepage resides at the root of each localized trees, next to the nested directories for each collection sections.

Automatic Continuous Integration (CI) and Continuous Deployment (CD) workflows are set in the [`.github/workflows` directory](https://github.com/FreeCAD/Website/tree/main/.github/workflows).
Some of these workflows use Python scripts located in the [`tools/workflows` directory](https://github.com/FreeCAD/Website/tree/main/tools/workflows).

Finally, development notes are stored in the [`notes` directory](https://github.com/FreeCAD/Website/tree/main/notes) to keep track of past decisions and discussions.

## Configuration

The FreeCAD website has two main environments:

- The default configuration in [`config/_default`](https://github.com/FreeCAD/Website/tree/main/config/_default)
- The production environment whose configuration is defined in [`config/production`](https://github.com/FreeCAD/Website/tree/main/config/production) and overrides the default one

The project configuration is split into several files, so it is easier to manage:

- `hugo.yaml` is the main configuration with the most important settings
- `languages.yaml` defines the multilingual locales and if they are enabled or disabled
- `module.yaml` defines the modules mounts and serves as languages fallback strategy to the default language site (English)
- `params.yaml` defines all theme-specific and custom parameters

## Trigo Theme for Hugo

Trigo is a custom made theme for the [Hugo Static Site Generator](https://gohugo.io/). See the [Trigo README](https://github.com/FreeCAD/Website/blob/main/themes/trigo/README.md) for an overview.

### Style

The style of the theme is defined in CSS stylesheets in [`assets/css`](https://github.com/FreeCAD/Website/tree/main/themes/trigo/assets/css).
The [`main.css` file](https://github.com/FreeCAD/Website/blob/main/themes/trigo/assets/css/main.css) defines the stylesheet files to import.
Reusable variables (e.g. `var(--accent)`) are found in [`vars.css`](https://github.com/FreeCAD/Website/blob/main/themes/trigo/assets/css/vars.css) in both **Light** and **Dark** chroma variants.
Some additional project-specific variables are defined in the [project configuration](https://github.com/FreeCAD/Website/blob/main/config/_default/params.yaml) under the `style` key, such as `accent-color`, `font-sans`, `font-mono`, etc.

### Layouts

The page layouts inherit from [`layouts/baseof.html`](https://github.com/FreeCAD/Website/blob/main/themes/trigo/layouts/baseof.html) which contains the main structure of the page, including the head.

To organize the code and avoid duplications, the default Layouts may include [**Partials**](https://github.com/FreeCAD/Website/tree/main/themes/trigo/layouts/_partials) depending on the context.

### Code formatting and syntax

Trigo custom naming uses `snake_case` for `custom_param`, `custom_partial.html`, and `$local_variables`, to help distinguish from official Hugo syntax.

CSS classes and IDs use hyphens like `custom-class`.

Beware of Hugo **Context** and **whitespace trimming** concepts, as they are tricky to get at first. See [Hugo official docs](https://gohugo.io/templates/introduction) as reference.
