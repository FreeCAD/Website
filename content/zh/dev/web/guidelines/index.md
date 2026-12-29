---
title: 指南
description: 为网站做贡献的指南。
weight: 2
---

建议使用[内容管理系统](cms)来添加、编辑和删除内容（例如页面、翻译和资源），因为它提供了友好的界面、合适的设置和预配置的表单，能让贡献流程更顺畅。

不过，仍请阅读以下几条指南，以确保贡献符合项目标准，并让整个过程对所有人来说都更轻松、高效。

## 文本

- 文本应使用清晰、简洁、直白且包容的语言，欢迎来自不同背景与社群的读者（例如非技术人士、不同技能水平、不同文化）。
- 使用友好、支持性的语气，体现自由开源社区的协作精神。
- 文本应易于翻译。如有疑问，请询问译者。
- 文本应聚焦用户收益，用实际且贴切的表述说明 FreeCAD 如何帮助解决真实世界的难题（例如设计、工程、社区、自由开源开发）。
- 尽可能使用主动语态（例如主语是施动者："主语执行动作"），而不用被动语态（主语是受动者："动作由主语完成"），并把复杂概念拆解成更简单、易读的解释。
- 使用专门的 Markdown 与 shortcode 特性，以恰当的格式和样式增强内容、版式与文字。
- 有时一图胜千言。

## 翻译

要改进翻译或添加语言，请参阅专门的[语言（locales）页面](locales)。

## 插图

- 首图（hero cover）和页面内容中的图片用于说明页面的主旨与用途，并额外突出相关的成功项目。
- 出于翻译原因，尽可能避免在插图中出现文字。始终尊重署名与许可。若照片中出现人物，须相应提交同意书。
- 强烈建议把插图文件与页面 Markdown 文件放在同一目录，采用[页面包](https://gohugo.io/content-management/page-bundles/)方式，以便被静态站点生成器模板处理。对于内部资源，使用相对链接而非绝对链接。
- 资源文件名必须经过 slug 化（例如 `my-image.webp`），不能包含空格或特殊字符。用连字符（`-`）、下划线（`_`）或简化字符（例如用 `e` 表示 `é`、用 `ue` 表示 `ü`）代替。
- 在合适时提供说明文字与替代文本：

```md
![alternative text for image](img.webp "image caption")
```

请避免给图片添加链接（例如 `[![alt](img.webp)](link)`），因为 Markdown 解析器和渲染钩子会把 HTML 块级元素与行内元素混在一起，这是不合法的。请改用 `figure` shortcode，或把链接加到附近的标题、正文或说明文字上。

推荐使用 WebP 图形格式。支持动画 GIF 与 WebP，其中后者更推荐。

[主题模板](https://github.com/FreeCAD/Website/blob/main/themes/trigo/layouts/_partials/utils/process_image.html)会在构建时按用途缩放图片。[内容管理系统](https://github.com/FreeCAD/Website/blob/main/themes/trigo/layouts/home.cms_config.yaml)同样会缩放上传的图片。大多数情况下，内容贡献者只需添加一个 WebP 文件。

主题还提供若干 [shortcode](shortcodes)，用于增强多张插图的版式与排列。

### 矢量图形

也支持可缩放矢量图形（SVG）插图，既可作为首图，也可作为页面内容图片。为保证正确显示并支持主题特性，SVG 文件必须按如下格式编写：

```svg
<svg xmlns="http://www.w3.org/2000/svg"
  id="<NAME>"
  viewBox="0 0 <WIDTH> <HEIGHT>">
  ...
</svg>
```

在 svg 根节点中，标识符 `<NAME>` 必须是 slug 化后的文件名（例如 `id="my-svg-graph"`）。`viewBox` 的 `<WIDTH>` 与 `<HEIGHT>` 必须依据画布尺寸提供（例如 `viewBox="0 0 100 100"`）。不要包含 `width` 和 `height` 属性，只使用 `viewBox`。

对于简单的矢量图形插图，可在 svg 根节点中指定 `fill`、`stroke`、`font`、`text` 等样式属性。若要为浅色与深色主题各提供一种变体，可使用通用的 `currentColor` 属性值（例如 `stroke="currentColor"`）以沿用主题默认样式，或在根节点或各节点内联样式里使用主题的 CSS 变量（例如 `fill="var(--theme)"`）。

还建议精简并清理 svg 代码，删除未使用的文档资源、定义、分组、节点与属性。大多数情况下，保留一位小数精度就足够了，而且能显著减小文件体积。

## 主题与配置

要调整 Trigo 主题样式、通过新增特性来增强它、修复问题，或深入了解 FreeCAD 网站配置，请参阅专门的[安装与主题页面](theme)。

## 许可

整个 FreeCAD 网站仓库采用 [GNU 宽通用公共许可证第 2.1 版](https://github.com/FreeCAD/Website/blob/main/LICENSE "阅读许可证文本")授权。

### 内容

网站内容采用[知识共享 署名-相同方式共享 4.0 国际](https://creativecommons.org/licenses/by-sa/4.0/ "阅读许可证")授权。默认情况下，版权归"FreeCAD"所有并署名给"FreeCAD"。如作者希望，也可为自己创作的内容指定相应署名。对于 Markdown 文件，署名在前置元数据的 `author` 字段中指定。

向本仓库提交拉取请求时，请确认内容的作者身份。确保遵守 CC-BY-SA 4.0 许可的共享条件与原始作者署名要求。另请注意，与他人共享图片需获得适当同意。

### FreeCAD 品牌资源

FreeCAD 品牌资源（例如 FreeCAD 标志）的商标已注册，归 [FreeCAD 项目协会](https://fpa.freecad.org/handbook "阅读 FPA 手册")所有。

### Hugo 的 Trigo 主题

`Trigo` 主题采用 [MIT 许可证](https://github.com/FreeCAD/Website/blob/main/themes/trigo/LICENSE "阅读许可证文本")授权。
