---
title: 语言与翻译
description: 为网站翻译内容并配置语言。
weight: 7
---

FreeCAD 网站和 Trigo 主题通过 Hugo 的[多语言模式](https://gohugo.io/content-management/multilingual/)支持多种语言。

## 启用多语言

要启用某种语言，请查看[默认语言配置](https://github.com/FreeCAD/Website/blob/main/config/_default/languages.yaml)与[生产环境覆盖配置](https://github.com/FreeCAD/Website/blob/main/config/production/languages.yaml)。

> [!NOTE]
> 在启用新语言之前，必须先翻译主要章节与导航页面（首页、功能、下载、新闻、社区、文档与赞助）以及主题字符串。
>
> 想添加新语言？请使用提供的[功能提案 issue](https://github.com/FreeCAD/Website/issues/new/choose)模板，说明由谁负责翻译，以及由谁校对/评审。

## 管理内容翻译

Hugo 支持多种管理翻译的方式。FreeCAD 网站目前使用[按内容目录翻译](https://gohugo.io/content-management/multilingual/#translation-by-content-directory)。

### 按内容目录翻译

每种语言都有自己的内容目录，例如 `content/en/` 和 `content/fr/`。在同一路径下、对应语言目录中翻译页面即可。[CMS](cms#管理翻译) 同样支持编辑翻译。

这样便可在项目配置中使用[内容挂载](https://github.com/FreeCAD/Website/blob/main/config/_default/module.yaml)，其中缺失的翻译内容会用默认语言站点作为回退（英文即 `en`）。

## 主题字符串翻译

主题字符串的翻译使用 i18n 翻译表。每种语言的 YAML 数据文件存放在[主题的 `i18n` 目录](https://github.com/FreeCAD/Website/tree/main/themes/trigo/i18n)中，用于定义字符串标识符及其译文。

```yaml {file="themes/trigo/i18n/fr.yaml"}
- id: title
  translation: "Titre"
```

[Crowdin 配置](https://github.com/FreeCAD/Website/blob/main/crowdin.yml)列出了由[翻译工作流](https://github.com/FreeCAD/Website/blob/main/.github/workflows/crowdin.yml)同步的文件。翻译 Markdown 时，请保留 shortcode 语法。[FPA 关于网站翻译的讨论](https://github.com/FreeCAD/Meetings/blob/main/meetings/fpa/2026-11-05/minutes.md#new-website-translation)
