---
title: Translations and languages
description: Translate content and configure locales for the website.
weight: 7
---

The FreeCAD website and the Trigo theme support multiple languages using Hugo's [multilingual mode](https://gohugo.io/content-management/multilingual/).

## Enable multi-language

To enable a language, check the [default language configuration](https://github.com/FreeCAD/Website/blob/main/config/_default/languages.yaml) and [production overrides](https://github.com/FreeCAD/Website/blob/main/config/production/languages.yaml).

> [!NOTE]
> Before a new language is enabled, the main sections and navigation pages (Homepage, Features, Download, News, Community, Documentation and Donate) and the Theme strings must be translated.
>
> Want to add a new language? Please use the provided [feature issue](https://github.com/FreeCAD/Website/issues/new/choose) template indicating who will translate and proof-read/review.

## Manage content translations

Hugo supports multiple approaches to managing translations. The FreeCAD website currently uses the [translation by content directory](https://gohugo.io/content-management/multilingual/#translation-by-content-directory).

### Translation by content directory

Each locale has its own content directory, e.g. `content/en/` and `content/fr/`. Translate a page at the same path under its language directory. The [CMS](cms#manage-translations) also supports editing translations.

This allows to use [content mounts](https://github.com/FreeCAD/Website/blob/main/config/_default/module.yaml) in the project configuration, where missing translated content uses the default language site as fallback (i.e. `en` for English).

## Translating with Crowdin

The section pages (every `_index.md` outside `dev/`, `author/` and `admin/`, drafts excluded) and the theme strings are translated on [Crowdin](https://freecad.crowdin.com).

Translators never see Markdown: `tools/workflows/crowdin.py` extracts the text of each English page into one Crowdin file per page, with context for every string, and rebuilds the translated pages from the English page and the translations. Front matter keys, shortcodes, links and images always come from the English page. The `Update Crowdin translations` workflow runs this round trip and opens a pull request with the updated `content/<lang>/` pages and theme strings.

> [!IMPORTANT]
> Translated copies of these pages are regenerated on every sync. Fix a translation in Crowdin rather than in `content/<lang>/`, or the change will be overwritten. Change the page layout in the English page only.

See the [tools documentation](https://github.com/FreeCAD/Website/tree/main/tools#crowdinpy) for the script's options.

## Theme strings translations

To translate theme strings, i18n translation tables are used. YAML data files for each locale are stored in the [theme’s `i18n` directory](https://github.com/FreeCAD/Website/tree/main/themes/trigo/i18n) and define the string identifier and the translated value.

```yaml {file="themes/trigo/i18n/fr.yaml"}
- id: title
  translation: "Titre"
```

The [Crowdin configuration](https://github.com/FreeCAD/Website/blob/main/crowdin.yml) lists the files synchronized by the [translation workflow](https://github.com/FreeCAD/Website/blob/main/.github/workflows/crowdin.yml). When translating Markdown, preserve the shortcode syntax. [FPA discussion of website translations](https://github.com/FreeCAD/Meetings/blob/main/meetings/fpa/2026-11-05/minutes.md#new-website-translation)
