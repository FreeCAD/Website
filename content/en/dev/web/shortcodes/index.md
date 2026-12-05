---
title: Shortcodes
description: Bundled Trigo Theme and Hugo shortcodes to enhance content.
weight: 5
---

> Shortcodes are special code snippets inside your Markdown content files calling built-in or custom templates.
>
> They allow to add specialized content to pages or format their layout with ease.

The examples below use the website’s [Trigo shortcode templates](https://github.com/FreeCAD/Website/tree/main/themes/trigo/layouts/_shortcodes). Each template defines its accepted arguments and defaults.

> [!NOTE]
> Additional shortcodes are also provided directly by Hugo.
>
> See the [built-in Hugo shortcodes list](https://gohugo.io/content-management/shortcodes/#embedded) on its official documentation.

Shortcodes require the special `{{</* */>}}` tags, the shortcode name and optional arguments.
Some shortcodes only require one tag, while others need both opening and closing tags with Markdown content in-between.
Some shortcodes can even be nested, allowing for complex content and layout.
Most shortcodes support both named and positional arguments.

See the examples below to understand their use cases, structure, and syntax.

## Details

Trigo shortcode to display a collapsible detail block and renders inner content.

```html {file="markdown"}
{{</* details summary="Details" >}}

This is the content of the details.

Markdown is **supported**.

{{< /details */>}}
```

```html {file="markdown"}
{{</* details summary="Click me to reveal" open="false" >}}

This will be hidden by default.

{{< /details */>}}
```

***How it renders:***

{{< details summary="Details" >}}

This is the content of the details.

Markdown is **supported**.

{{< /details >}}

{{< details summary="Click me to reveal" open="false" >}}

This will be hidden by default.

{{< /details >}}

***`details` arguments:***

| Position | Argument| Type | Default | Options | Example value |
| --- | --- | --- | --- | --- | --- |
| 0 | summary | string | "Details" | | "Click me" |
| 1 | open | boolean | `true` | | `false` |
| 2 | name | string | *optional* | | "name" |
| 3 | title | string | *optional* | | "title" |
| 4 | id | string | *optional* | | "id" |
| 5 | css_class | string | *optional* | | CSS class |

## Tabs and tab

Trigo shortcode to display content in multiple tabs.
The `tabs` shortcode renders the inner content with multiple `tab` shortcodes.

````html {file="markdown"}
{{</* tabs >}}

  {{< tab label="JSON" >}}
  **JSON**: JavaScript Object Notation (JSON) is a standard text-based format for representing structured data.
  ```json
  { "hello": "world" }
  ```
  {{< /tab >}}
  {{< tab label="YAML" >}}
  **YAML**: YAML is a human-readable data serialization language.
  ```yaml
  hello: world
  ```
  {{< /tab >}}
  {{< tab label="TOML" >}}
  **TOML**: TOML aims to be a minimal configuration file format that's easy to read due to obvious semantics.
  ```toml
  hello = "world"
  ```
  {{< /tab >}}

{{< /tabs */>}}
````

***How it renders:***

{{< tabs >}}
  {{< tab label="JSON" >}}
  **JSON**: JavaScript Object Notation (JSON) is a standard text-based format for representing structured data.
  ```json
  { "hello": "world" }
  ```
  {{< /tab >}}
  {{< tab label="YAML" >}}
  **YAML**: YAML is a human-readable data serialization language.
  ```yaml
  hello: world
  ```
  {{< /tab >}}
  {{< tab label="TOML" >}}
  **TOML**: TOML aims to be a minimal configuration file format that's easy to read due to obvious semantics.
  ```toml
  hello = "world"
  ```
  {{< /tab >}}
{{< /tabs >}}

***`tab` arguments:***

| Position | Argument| Type | Default | Options | Example value |
| --- | --- | --- | --- | --- | --- |
| 0 | label | string | "Tab" | | "Tab label" |

## Steps

Trigo shortcode to display a series of numbered steps based on headings.

You can use the Markdown attribute `{class="no-step"}` to prevent a heading from being counted as a step.

> [!IMPORTANT]
> Please note that this shortcode is intended **for Markdown content only**.
> HTML or other shortcodes as step content may not render as expected.

```html {file="markdown"}
{{</* steps >}}

## Step 1

This is the first step.

### Step 2

This is the second step.

#### Step subheading {class="no-step"}

This will not be counted as a step.

### Step 3

- Item 1
- Item 2
- Item 3

{{< /steps */>}}
```

***How it renders:***

{{< steps >}}

## Step 1

This is the first step.

### Step 2

This is the second step.

#### Step subheading {class="no-step"}

This will not be counted as a step.

### Step 3

- Item 1
- Item 2
- Item 3

{{< /steps >}}

## Tree, branch and leaf

Trigo shortcode to display a filetree list with inner content/branches/leaves and optional icon and label. Branches are collapsible with nested children (e.g. branches or leaves).

```html {file="markdown"}
{{</* tree label="example" >}}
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

***How it renders:***

{{< tree label="example" >}}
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

***`tree` arguments:***

| Position | Argument| Type | Default | Options | Example value |
| --- | --- | --- | --- | --- | --- |
| 0 | label | string | *optional* | | "Tree label" |
| 1 | css_class | string | *optional* | custom CSS classes | "accent" |

***`branch` arguments:***

| Position | Argument| Type | Default | Options | Example value |
| --- | --- | --- | --- | --- | --- |
| 0 | label | string | *optional* | | "Branch label" |
| 1 | icon | string | "folder" | "folder", "document", "container", "group", "part", "assembly", "arrow", "branch", "fork", "pr", or "versions" | "group" |
| 2 | state | string | "open" | | "state" |
| 3 | css_class | string | *optional* | custom CSS classes | "accent" |

***`leaf` arguments:***

| Position | Argument| Type | Default | Options | Example value |
| --- | --- | --- | --- | --- | --- |
| 0 | label | string | *optional* | | "Leaf label" |
| 1 | icon | string | "file" | "file", "body", "feature", "sketch", "item", "element", "leaf", "commit" | "item" |
| 2 | css_class | string | *optional* | custom CSS classes | "accent" |

## Carousel

Trigo shortcode to display a carousel of images with drag, scroll support and optional automatic mode.

Use either `images`, `path` or positional image arguments. Do not combine them!

List of images to use with an `images` parameter:

```html {file="markdown"}
{{</* carousel images="1.webp, 2.webp, 3.webp" */>}}
```

Directory path where all image resources are used for the carousel:

```html {file="markdown"}
{{</* carousel path="path/to/directory" mode="auto" */>}}
```

Images as positional arguments:

```html {file="markdown"}
{{</* carousel "1.webp" "2.webp" "3.webp" */>}}
```

The path is relative to the current page bundle. To use resources in the `static` or `assets` directories of the site, prefix the path with a `/` slash. External image URLs are also supported.

***How it renders:***

{{< carousel images="dir/1.webp, dir/2.webp" mode="auto" >}}

***`carousel` arguments:***

| Position | Argument| Type | Default | Options | Example value |
| --- | --- | --- | --- | --- | --- |
| | unnamed | string[] | *optional* | | "1.webp" |
| | images | string | *optional* | | "1.webp, 2.webp" |
| | path | string | *optional* | | "path/to/dir" |
| | mode | string | "fixed" | "fixed" or "auto" | "auto" |
| | duration | int[ms] | 5000 | | 1000 |

## Compare

Trigo shortcode to display two stacked images with a movable vertical clipping path.

Specify two image paths:

```html {file="markdown"}
{{</* compare before="dir/1.webp" after="dir/3.webp" */>}}
```

The path is relative to the current page bundle. To use resources in the `static` directory of the site, prefix the path with a `/` slash. External image URLs are also supported.

***How it renders:***

{{< compare before="dir/1.webp" after="dir/3.webp" >}}

***`compare` arguments:***

| Position | Argument| Type | Default | Options | Example value |
| --- | --- | --- | --- | --- | --- |
| 0 | before (alias: left) | string | **required** | | "before.webp" |
| 1 | after (alias: right) | string | **required** | | "after.webp" |

## Canvas

Trigo shortcode to display an animated canvas based on a sequence of images with screen, mouse and keyboard controls.

Specify a directory path with the sequence of named images, optionally the animation speed as FPS and a title.

```html {file="markdown"}
{{</* canvas path="frames-dir" fps=12 title="Animation title" */>}}
```

The path is relative to the current page bundle. To use resources in the `static` directory of the site, prefix the path with a `/` slash. External resources (defined from a URL) are not supported at this time. Frames are ordered lexicographically by filename, e.g. `001.webp`, `002.webp`.

***How it renders:***

{{< canvas path="frames" fps=12 title="Press spacebar to animate me! Or grab, scroll and use keyboard arrows too!" >}}

***`canvas` arguments:***

| Position | Argument| Type | Default | Options | Example value |
| --- | --- | --- | --- | --- | --- |
| 0 | path | string | **required** | | "path/to/dir" |
| 1 | fps | int[fps] | 12 | | 1 |
| 2 | title | string | *optional* | | "Canvas title" |

## Button

Trigo shortcode to add a link as a clickable button with optional icon and label.

```html {file="markdown"}
{{</* button url="news" label="Button label" icon="time"  */>}}
```

***How it renders:***

{{< button url="news" label="Button label" icon="time" >}}

***`button` arguments:***

| Position | Argument| Type | Default | Options | Example value |
| --- | --- | --- | --- | --- | --- |
| 0 | url | string | **required** | | "news" |
| 1 | label | string | *optional* | | "Button label" |
| 2 | icon | string | *optional* | | "heart" |
| 3 | css_class | string | *optional* | custom CSS classes | "accent" |

## Marker

Trigo shortcode to add a marker with optional icon and label.

```html {file="markdown"}
{{</* marker label="Marker label" icon="heart" */>}}
```

***How it renders:***

{{< marker label="Marker label" icon="heart" >}}

***`marker` arguments:***

| Position | Argument| Type | Default | Options | Example value |
| --- | --- | --- | --- | --- | --- |
| 0 | label | string | *optional* | | "Marker label" |
| 1 | icon | string | *optional* | | "heart" |
| 2 | css_class | string | *optional* | custom CSS classes | "accent" |

## Abbreviation

Trigo shortcode to add an abbreviation with optional title.

```html {file="markdown"}
Web pages are written in {{</* abbr text="HTML" title="HyperText Markup Language" */>}}.
```

***How it renders:***

Web pages are written in {{< abbr text="HTML" title="HyperText Markup Language" >}}.

***`abbr` arguments:***

| Position | Argument| Type | Default | Options | Example value |
| --- | --- | --- | --- | --- | --- |
| 0 | text | string | | | "HTML" |
| 1 | title | string | *optional* | | "HyperText Markup Language" |
| 2 | css_class | string | *optional* | custom CSS classes | "accent" |

## Keyboard shortcut or key sequence

Trigo shortcode to add a keyboard shortcut or key sequence.

```html {file="markdown"}
Press {{</* kbd key="CTRL+ALT+Delete" */>}} to end the session.
```

***How it renders:***

Press {{< kbd key="CTRL+ALT+Delete" >}} to end the session.

***`kbd` arguments:***

| Position | Argument| Type | Default | Options | Example value |
| --- | --- | --- | --- | --- | --- |
| 0 | key | string | | | "ABC", "SHIFT F12" |
| 1 | css_class | string | *optional* | custom CSS classes | "accent" |

## Git

Trigo shortcode to link to a git commit or pull request (short commit hash or #id respectively).

```html {file="markdown"}
A git commit: {{</* git "https://github.com/FreeCAD/Website/commit/e5820729a081be1ed2ab534fe30149e6dbb5b708" */>}},

and a pull request: {{</* git url="https://github.com/FreeCAD/Website/pull/132" */>}}.
```

***How it renders:***

A commit: {{< git "https://github.com/FreeCAD/Website/commit/e5820729a081be1ed2ab534fe30149e6dbb5b708" >}},

and a pull request: {{< git url="https://github.com/FreeCAD/Website/pull/132" >}}.

***`git` arguments:***

| Position | Argument| Type | Default | Options | Example value |
| --- | --- | --- | --- | --- | --- |
| 0 | url | string | **required** | | `https://github.com/FreeCAD/Website/pull/132` |

## PDF

Trigo shortcode to display an embedded PDF file.

```html {file="markdown"}
{{</* pdf path="https://example.com/sample.pdf" */>}}
```

The PDF file can also be located in the project directory and use the relative path.

```html {file="markdown"}
{{</* pdf path="path/to/file.pdf" */>}}
```

***How it renders:***

{{< pdf path="https://upload.wikimedia.org/wikipedia/commons/0/0c/Wikimedia_Commons_web_en.pdf" >}}

***`pdf` arguments:***

| Position | Argument| Type | Default | Options | Example value |
| --- | --- | --- | --- | --- | --- |
| 0 | path | string | **required** | | "path/to/file.pdf" |
| 1 | title | string | *optional* | | "My PDF document" |

## Video

Trigo shortcode to display a bundled or external video with optional poster and caption.

```html {file="markdown"}
{{</* video src="moon.mp4" caption="[A Trip to the Moon (1902)](https://commons.wikimedia.org/wiki/File:Le_Voyage_dans_la_Lune_(1902).webm)" */>}}
```

***How it renders:***

{{< video src="moon.mp4" caption="[A Trip to the Moon (1902)](https://commons.wikimedia.org/wiki/File:Le_Voyage_dans_la_Lune_(1902).webm)" >}}

***`video` arguments:***

| Position | Argument| Type | Default | Options | Example value |
| --- | --- | --- | --- | --- | --- |
| 0 | src | string | **required** | | "path/to/video.mp4" |
| 1 | poster | string | *optional* | | "path/to/poster.webp" |
| 2 | caption | Markdown | *optional* | | "A video caption" |

## Peertube

Trigo shortcode to embed a Peertube video.

```html {file="markdown"}
{{</* peertube url="https://toobnix.org/w/5jBegFpNbffA1nhmp32kqR" */>}}
```

You can optionally specify a start and/or stop time.

```html {file="markdown"}
{{</* peertube url="https://toobnix.org/w/5jBegFpNbffA1nhmp32kqR" start="30s" stop="2m15s" */>}}
```

***How it renders:***

{{< peertube url="https://toobnix.org/w/5jBegFpNbffA1nhmp32kqR" >}}

Use the video URL as the first positional argument or supply named arguments as shown above. Playback options such as `start`, `stop`, `width`, and `autoplay` use named arguments. The [PeerTube template](https://github.com/FreeCAD/Website/blob/main/themes/trigo/layouts/_shortcodes/peertube.html) lists all options and their defaults.

## Mastodon

Use `toot` with a public post URL to embed the post. The template fetches the post when Hugo builds the site. See the [Mastodon template](https://github.com/FreeCAD/Website/blob/main/themes/trigo/layouts/_shortcodes/toot.html) for the expected URL format and the optional preview card.

## YouTube

Hugo built-in shortcode to embed a YouTube video.

```html {file="markdown"}
{{</* youtube id=a9biWv_M8p8 title="My video title" start=30 loading=lazy */>}}
```

***How it renders:***

{{< youtube id=a9biWv_M8p8 title="My video title" start=30 loading=lazy >}}

For more information, see [Hugo's YouTube shortcode](https://gohugo.io/shortcodes/youtube/).

## Vimeo

Hugo built-in shortcode to embed a Vimeo video.

```html {file="markdown"}
{{</* vimeo id=19899678 loading=lazy title="Barn Owl" */>}}
```

***How it renders:***

{{< vimeo id=19899678 loading=lazy title="Barn Owl" >}}

For more information, see [Hugo's Vimeo shortcode](https://gohugo.io/shortcodes/vimeo/).

## Card

Trigo shortcode to display one or more internal RegularPage, Section, or specific taxonomy Term cards. For Sections or Terms with a `number` specified, their respective children Pages are used instead of the list Page.
If not nested in another shortcode, a full-width layout block is rendered around the cards.

```html {file="markdown"}
{{</* card path="dev" number=3 css_class="gradient" */>}}
```

***How it renders:***

{{< card path="dev" number=3 css_class="gradient" >}}

***`card` arguments:***

| Position | Argument| Type | Default | Options | Example value |
| --- | --- | --- | --- | --- | --- |
| 0 | path | string | **required** | | "news" |
| 1 | number | int | *optional* | | 3 |
| 2 | sort | string | *optional* | date, weight, title, linktitle, publishdate, lastmod, length | "date" |
| 3 | reverse | boolean | `false` | | `true` |
| 4 | css_class | string | *optional* | custom CSS classes | "gradient" |

## Block and group

Trigo shortcode to display a full-width layout block container with custom inner content.

Use the `{{</* group */>}}` shortcode to nest and group related content into vertical columns within a block.

```html {file="markdown"}
{{</* block title="My Title" css_class="section" */>}}

{{</* group */>}}

This is **Markdown** *content* between `block` and `group` shortcode tags.

| Format      | Syntax          | Example output           |
| ----------- | --------------- | ------------------------ |
| Bold        | `**bold**`      | Some **bold** text       |
| Italic      | `*italic*`      | Some *italic* text       |
| Mark        | `==mark==`      | Some ==marked== text.    |
| Deleted     | `~~deleted~~`   | Some ~~deleted~~ text    |
| Inserted    | `++inserted++`  | Some ++inserted++ text   |
| Subscript   | `~subscript~`   | Some ~subscript~ text.   |
| Superscript | `^superscript^` | Some ^superscript^ text. |

> [!TIP]
> - Content such as images and other shortcodes can be added as well
> - Each individual HTML block-level element (e.g. heading, paragraph, figure, list, quote) form a "sub-block" and creates its own vertical layout.
> - Use the `group` shortcode to group them vertically and control the flow.

{{</* button url="https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Block_and_inline_layout" label="Reference: Block and inline layout in normal flow" icon="tip" */>}}

{{</* /group */>}}

![](symbol.svg)

{{</* /block */>}}
```

***How it renders:***

{{< block title="My Title" css_class="section" >}}

{{< group >}}

This is **Markdown** *content* between `block` and `group` shortcode tags.

| Format      | Syntax          | Example output           |
| ----------- | --------------- | ------------------------ |
| Bold        | `**bold**`      | Some **bold** text       |
| Italic      | `*italic*`      | Some *italic* text       |
| Mark        | `==mark==`      | Some ==marked== text.    |
| Deleted     | `~~deleted~~`   | Some ~~deleted~~ text    |
| Inserted    | `++inserted++`  | Some ++inserted++ text   |
| Subscript   | `~subscript~`   | Some ~subscript~ text.   |
| Superscript | `^superscript^` | Some ^superscript^ text. |

> [!TIP]
> - Content such as images and other shortcodes can be added as well
> - Each individual HTML block-level element (e.g. heading, paragraph, figure, list, quote) form a "sub-block" and creates its own vertical layout.
> - Use the `group` shortcode to group them vertically and control the flow.

{{< button url="https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Block_and_inline_layout" label="Reference: Block and inline layout in normal flow" icon="tip" >}}

{{< /group >}}

![](symbol.svg)

{{< /block >}}

***`block` arguments:***

| Position | Argument| Type | Default | Options | Example value |
| --- | --- | --- | --- | --- | --- |
| 0 | content | string | `InnerDeindent` | | Note: Place **Markdown** *content* inside block tags |
| 1 | title | string | *optional* | | "Block title" |
| 2 | css_class | string | *optional* | custom CSS classes | "section" |
| 3 | title_class | string | *optional* | custom CSS classes | "accent" |
| 4 | content_class | string | *optional* | custom CSS classes | "accent" |

***`group` arguments:***

| Position | Argument| Type | Default | Options | Example value |
| --- | --- | --- | --- | --- | --- |
| 0 | content | string | `InnerDeindent` | | Note: Place **Markdown** *content* inside group tags |
| 1 | css_class | string | *optional* | custom CSS classes | "accent" |
