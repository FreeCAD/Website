---
title: 安装与主题
description: 了解网站项目的结构、配置与 Trigo 主题。
weight: 9
---

## 网站安装

FreeCAD 网站组织在单个 git 仓库中。目前尚未使用外部 Hugo 或 git 模块。

Trigo 主题位于 [`themes` 目录](https://github.com/FreeCAD/Website/tree/main/themes/trigo)，除少量必要的配置参数外，它本身可作为独立系统使用。

FreeCAD 网站的内容是专门针对 Trigo 主题开发的。
这意味着使用其他主题时，Trigo 主题独有的特性将不可用，
包括自定义前置元数据字段、元数据、shortcode、布局、语言回退、资源、样式等。

如[结构页面](structure)所述，`/content` 目录采用多语言结构，以语言键作为顶层文件夹（例如 `en`、`zh`）。
首页位于各语言树根部，与各集合章节的嵌套目录并列。

自动持续集成（CI）与持续部署（CD）工作流位于 [`.github/workflows` 目录](https://github.com/FreeCAD/Website/tree/main/.github/workflows)。
其中部分工作流使用位于 [`tools/workflows` 目录](https://github.com/FreeCAD/Website/tree/main/tools/workflows)的 Python 脚本。

最后，开发笔记存放在 [`notes` 目录](https://github.com/FreeCAD/Website/tree/main/notes)，用于记录过去的决策与讨论。

## 配置

FreeCAD 网站有两个主要环境：

- [`config/_default`](https://github.com/FreeCAD/Website/tree/main/config/_default) 中的默认配置
- 生产环境，其配置定义在 [`config/production`](https://github.com/FreeCAD/Website/tree/main/config/production)，会覆盖默认配置

项目配置被拆分为多个文件，以便于管理：

- `hugo.yaml` 是主配置，包含最重要的设置
- `languages.yaml` 定义多语言区域及其启用或禁用状态
- `module.yaml` 定义模块挂载，并充当回退到默认语言站点（英文）的语言回退策略
- `params.yaml` 定义所有主题专属与自定义参数

## Hugo 的 Trigo 主题

Trigo 是为 [Hugo 静态站点生成器](https://gohugo.io/)定制的主题。概览请参阅 [Trigo README](https://github.com/FreeCAD/Website/blob/main/themes/trigo/README.md)。

### 样式

主题的样式定义在 [`assets/css`](https://github.com/FreeCAD/Website/tree/main/themes/trigo/assets/css) 中的 CSS 样式表里。
[`main.css` 文件](https://github.com/FreeCAD/Website/blob/main/themes/trigo/assets/css/main.css)定义了要导入的样式表文件。
可复用的变量（例如 `var(--accent)`）位于 [`vars.css`](https://github.com/FreeCAD/Website/blob/main/themes/trigo/assets/css/vars.css)，同时提供**浅色**与**深色**两套配色变体。
部分额外的项目专属变量在[项目配置](https://github.com/FreeCAD/Website/blob/main/config/_default/params.yaml)的 `style` 键下定义，例如 `accent-color`、`font-sans`、`font-mono` 等。

### 布局

页面布局继承自 [`layouts/baseof.html`](https://github.com/FreeCAD/Website/blob/main/themes/trigo/layouts/baseof.html)，其中包含页面的主要结构，包括 head 部分。

为组织代码并避免重复，默认布局可能会视上下文包含[**局部模板（Partials）**](https://github.com/FreeCAD/Website/tree/main/themes/trigo/layouts/_partials)。

### 代码格式与语法

Trigo 的命名约定使用 `snake_case` 表示 `custom_param`、`custom_partial.html` 和 `$local_variables`，以便与官方 Hugo 语法区分。

CSS 类与 ID 使用连字符，例如 `custom-class`。

请注意 Hugo 的**上下文（Context）**与**空白裁剪（whitespace trimming）**概念，它们初看时较难掌握。可参考 [Hugo 官方文档](https://gohugo.io/templates/introduction)。
