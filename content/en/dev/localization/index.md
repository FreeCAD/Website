---
title: Localization and translations
description: Translate the FreeCAD interface, user documentation, or website.
weight: 7
icon: earth
---

## FreeCAD interface

Choose your language and a workbench or group of strings in the [FreeCAD Crowdin project](https://crowdin.com/project/freecad). Check where a string appears in FreeCAD before translating it. A word such as *Draft* can name a workbench or refer to an angle. Preserve placeholders such as `%1` that FreeCAD replaces at runtime.

If the English text is wrong or missing from the translation project, identify the command or dialog and include the original text when reporting it. Developers can follow the [guide to marking strings for translation](/dev/tech/translations/). The source upload and translation import are defined by the [upload workflow](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/push_crowdin_translations.yml) and the [import workflow](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/fetch_crowdin_translations.yml).

## User documentation

Open the English page on the wiki and use its translation interface. The wiki explains how to obtain editing access, select a language and work with translation units. See [Localisation](https://wiki.freecad.org/Localisation) and the [wiki writing guidelines](https://wiki.freecad.org/WikiPages).

## Website and handbook

Website translations live in the Website repository. Its Crowdin configuration currently covers the homepage and the Trigo theme strings. To translate another handbook page, use the corresponding language directory and keep the English page's path. See the [website translation guide](/dev/web/locales/) and the [Crowdin file mappings](https://github.com/FreeCAD/Website/blob/main/crowdin.yml).
