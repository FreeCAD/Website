---
title: Markdown 语法指南
description: 如何使用基本的 Markdown 语法与格式。
weight: 4
---

Hugo 支持 [Markdown](https://zh.wikipedia.org/wiki/Markdown) 语法，用于设置文本格式、创建列表等。

本文给出 Hugo 内容文件中可用的基本 Markdown 语法示例，以及它在当前主题下的渲染效果。

## 标题

```text {file=Markdown}
# 一级标题
## 二级标题
### 三级标题
#### 四级标题
##### 五级标题
###### 六级标题

### 带自定义类的标题 {class="accent"}

### 带自定义 id 的标题 {#custom-id}
```

***渲染效果：***

# 一级标题
## 二级标题
### 三级标题
#### 四级标题
##### 五级标题
###### 六级标题

### 带自定义类的标题 {class="accent"}

### 带自定义 id 的标题 {#custom-id}

## 强调

```text {file=Markdown}
*这段文字为斜体*
_这段文字也是斜体_

**这段文字为粗体**
__这段文字也是粗体__

_你可以 **组合** 使用_
```

***渲染效果：***

*这段文字为斜体*

_这段文字也是斜体_

**这段文字为粗体**

__这段文字也是粗体__

_你可以 **组合** 使用_

## 列表

### 无序列表

```text {file=Markdown}
- 项目 1
- 项目 2
  - 项目 2a
  - 项目 2b
```

***渲染效果：***

- 项目 1
- 项目 2
  - 项目 2a
  - 项目 2b

### 有序列表

```text {file=Markdown}
1. 项目 1
2. 项目 2
3. 项目 3
   1. 项目 3a
   2. 项目 3b
```

***渲染效果：***

1. 项目 1
2. 项目 2
3. 项目 3
   1. 项目 3a
   2. 项目 3b

### 任务列表

```text {file=Markdown}
- [x] 编写文档
- [ ] 评审代码
- [ ] 部署改动
```

***渲染效果：***

- [x] 编写文档
- [ ] 评审代码
- [ ] 部署改动

### 定义列表

```text {file=Markdown}
第一个术语
: 这是第一个术语的定义。

第二个术语
: 这是第二个术语的定义。
```

***渲染效果：***

第一个术语
: 这是第一个术语的定义。

第二个术语
: 这是第二个术语的定义。

## 图片

```text {file=Markdown}
![](symbol.svg)
```

***渲染效果：***

![](symbol.svg)

带说明文字：

```text {file=Markdown}
![替代文本](PartDesign.webp "说明文字")
```

***渲染效果：***

![替代文本](PartDesign.webp "说明文字")

点击图片会打开放大视图。若要为某张图片（例如装饰性图标）禁用这一行为，可在其下一行添加 `{popover=false}` 属性：

```text {file=Markdown}
![](symbol.svg)
{popover=false}
```

***渲染效果：***

![](symbol.svg)
{popover=false}

如需更高级的功能，可使用 Hugo 内置的 [Figure shortcode](https://gohugo.io/shortcodes/figure/)。

## 链接

```text {file=Markdown}
[Hugo](https://gohugo.io)

[新闻章节](news)

[标题 ID](#custom-id)
```

***渲染效果：***

[Hugo](https://gohugo.io)

[新闻章节](news)

[标题 ID](#custom-id)

## 文本样式

| 格式 | 语法 | 输出示例 |
| ----------- | --------------- | ------------------------ |
| 粗体 | `**粗体**` | 某段**粗体**文字 |
| 斜体 | `*斜体*` | 某段*斜体*文字 |
| 标记 | `==标记==` | 某段==已标记==文字。 |
| 删除线 | `~~删除线~~` | 某段~~删除线~~文字 |
| 插入 | `++插入++` | 某段 ++插入++ 文字 |
| 下标 | `~下标~` | 某段 ~下标~ 文字。 |
| 上标 | `^上标^` | 某段 ^上标^ 文字。 |

## 引用块

```text {file=Markdown}
> 正如牛顿所说：
>
> 如果说我看得更远，那是因为我站在巨人的肩膀上。
```

***渲染效果：***

> 正如牛顿所说：
>
> 如果说我看得更远，那是因为我站在巨人的肩膀上。

### 带署名的引用块

```text {file=Markdown}
> 不要通过共享内存来通信，而要通过通信来共享内存。
> — <cite>Rob Pike[^1]</cite>

[^1]: 以上引文摘自 Rob Pike 在 2015 年 11 月 18 日 Gopherfest 上的[演讲](https://www.youtube.com/watch?v=PAAkCSZUG1c)。
```

```text {file=Markdown}
> 程序首先是写给人读的，只是顺带让机器执行。
{cite="https://web.mit.edu/6.001/6.037/sicp.pdf" caption="**Harold Abelson 与 Gerald Jay Sussman**，*计算机程序的构造和解释*"}
```

***渲染效果：***

> 不要通过共享内存来通信，而要通过通信来共享内存。
>
> — <cite>Rob Pike[^1]</cite>

[^1]: 以上引文摘自 Rob Pike 在 2015 年 11 月 18 日 Gopherfest 上的[演讲](https://www.youtube.com/watch?v=PAAkCSZUG1c)。

> 程序首先是写给人读的，只是顺带让机器执行。
{cite="https://web.mit.edu/6.001/6.037/sicp.pdf" caption="**Harold Abelson 与 Gerald Jay Sussman**，*计算机程序的构造和解释*"}

## 行内代码

```text {file=Markdown}
行内 `代码` 两侧带有 `反引号`。
```

***渲染效果：***

行内 `代码` 两侧带有 `反引号`。

## 代码块

Hugo 使用 [Chroma](https://github.com/alecthomas/chroma)，这是一个用 Go 编写的通用语法高亮器。

### 语言语法高亮

要设置语言，在反引号后添加语言简称：

````markdown {file=Markdown}
```python
def hello():
    print("Hello World!")
```
````

````markdown {file=Markdown}
```go
func main() {
    fmt.Println("Hello World!")
}
```
````

***渲染效果：***

```python
def hello():
    print("Hello World!")
```

```go
func main() {
    fmt.Println("Hello World!")
}
```

受支持的语言及其名称列表，请参阅 [Chroma 文档](https://github.com/alecthomas/chroma#supported-languages)。

### 行号

要显示行号，将 `linenos` 属性设为 `inline`，并可选择用 `linenostart` 指定起始行号：

````text {file=Markdown}
```python {linenos=inline,linenostart=42}
def hello():
    print("Hello World!")
```
````

````text {file=Markdown}
```html {linenos=inline}
<!DOCTYPE html>
<html lang="en">
    <head>
        <meta charset="utf-8" />
        <title>Example HTML5 Document</title>
        <meta name="description" content="Basic Markdown syntax.">
    </head>
    <body>
        <p>Test</p>
    </body>
</html>
```
````

***渲染效果：***

```python {linenos=inline,linenostart=42}
def hello():
    print("Hello World!")
```

```html {linenos=inline}
<!DOCTYPE html>
<html lang="en">
    <head>
        <meta charset="utf-8" />
        <title>Example HTML5 Document</title>
        <meta name="description" content="Basic Markdown syntax.">
    </head>
    <body>
        <p>Test</p>
    </body>
</html>
```

### 文件名

要为代码块添加文件名、URL 或标题，设置 `file` 属性：

````text {file="Markdown"}
```python {file="hello.py"}
def hello():
    print("Hello World!")
```
````

***渲染效果：***

```python {file="hello.py"}
def hello():
    print("Hello World!")
```

### 高亮行

要高亮特定行，将 `hl_lines` 属性设为一个行号列表：

````text {file="Markdown"}
```python {linenos=inline,linenostart=1,hl_lines=[2,"4-5"],file="hello.py"}
def hello():
    print("Hello World!")

def main():
    hello()
```
````

***渲染效果：***

```python {linenos=inline,linenostart=1,hl_lines=[2,"4-5"],file="hello.py"}
def hello():
    print("Hello World!")

def main():
    hello()
```

## 表格

```text {file=Markdown}
| 语法    | 说明 |
| --------- | ----------- |
| 表头    | 标题       |
| 段落 | 文本        |
```

***渲染效果：***

| 语法    | 说明 |
| --------- | ----------- |
| 表头    | 标题       |
| 段落 | 文本        |

### 表格内的行内 Markdown 与对齐方式

```text {file=Markdown}
| 斜体   | 粗体     | 代码   |
| :-------- | :------: | -----: |
| *斜体* | **粗体** | `代码` |
```

***渲染效果：***

| 斜体   | 粗体     | 代码   |
| :-------- | :------: | -----: |
| *斜体* | **粗体** | `代码` |

## 提示块

提示块（Alerts）是基于引用块语法的 Markdown 扩展，可用于强调关键信息。
支持 [GitHub 风格的提示块](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#alerts)。

参见[主题的提示块模板](https://github.com/FreeCAD/Website/blob/main/themes/trigo/layouts/_markup/render-blockquote.html)。

```text {file=Markdown}
> [!NOTE]
> 用户应当了解的有用信息，即使只是快速浏览内容时也应知晓。

> [!TIP]
> 关于如何做得更好或更轻松的建议。

> [!IMPORTANT]
> 用户达成目标所需的关键信息。

> [!WARNING]
> 需要用户立即关注以避免问题的紧急信息。

> [!CAUTION]
> 就某些操作的风险或负面后果给出提醒。
```

***渲染效果：***

> [!NOTE]
> 用户应当了解的有用信息，即使只是快速浏览内容时也应知晓。

> [!TIP]
> 关于如何做得更好或更轻松的建议。

> [!IMPORTANT]
> 用户达成目标所需的关键信息。

> [!WARNING]
> 需要用户立即关注以避免问题的紧急信息。

> [!CAUTION]
> 就某些操作的风险或负面后果给出提醒。

## 配置

Hugo 使用 [Goldmark](https://github.com/yuin/goldmark) 解析 Markdown。
Markdown 渲染可在 `hugo.yaml` 的 `markup.goldmark` 下配置。
参见[网站 markup 设置](https://github.com/FreeCAD/Website/blob/main/config/_default/hugo.yaml)与 [Hugo markup 配置](https://gohugo.io/configuration/markup/)。

## 学习资源

- [Markdown 语法指南](https://www.markdownguide.org/basic-syntax/)
- [Markdown 速查表](https://github.com/adam-p/markdown-here/wiki/Markdown-Cheatsheet)
- [Markdown 教程](https://www.markdowntutorial.com/)
- [Markdown 参考](https://commonmark.org/help/)
- [Hugo Markdown](https://gohugo.io/content-management/formats/#markdown)
