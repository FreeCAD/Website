---
title: 结构
description: 网站文件是如何组织的。
weight: 3
---

网站是在一个 [git 版本控制仓库](https://github.com/FreeCAD/Website)中组织和管理的。文件按主要根目录划分，例如 `/content` 存放网站内容（列表页与单页、翻译、插图等资源），此外还有 `/config`、`/data`、`/themes` 等。

## 目录结构

默认情况下，Hugo 会在 `/content` 目录中查找 Markdown 文件，而该目录的结构决定了网站最终的输出结构。

以本站为例：

```text
content/en/dev/
├── _index.md                → /dev/
└── web/
    ├── _index.md            → /dev/web/
    └── start/
        └── index.md         → /dev/web/start/
```

每个 `_index.md` 文件是对应章节的**列表（List）**页。其余 Markdown 文件，例如 `index.md` 或 `my-page.md`，是普通的**单页（Single）**页，直接放在章节目录中，或嵌套在自己的子目录里。

- **单页**（`index.md`）通常是改动最多的地方。
- **列表页**（`_index.md`）通常汇集相关**单页**的内容，一般很少需要修改。

内容文件大多用 Markdown 编写，并在文件顶部的 YAML `---` 之间带有一个称为[前置元数据（Front Matter）](front-matter)的元信息头。**单页**和**列表页**的内容随后由[主题](theme)中的 Hugo 模板生成 HTML。

[网站配置](https://github.com/FreeCAD/Website/blob/main/config/_default/hugo.yaml)为新闻文章设置固定链接规则。

## 资源

除文本内容外，Hugo 还支持多种附加资源，例如图片、动画、矢量图形、视频、PDF、JSON、CSV，以及许多其他媒体与数据格式。

> [!NOTE]
> FreeCAD 网站使用页面包（page bundle），因此在嵌套结构中组织大量内容与资源会更方便。
>
> 此外，每种语言都组织在自己的根内容目录中（例如 `/content/en/`）。资源只需放进默认语言站点（英文对应 `en`），其他语言会自动链接过去。

### 页面包

要为某个特定页面添加关联资源，最简单的方法是把这些文件与页面 Markdown 文件放在同一个文件夹中。

这种方法称为[页面包（page bundles）](https://gohugo.io/content-management/page-bundles/#leaf-bundles)，是 Hugo 的一项特性，可以整齐地组织内容与资源文件，并让相对链接变得简单。做法是：把 `my-page.md` 文件变成一个名为 `my-page` 的目录，将内容放进名为 `index.md` 的 Markdown 文件，再把资源文件放进 `my-page` 目录。

例如，在 `index.md` 旁边添加一个图片文件 `image.webp`，然后使用以下 Markdown 语法：

```markdown
![alt](image.webp "title")
```

### static 与 assets

把需要固定公开 URL 的站点级文件放在 [`static/`](https://github.com/FreeCAD/Website/tree/main/static)，把供 Hugo 资源管道使用的文件放在 [`assets/`](https://github.com/FreeCAD/Website/tree/main/assets)。本站的[挂载配置](https://github.com/FreeCAD/Website/blob/main/config/_default/module.yaml)还会让静态文件可用于资源管道。
