---
title: Translations and languages
description: Translate content and configure locales for the website.
weight: 7
---

## Translate a page

Find the English original under `content/en/`. Create or edit the file at the same path under the target language directory. For example, the French homepage is `content/fr/_index.md`. Translate the visible text, including titles, descriptions and image captions. Keep page paths, shortcode names, and resource filenames intact. The [CMS translation editor](cms#manage-translations) offers the same page-by-page workflow.

The site mounts the language directory first, then uses the English tree for missing pages and shared resources. Keep an image used in every language next to the English page. See the [content mounts](https://github.com/FreeCAD/Website/blob/main/config/_default/module.yaml).

## Translate theme strings

Interface labels such as navigation controls live in [the theme's translation tables](https://github.com/FreeCAD/Website/tree/main/themes/trigo/i18n). Keep each English identifier and translate its value. Preserve any template variables in the string.

The website's [Crowdin configuration](https://github.com/FreeCAD/Website/blob/main/crowdin.yml) lists exactly which files are synchronized. The [translation workflow](https://github.com/FreeCAD/Website/blob/main/.github/workflows/crowdin.yml) can be run manually and opens a pull request with the results.

When translating a Markdown page with Hugo shortcodes, translate the visible text and preserve the shortcode syntax. The FPA discussed this issue when evaluating Crowdin for website content. See the [website translation discussion](https://github.com/FreeCAD/Meetings/blob/main/meetings/fpa/2026-11-05/minutes.md#new-website-translation).

## Enable a language

Check both the [default language settings](https://github.com/FreeCAD/Website/blob/main/config/_default/languages.yaml) and the [production overrides](https://github.com/FreeCAD/Website/blob/main/config/production/languages.yaml) to see where a language is enabled. For a new locale, open a [website feature request](https://github.com/FreeCAD/Website/issues/new/choose) identifying a translator and reviewer. Check that the locale has a content mount, preview the site in that language, and verify the navigation, homepage and theme labels before enabling it for visitors.
