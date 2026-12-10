---
title: Shortcode
description: Trigo 主题随附的与 Hugo 内置的 shortcode，用于增强内容。
weight: 5
---

> Shortcode 是 Markdown 内容文件中的特殊代码片段，用于调用内置或自定义模板。
>
> 它们可以方便地为页面添加专门的内容，或对其版式进行排版。

Trigo 主题提供了若干[自定义 shortcode](https://github.com/FreeCAD/Website/tree/main/themes/trigo/layouts/_shortcodes)，详见下文。

> [!NOTE]
> Hugo 本身也直接提供了一些额外的 shortcode。
>
> 请参阅官方文档中的[内置 Hugo shortcode 列表](https://gohugo.io/content-management/shortcodes/#embedded)。

Shortcode 需要特殊的 `{{</* */>}}` 标签、shortcode 名称以及可选参数。
有些 shortcode 只需一个标签，另一些则需要开始与结束标签，并在其间放置 Markdown 内容。
有些 shortcode 甚至可以嵌套，从而实现复杂的内容与版式。
大多数 shortcode 同时支持命名参数与位置参数。

请阅读下面的示例，了解它们的用途、结构与语法。

## Details

Trigo 的 shortcode，用于显示可折叠的细节块并渲染内部内容。

```html {file="markdown"}
{{</* details summary="细节" >}}

这里是细节块的内容。

支持 **Markdown**。

{{< /details */>}}
```

```html {file="markdown"}
{{</* details summary="点击我展开" open="false" >}}

这部分默认隐藏。

{{< /details */>}}
```

***渲染效果：***

{{< details summary="细节" >}}

这里是细节块的内容。

支持 **Markdown**。

{{< /details >}}

{{< details summary="点击我展开" open="false" >}}

这部分默认隐藏。

{{< /details >}}

***`details` 参数：***

| 位置 | 参数 | 类型 | 默认值 | 可选项 | 示例值 |
| --- | --- | --- | --- | --- | --- |
| 0 | summary | string | "Details" | | "点击我" |
| 1 | open | boolean | `true` | | `false` |
| 2 | name | string | *可选* | | "name" |
| 3 | title | string | *可选* | | "title" |
| 4 | id | string | *可选* | | "id" |
| 5 | css_class | string | *可选* | | CSS 类 |

## Tabs 与 tab

Trigo 的 shortcode，用于在多个选项卡中显示内容。
`tabs` shortcode 通过多个 `tab` shortcode 渲染内部内容。

````html {file="markdown"}
{{</* tabs >}}

  {{< tab label="JSON" >}}
  **JSON**：JavaScript Object Notation（JSON）是一种标准的、基于文本的格式，用于表示结构化数据。
  ```json
  { "hello": "world" }
  ```
  {{< /tab >}}
  {{< tab label="YAML" >}}
  **YAML**：YAML 是一种人类可读的数据序列化语言。
  ```yaml
  hello: world
  ```
  {{< /tab >}}
  {{< tab label="TOML" >}}
  **TOML**：TOML 旨在成为一种最小化的配置文件格式，语义明确、易于阅读。
  ```toml
  hello = "world"
  ```
  {{< /tab >}}

{{< /tabs */>}}
````

***渲染效果：***

{{< tabs >}}
  {{< tab label="JSON" >}}
  **JSON**：JavaScript Object Notation（JSON）是一种标准的、基于文本的格式，用于表示结构化数据。
  ```json
  { "hello": "world" }
  ```
  {{< /tab >}}
  {{< tab label="YAML" >}}
  **YAML**：YAML 是一种人类可读的数据序列化语言。
  ```yaml
  hello: world
  ```
  {{< /tab >}}
  {{< tab label="TOML" >}}
  **TOML**：TOML 旨在成为一种最小化的配置文件格式，语义明确、易于阅读。
  ```toml
  hello = "world"
  ```
  {{< /tab >}}
{{< /tabs >}}

***`tab` 参数：***

| 位置 | 参数 | 类型 | 默认值 | 可选项 | 示例值 |
| --- | --- | --- | --- | --- | --- |
| 0 | label | string | "Tab" | | "选项卡标签" |

## Steps

Trigo 的 shortcode，用于依据标题显示一系列编号步骤。

可以使用 Markdown 属性 `{class="no-step"}` 使某个标题不计为步骤。

> [!IMPORTANT]
> 请注意，此 shortcode **仅适用于 Markdown 内容**。
> 使用 HTML 或其他 shortcode 作为步骤内容可能无法按预期渲染。

```html {file="markdown"}
{{</* steps >}}

## 步骤 1

这是第一步。

### 步骤 2

这是第二步。

#### 步骤小标题 {class="no-step"}

这不会被计为一个步骤。

### 步骤 3

- 项目 1
- 项目 2
- 项目 3

{{< /steps */>}}
```

***渲染效果：***

{{< steps >}}

## 步骤 1

这是第一步。

### 步骤 2

这是第二步。

#### 步骤小标题 {class="no-step"}

这不会被计为一个步骤。

### 步骤 3

- 项目 1
- 项目 2
- 项目 3

{{< /steps >}}

## Tree、branch 与 leaf

Trigo 的 shortcode，用于显示带内部内容/分支/叶子的文件树列表，并支持可选的图标与标签。分支可折叠，可包含嵌套子项（例如分支或叶子）。

```html {file="markdown"}
{{</* tree label="示例" >}}
  {{< branch label="content" >}}
    {{< leaf label="_index.md" >}}
    {{< branch label="docs" state="closed" >}}
      {{< leaf label="_index.md" css_class="accent" >}}
      {{< leaf label="introduction.md" >}}
      {{< leaf label="introduction.fr.md" >}}
    {{< /branch >}}
  {{< /branch >}}
  {{< leaf label="hugo.toml" >}}
{{< /tree */>}}
```

***渲染效果：***

{{< tree label="示例" >}}
  {{< branch label="content" >}}
    {{< leaf label="_index.md" >}}
    {{< branch label="docs" state="closed" >}}
      {{< leaf label="_index.md" css_class="accent" >}}
      {{< leaf label="introduction.md" >}}
      {{< leaf label="introduction.fr.md" >}}
    {{< /branch >}}
  {{< /branch >}}
  {{< leaf label="hugo.toml" >}}
{{< /tree >}}

***`tree` 参数：***

| 位置 | 参数 | 类型 | 默认值 | 可选项 | 示例值 |
| --- | --- | --- | --- | --- | --- |
| 0 | label | string | *可选* | | "树标签" |
| 1 | css_class | string | *可选* | 自定义 CSS 类 | "accent" |

***`branch` 参数：***

| 位置 | 参数 | 类型 | 默认值 | 可选项 | 示例值 |
| --- | --- | --- | --- | --- | --- |
| 0 | label | string | *可选* | | "分支标签" |
| 1 | icon | string | "folder" | "folder"、"document"、"container"、"group"、"part"、"assembly"、"arrow"、"branch"、"fork"、"pr" 或 "versions" | "group" |
| 2 | state | string | "open" | | "state" |
| 3 | css_class | string | *可选* | 自定义 CSS 类 | "accent" |

***`leaf` 参数：***

| 位置 | 参数 | 类型 | 默认值 | 可选项 | 示例值 |
| --- | --- | --- | --- | --- | --- |
| 0 | label | string | *可选* | | "叶子标签" |
| 1 | icon | string | "file" | "file"、"body"、"feature"、"sketch"、"item"、"element"、"leaf"、"commit" | "item" |
| 2 | css_class | string | *可选* | 自定义 CSS 类 | "accent" |

## Carousel

Trigo 的 shortcode，用于显示可拖动、可滚动并支持可选自动播放模式的图片轮播。

请使用 `images`、`path` 或位置参数中的一种来指定图片，不要混用！

通过 `images` 参数列出要使用的图片：

```html {file="markdown"}
{{</* carousel images="1.webp, 2.webp, 3.webp" */>}}
```

指定一个目录路径，使用其中所有图片资源作为轮播内容：

```html {file="markdown"}
{{</* carousel path="path/to/directory" mode="auto" */>}}
```

以位置参数传入图片：

```html {file="markdown"}
{{</* carousel "1.webp" "2.webp" "3.webp" */>}}
```

路径相对于当前页面包。要使用站点 `static` 或 `assets` 目录中的资源，请在路径前加 `/` 斜杠。也支持外部图片 URL。

***渲染效果：***

{{< carousel images="dir/1.webp, dir/2.webp" mode="auto" >}}

***`carousel` 参数：***

| 位置 | 参数 | 类型 | 默认值 | 可选项 | 示例值 |
| --- | --- | --- | --- | --- | --- |
| | 未命名 | string[] | *可选* | | "1.webp" |
| | images | string | *可选* | | "1.webp, 2.webp" |
| | path | string | *可选* | | "path/to/dir" |
| | mode | string | "fixed" | "fixed" 或 "auto" | "auto" |
| | duration | int[ms] | 5000 | | 1000 |

## Compare

Trigo 的 shortcode，用于显示两张叠放的图片，并提供可移动的竖向裁剪分界线。

指定两个图片路径：

```html {file="markdown"}
{{</* compare before="dir/1.webp" after="dir/3.webp" */>}}
```

路径相对于当前页面包。要使用站点 `static` 目录中的资源，请在路径前加 `/` 斜杠。也支持外部图片 URL。

***渲染效果：***

{{< compare before="dir/1.webp" after="dir/3.webp" >}}

***`compare` 参数：***

| 位置 | 参数 | 类型 | 默认值 | 可选项 | 示例值 |
| --- | --- | --- | --- | --- | --- |
| 0 | before（别名：left） | string | **必填** | | "before.webp" |
| 1 | after（别名：right） | string | **必填** | | "after.webp" |

## Canvas

Trigo 的 shortcode，用于显示基于一系列图片的动画画布，支持屏幕、鼠标与键盘控制。

指定包含有序命名图片的目录路径，可选指定动画速度（FPS）与标题。

```html {file="markdown"}
{{</* canvas path="frames-dir" fps=12 title="动画标题" */>}}
```

路径相对于当前页面包。要使用站点 `static` 目录中的资源，请在路径前加 `/` 斜杠。目前不支持（以 URL 定义的）外部资源。帧按文件名字典序排列，例如 `001.webp`、`002.webp`。

***渲染效果：***

{{< canvas path="frames" fps=12 title="按空格键让我动起来！也可以拖动、滚动或使用键盘方向键！" >}}

***`canvas` 参数：***

| 位置 | 参数 | 类型 | 默认值 | 可选项 | 示例值 |
| --- | --- | --- | --- | --- | --- |
| 0 | path | string | **必填** | | "path/to/dir" |
| 1 | fps | int[fps] | 12 | | 1 |
| 2 | title | string | *可选* | | "画布标题" |

## Button

Trigo 的 shortcode，用于把链接显示为带可选图标与文字的可点击按钮。

```html {file="markdown"}
{{</* button url="news" label="按钮文字" icon="time"  */>}}
```

***渲染效果：***

{{< button url="news" label="按钮文字" icon="time" >}}

***`button` 参数：***

| 位置 | 参数 | 类型 | 默认值 | 可选项 | 示例值 |
| --- | --- | --- | --- | --- | --- |
| 0 | url | string | **必填** | | "news" |
| 1 | label | string | *可选* | | "按钮文字" |
| 2 | icon | string | *可选* | | "heart" |
| 3 | css_class | string | *可选* | 自定义 CSS 类 | "accent" |

## Marker

Trigo 的 shortcode，用于添加带可选图标与文字的标记。

```html {file="markdown"}
{{</* marker label="标记文字" icon="heart" */>}}
```

***渲染效果：***

{{< marker label="标记文字" icon="heart" >}}

***`marker` 参数：***

| 位置 | 参数 | 类型 | 默认值 | 可选项 | 示例值 |
| --- | --- | --- | --- | --- | --- |
| 0 | label | string | *可选* | | "标记文字" |
| 1 | icon | string | *可选* | | "heart" |
| 2 | css_class | string | *可选* | 自定义 CSS 类 | "accent" |

## 缩写

Trigo 的 shortcode，用于添加带可选标题的缩写。

```html {file="markdown"}
网页是用 {{</* abbr text="HTML" title="超文本标记语言" */>}} 编写的。
```

***渲染效果：***

网页是用 {{< abbr text="HTML" title="超文本标记语言" >}} 编写的。

***`abbr` 参数：***

| 位置 | 参数 | 类型 | 默认值 | 可选项 | 示例值 |
| --- | --- | --- | --- | --- | --- |
| 0 | text | string | | | "HTML" |
| 1 | title | string | *可选* | | "超文本标记语言" |
| 2 | css_class | string | *可选* | 自定义 CSS 类 | "accent" |

## 键盘快捷键或按键序列

Trigo 的 shortcode，用于添加快捷键或按键序列。

```html {file="markdown"}
按 {{</* kbd key="CTRL+ALT+Delete" */>}} 结束会话。
```

***渲染效果：***

按 {{< kbd key="CTRL+ALT+Delete" >}} 结束会话。

***`kbd` 参数：***

| 位置 | 参数 | 类型 | 默认值 | 可选项 | 示例值 |
| --- | --- | --- | --- | --- | --- |
| 0 | key | string | | | "ABC"、"SHIFT F12" |
| 1 | css_class | string | *可选* | 自定义 CSS 类 | "accent" |

## Git

Trigo 的 shortcode，用于链接到某个 git 提交或拉取请求（分别显示短提交哈希或 #id）。

```html {file="markdown"}
一个 git 提交：{{</* git "https://github.com/FreeCAD/Website/commit/e5820729a081be1ed2ab534fe30149e6dbb5b708" */>}}，

以及一个拉取请求：{{</* git url="https://github.com/FreeCAD/Website/pull/132" */>}}。
```

***渲染效果：***

一个 git 提交：{{< git "https://github.com/FreeCAD/Website/commit/e5820729a081be1ed2ab534fe30149e6dbb5b708" >}}，

以及一个拉取请求：{{< git url="https://github.com/FreeCAD/Website/pull/132" >}}。

***`git` 参数：***

| 位置 | 参数 | 类型 | 默认值 | 可选项 | 示例值 |
| --- | --- | --- | --- | --- | --- |
| 0 | url | string | **必填** | | `https://github.com/FreeCAD/Website/pull/132` |

## PDF

Trigo 的 shortcode，用于显示内嵌的 PDF 文件。

```html {file="markdown"}
{{</* pdf path="https://example.com/sample.pdf" */>}}
```

PDF 文件也可以位于项目目录中，并使用相对路径。

```html {file="markdown"}
{{</* pdf path="path/to/file.pdf" */>}}
```

***渲染效果：***

{{< pdf path="https://upload.wikimedia.org/wikipedia/commons/0/0c/Wikimedia_Commons_web_en.pdf" >}}

***`pdf` 参数：***

| 位置 | 参数 | 类型 | 默认值 | 可选项 | 示例值 |
| --- | --- | --- | --- | --- | --- |
| 0 | path | string | **必填** | | "path/to/file.pdf" |
| 1 | title | string | *可选* | | "我的 PDF 文档" |

## Video

Trigo 的 shortcode，用于显示随附的或外部的视频，支持可选封面与说明文字。

```html {file="markdown"}
{{</* video src="moon.mp4" caption="[月球旅行记（1902）](https://commons.wikimedia.org/wiki/File:Le_Voyage_dans_la_Lune_(1902).webm)" */>}}
```

***渲染效果：***

{{< video src="moon.mp4" caption="[月球旅行记（1902）](https://commons.wikimedia.org/wiki/File:Le_Voyage_dans_la_Lune_(1902).webm)" >}}

***`video` 参数：***

| 位置 | 参数 | 类型 | 默认值 | 可选项 | 示例值 |
| --- | --- | --- | --- | --- | --- |
| 0 | src | string | **必填** | | "path/to/video.mp4" |
| 1 | poster | string | *可选* | | "path/to/poster.webp" |
| 2 | caption | Markdown | *可选* | | "视频说明文字" |

## Peertube

Trigo 的 shortcode，用于嵌入 Peertube 视频。

```html {file="markdown"}
{{</* peertube url="https://toobnix.org/w/5jBegFpNbffA1nhmp32kqR" */>}}
```

可以选择指定开始和/或结束时间。

```html {file="markdown"}
{{</* peertube url="https://toobnix.org/w/5jBegFpNbffA1nhmp32kqR" start="30s" stop="2m15s" */>}}
```

***渲染效果：***

{{< peertube url="https://toobnix.org/w/5jBegFpNbffA1nhmp32kqR" >}}

受支持的参数及其默认值，请参阅 [PeerTube 模板](https://github.com/FreeCAD/Website/blob/main/themes/trigo/layouts/_shortcodes/peertube.html)。

默认情况下，视频以响应式方式显示、懒加载，并允许全屏播放。

## Mastodon

使用 [`toot` shortcode](https://github.com/FreeCAD/Website/blob/main/themes/trigo/layouts/_shortcodes/toot.html) 嵌入公开的 Mastodon 帖子。

## YouTube

Hugo 内置的 shortcode，用于嵌入 YouTube 视频。

```html {file="markdown"}
{{</* youtube id=a9biWv_M8p8 title="我的视频标题" start=30 loading=lazy */>}}
```

***渲染效果：***

{{< youtube id=a9biWv_M8p8 title="我的视频标题" start=30 loading=lazy >}}

更多信息请参阅 [Hugo 的 YouTube shortcode](https://gohugo.io/shortcodes/youtube/)。

## Vimeo

Hugo 内置的 shortcode，用于嵌入 Vimeo 视频。

```html {file="markdown"}
{{</* vimeo id=19899678 loading=lazy title="仓鸮" */>}}
```

***渲染效果：***

{{< vimeo id=19899678 loading=lazy title="仓鸮" >}}

更多信息请参阅 [Hugo 的 Vimeo shortcode](https://gohugo.io/shortcodes/vimeo/)。

## Card

Trigo 的 shortcode，用于显示一个或多个内部 RegularPage、Section 或特定分类法 Term 卡片。对于指定了 `number` 的 Section 或 Term，将使用其各自的子页面而不是列表页。
若未嵌套在其他 shortcode 中，卡片外面会渲染一个整宽布局块。

```html {file="markdown"}
{{</* card path="dev" number=3 css_class="gradient" */>}}
```

***渲染效果：***

{{< card path="dev" number=3 css_class="gradient" >}}

***`card` 参数：***

| 位置 | 参数 | 类型 | 默认值 | 可选项 | 示例值 |
| --- | --- | --- | --- | --- | --- |
| 0 | path | string | **必填** | | "news" |
| 1 | number | int | *可选* | | 3 |
| 2 | sort | string | *可选* | date、weight、title、linktitle、publishdate、lastmod、length | "date" |
| 3 | reverse | boolean | `false` | | `true` |
| 4 | css_class | string | *可选* | 自定义 CSS 类 | "gradient" |

## Block 与 group

Trigo 的 shortcode，用于显示带自定义内部内容的整宽布局块容器。

使用 `{{</* group */>}}` shortcode 在块内把相关内容嵌套分组为纵向列。

```html {file="markdown"}
{{</* block title="我的标题" css_class="section" */>}}

{{</* group */>}}

这是 `block` 与 `group` shortcode 标签之间的 **Markdown** *内容*。

| 格式 | 语法 | 输出示例 |
| ----------- | --------------- | ------------------------ |
| 粗体 | `**粗体**` | 某段**粗体**文字 |
| 斜体 | `*斜体*` | 某段*斜体*文字 |
| 标记 | `==标记==` | 某段==已标记==文字。 |
| 删除线 | `~~删除线~~` | 某段~~删除线~~文字 |
| 插入 | `++插入++` | 某段 ++插入++ 文字 |
| 下标 | `~下标~` | 某段 ~下标~ 文字。 |
| 上标 | `^上标^` | 某段 ^上标^ 文字。 |

> [!TIP]
> - 也可以添加图片等其他内容与其他 shortcode
> - 每个独立的 HTML 块级元素（例如标题、段落、图、列表、引用）构成一个"子块"，并创建自己的纵向布局。
> - 使用 `group` shortcode 将它们纵向分组并控制排布。

{{</* button url="https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Block_and_inline_layout" label="参考：常规流中的块级与行内布局" icon="tip" */>}}

{{</* /group */>}}

![](symbol.svg)

{{</* /block */>}}
```

***渲染效果：***

{{< block title="我的标题" css_class="section" >}}

{{< group >}}

这是 `block` 与 `group` shortcode 标签之间的 **Markdown** *内容*。

| 格式 | 语法 | 输出示例 |
| ----------- | --------------- | ------------------------ |
| 粗体 | `**粗体**` | 某段**粗体**文字 |
| 斜体 | `*斜体*` | 某段*斜体*文字 |
| 标记 | `==标记==` | 某段==已标记==文字。 |
| 删除线 | `~~删除线~~` | 某段~~删除线~~文字 |
| 插入 | `++插入++` | 某段 ++插入++ 文字 |
| 下标 | `~下标~` | 某段 ~下标~ 文字。 |
| 上标 | `^上标^` | 某段 ^上标^ 文字。 |

> [!TIP]
> - 也可以添加图片等其他内容与其他 shortcode
> - 每个独立的 HTML 块级元素（例如标题、段落、图、列表、引用）构成一个"子块"，并创建自己的纵向布局。
> - 使用 `group` shortcode 将它们纵向分组并控制排布。

{{< button url="https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Block_and_inline_layout" label="参考：常规流中的块级与行内布局" icon="tip" >}}

{{< /group >}}

![](symbol.svg)

{{< /block >}}

***`block` 参数：***

| 位置 | 参数 | 类型 | 默认值 | 可选项 | 示例值 |
| --- | --- | --- | --- | --- | --- |
| 0 | content | string | `InnerDeindent` | | 注：把 **Markdown** *内容*放在 block 标签内 |
| 1 | title | string | *可选* | | "块标题" |
| 2 | css_class | string | *可选* | 自定义 CSS 类 | "section" |
| 3 | title_class | string | *可选* | 自定义 CSS 类 | "accent" |
| 4 | content_class | string | *可选* | 自定义 CSS 类 | "accent" |

***`group` 参数：***

| 位置 | 参数 | 类型 | 默认值 | 可选项 | 示例值 |
| --- | --- | --- | --- | --- | --- |
| 0 | content | string | `InnerDeindent` | | 注：把 **Markdown** *内容*放在 group 标签内 |
| 1 | css_class | string | *可选* | 自定义 CSS 类 | "accent" |
