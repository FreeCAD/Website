---
title: 前置元数据
description: 定义内容元数据与参数。
weight: 6
---

> [!NOTE]
> FreeCAD 网站使用 YAML 格式书写其配置、[前置元数据](https://gohugo.io/content-management/front-matter/)与示例。

## 什么是前置元数据？

内容页面可以存储自定义元数据以增强其语义。在 Hugo 中，这通过**前置元数据**（front matter）字段实现。前置元数据位于每个内容文本文件（例如 Markdown）的顶部，由分隔符括起来，例如 YAML 使用 `---`。

默认情况下，每个页面都必须提供 `title` 前置元数据字段。此外还可以指定许多其他字段。字段值可以很简单，例如单个字符串、数字、布尔值，但也可以包含列表（也称切片 slice）、映射（也称字典 dictionary），甚至不同类型的嵌套组合。

## 前置元数据字段与取值

> [!NOTE]
> 各集合（collection）可用的字段请参阅[网站 CMS 配置](https://github.com/FreeCAD/Website/blob/main/themes/trigo/layouts/home.cms_config.yaml)。
> Trigo 主题的所有自定义命名与字段均采用 `snake_case`，以便与官方 Hugo 语法区分。
> CSS 类与 ID 使用连字符，例如 `custom-class`。

| 字段名 | 值类型 | 示例 |
|---|---|---|
| `author` | string | 参见[作者标识符](https://github.com/FreeCAD/Website/tree/main/content/en/author)。 |
| `category` | string（可选项） | 参见[分类](https://github.com/FreeCAD/Website/tree/main/content/en/category)。 |
| `cover` | map | `{image: img.webp, caption: "The finished model"}` |
| `date` | date | 2020-01-02 |
| `description` | string | 如何写出好文章。 |
| `draft` | bool | `false` |
| `icon` | string | [puzzle](https://github.com/FreeCAD/Website/blob/main/themes/trigo/assets/svg/puzzle.svg) |
| `icon_cms` | string | bolt |
| `lastmod` | date | 2021-02-03 |
| `layout` | string | archives |
| `linkTitle` | string | Guide |
| [`redirect`](https://github.com/FreeCAD/Website/blob/main/themes/trigo/layouts/_partials/utils/link_redirect.html) | string | auto |
| `tags` | list[string] | [code, python]（可为行内数组或块状数组） |
| `title` | string | A great title |
| `versions` | list[string] | ["1.0", "1.1"]（可为行内数组或块状数组） |
| `weight` | int | 1 |

## YAML 语法

| 情形 | 示例 | 需要引号？ | 说明 |
|:-----|---------|--------|------|
| 简单字符串 | `title: My Blog` | ❌ 否 | 安全的普通字符串 |
| 含冒号加空格的字符串 | `title: "YAML: The Guide"` | ✅ 是 | 会被误认为键（`YAML: `） |
| 含空格加 `#` 的字符串 | `description: "Follow step #2"` | ✅ 是 | `#` 前的空格会开始注释 |
| 以 `*` 开头的字符串 | `alias: "*draft"` | ✅ 是 | `*` 是 YAML 别名标记 |
| 以 `&` 开头的字符串 | `key: "&value"` | ✅ 是 | `&` 是 YAML 锚点 |
| URL | `baseURL: https://example.com` | ❌ 否 | 安全的 URL（`:` 后无空格） |
| 带片段的 URL | `url: https://example.com/page#intro` | ❌ 否 | `#` 前无空格 |
| 空值 | `field: null` | ❌ 否 | 规范的 null |
| 布尔值 | `draft: true` | ❌ 否 | 规范的布尔值 |
| 行内数组 | `tags: [hugo, blog]` | ❌ 否 | 安全的行内列表 |
