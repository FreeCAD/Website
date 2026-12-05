---
title: Guidelines
description: Guidelines for contributing to the website.
weight: 2
---

It is recommended to use the [Content Management System](cms) to add, edit and delete content, such as pages, translations, and resources, as it provides a user-friendly interface, adequate settings and pre-configured forms that facilitate the contributing workflow.

Nevertheless, please read the few following guidelines to ensure contributions are in line with the project's standards and help make the process easier and efficient for everyone involved.

## Text

- Texts use a clear, concise, straightforward and inclusive language that welcomes readers from diverse backgrounds and communities (e.g. non-tech, skills, cultures).
- A friendly and supportive tone is used reflecting the free and open-source community collaborative spirit.
- Texts should be easy to translate. If in doubt, ask a translator.
- Texts focus on user benefits in practical and relatable terms that highlight how FreeCAD contribute to solving real-world challenges (e.g. design, engineering, community, free and open-source development).
- Prefer using the active voice when possible (e.g. subject is the agent: "subject does action", instead of passive voice where subject is recipient: "action is done by subject") and break complex ideas into simpler and digestible explanations.
- Use dedicated Markdown and shortcode features to enhance the content, layout, and text with appropriate format and style.
- Sometimes an illustration is worth a thousand words.

## Translations

Use the English page as the source and keep shared resources in its page bundle. The [website translation guide](locales) explains content mounts, theme strings, Crowdin synchronization, and how to enable a language.

## Illustrations

- Images in hero cover and page content are used to illustrate the page message and purpose, and additionally highlight related and successful projects.
- Texts in illustrations are avoided if possible for translation reasons. Attribution and license are respected at all times. If photos depict human beings, a consent agreement is submitted accordingly.
- It is highly recommended to add illustrations files along the page Markdown file in the same directory, using the [page bundle](https://gohugo.io/content-management/page-bundles/) approach, so they can be processed by the static site generator templates. For internal resources, relative links are used instead of absolute links.
- Resources filenames must be slugified (e.g. `my-image.webp`), without any whitespace or special characters. Use hyphens (`-`), underscores (`_`), or simplified characters (`e` for `é`, `ue` for `ü`, etc.) instead.
- Caption and alternate text are provided when adequate:

```md
![alternative text for image](img.webp "image caption")
```

Please avoid adding links to images (e.g. `[![alt](img.webp)](link)`) as the Markdown parser and render hooks mix HTML block-level with inline elements, which is invalid. Use the `figure` shortcode instead, or add links to nearby heading, text or caption.

For screenshots, choose a resolution that keeps labels legible. Place a WebP original in the page bundle. Trigo generates responsive sizes for processable raster images and can display other supported formats, such as AVIF, at their original size. The CMS also applies its own size and format settings on upload. See the [image template](https://github.com/FreeCAD/Website/blob/main/themes/trigo/layouts/_partials/utils/process_image.html) and the [CMS media configuration](https://github.com/FreeCAD/Website/blob/main/themes/trigo/layouts/home.cms_config.yaml).

Several theme [shortcodes](shortcodes) are available to enhance the layout and arrangement of multiple illustrations.

### Vector graphics

Scalable Vector Graphics (SVG) illustrations are supported as well, both as hero cover and page content images. For proper display and theme features support, SVG files must be formatted as below:

```svg
<svg xmlns="http://www.w3.org/2000/svg"
  id="<NAME>"
  viewBox="0 0 <WIDTH> <HEIGHT>">
  ...
</svg>
```

In the svg root node, the identifier `<NAME>` must be the slugified filename (e.g. `id="my-svg-graph"`). The `<WIDTH>` and `<HEIGHT>` of the `viewBox` must be provided based on the canvas dimensions (e.g. `viewBox="0 0 100 100"`). Do not include the `width` and `height` attributes, use the `viewBox` only.

For simple vector graphics illustrations, style attributes such as `fill`, `stroke`, `font`, `text`, etc. can be specified in the svg root node. To provide two variants for the light and dark theme chroma, use the general `currentColor` property value (e.g. `stroke="currentColor"`) to rely on the theme default style, or use the CSS variables of the theme (e.g. `fill="var(--theme)"`) at the root or as inline style for each node.

It is also recommended to simplify and cleanup the svg code by removing unused document resources, definitions, groups, nodes, and attributes. In most cases, one decimal precision is plenty enough and makes the file significantly lighter.

## Theme and configuration

To tweak the style of the Trigo theme, enhance it by adding new features, fix issues, or deep dive into the FreeCAD website configuration, see the dedicated [setup and theme page](theme).

## Licensing

The whole FreeCAD website repository is licensed under the [GNU Lesser General Public License Version 2.1](https://github.com/FreeCAD/Website/blob/main/LICENSE "Read the license text").

### Content

Content of the website is licensed under [Creative Commons Attribution ShareAlike 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/ "Read the license"). By default, it is copyrighted by and attributed to "FreeCAD". If they wish so, authors can specify the respective attribution for the content they produce. For Markdown files, the attribution is specified in the `author` field of the Front Matter.

By submitting Pull Requests to this repository, make sure who is the author of the content. Make sure rights to share under the CC-BY-SA 4.0 license and original author mention are respected. Also note that sharing images with people is subject to obtaining appropriate consent.

### FreeCAD branded resources

The trademark of FreeCAD branded resources (e.g. FreeCAD logo) is registered and owned by the [FreeCAD Project Association](https://fpa.freecad.org/handbook "Read the FPA Handbook").

### Trigo Theme for Hugo

The `Trigo` Theme is licensed under the [MIT License](https://github.com/FreeCAD/Website/blob/main/themes/trigo/LICENSE "Read the license text").
