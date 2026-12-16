---
title: 网站简介
description: 参与 FreeCAD 网站的建设。
weight: 1
---

## 贡献

始终欢迎贡献！

[FreeCAD 网站源码](https://github.com/FreeCAD/Website)与 FreeCAD 软件一样，可自由访问、开放透明。

为网站做贡献时请记住，它是 FreeCAD 组织与社区对外的门面。重大改动必须事先通过常规沟通渠道讨论（例如 [GitHub](https://github.com/FreeCAD/Website/issues)、[Matrix 聊天](https://matrix.to/#/#FreeCAD_FreeCAD:gitter.im)、[论坛](https://forum.freecad.org/)）。任何时候都必须遵守 [FreeCAD 行为准则](https://github.com/FreeCAD/Website/blob/main/CODE_OF_CONDUCT.md)。另请阅读[指南](guidelines)。

各类贡献都受欢迎：内容、翻译、缺陷修复、主题改进、测试、文档、缺陷报告等等……视范围而定，建议具备 Git、Markdown、HTML、CSS、Javascript、YAML/JSON 与 Hugo 模板语法的基本知识。提交拉取请求前，请先创建合适的[功能提案 issue](https://github.com/FreeCAD/Website/issues/new/choose) 来讨论重大改动。同时使用相应的[拉取请求模板](https://github.com/FreeCAD/Website/tree/main/.github/PULL_REQUEST_TEMPLATE)，并确保指定了评审者。

报告缺陷时，请使用提供的 [issue](https://github.com/FreeCAD/Website/issues/new/choose) 模板。

谢谢！

## 网站生态

- [FreeCAD 网站](https://www.freecad.org/)及其[源码](https://github.com/FreeCAD/Website)
- [FreeCAD 软件源码](https://github.com/FreeCAD/FreeCAD)
- [FreeCAD 用户手册](/manual/)
- [FreeCAD 开发者手册](/dev/)及其[源码](https://github.com/FreeCAD/Website/tree/main/content/en/dev)
- [网站会议纪要](https://github.com/FreeCAD/Website/tree/main/notes/meetings)
- [FreeCAD 论坛](https://forum.freecad.org/)
- [FreeCAD 项目协会](https://fpa.freecad.org/)及其[源码](https://github.com/FreeCAD/FPA)

## 开发

### 构建

> [!NOTE]
> 请使用[网站构建工作流](https://github.com/FreeCAD/Website/blob/main/.github/workflows/main.yaml)中指定的 Hugo 版本。

要在本地构建网站：

1. 安装 [Hugo](https://gohugo.io/installation/)（标准版）。
2. 安装 [Git](https://git-scm.com/)。
3. 如要开发 Hugo 模块，可选安装 [Go](https://go.dev/doc/install)。
4. 克隆本仓库（或点击右上角绿色按钮下载 Code Zip 并解压）：

```shell
git clone -b main https://github.com/FreeCAD/Website.git
```

5. 在克隆或下载的仓库位置打开终端。
6. 在站点根目录内构建站点并启动[实时服务器](https://gohugo.io/commands/hugo_server/)：

```shell
hugo server
```

要构建全部生产语言，请运行 `hugo --environment production`。

要在本地查看网站，请在浏览器中打开提示的地址，默认为 `http://localhost:1313/`。

### 部署

改动通过向 `main` 分支提交拉取请求进入公开网站，且需要一次批准评审，但博客作者在既有限制内的新闻文章除外（参见[发布新闻](publish)）。网站有以下环境：

- **开发：**你本地的克隆。按照上面[构建说明](#构建)操作后即可在浏览器中查看结果。
- **测试：**[GitHub Pages](https://freecad.github.io/Website/)，当站点改动进入 `main` 后由 **Deploy to GitHub Pages** 重新构建。构建产物存放在 `pages` 分支。维护者还可以通过 [PR Preview 工作流](https://github.com/FreeCAD/Website/actions/workflows/preview.yaml)在 `https://freecad.github.io/Website/pr-<number>/` 发布某个拉取请求的预览，拉取请求关闭后即被删除。
- **暂存：**[staging.freecad.org](https://staging.freecad.org/)，位于 FreeCAD 自己的服务器上。与生产环境服务器设置相同，但对搜索引擎隐藏。
- **生产：**[www.freecad.org](https://www.freecad.org/)，位于 FreeCAD 自己的服务器上。

将站点内容或数据的改动合并到 `main` 会自动部署生产环境。每日部署还会发布已排期的新闻文章。[服务器部署脚本](https://github.com/FreeCAD/Website/blob/main/tools/workflows/deploy-website.sh)会拉取 `main`、用 Hugo 构建，并在构建成功后把站点切换到新构建。如需手动部署，打开 [Deploy to Staging & Production](https://github.com/FreeCAD/Website/actions/workflows/deploy.yaml)，在 `main` 上选择 **Run workflow** 并选择环境。表单默认选择 `staging`，要发布到公开站点请选择 `production`。

### 更新发布下载数据

1. 每个稳定版（包括补丁版）发布后，等到各平台安装包出现在 [FreeCAD GitHub Release](https://github.com/FreeCAD/FreeCAD/releases) 上。然后在 Website 仓库中打开 [Update Releases data](https://github.com/FreeCAD/Website/actions/workflows/data-releases.yaml)，选择 **Run workflow**，选择 `main` 并启动运行。排期参见该[工作流](https://github.com/FreeCAD/Website/blob/main/.github/workflows/data-releases.yaml)。
2. 数据变化后，工作流会为 `data/releases.json` 打开或更新一个拉取请求。核对 tag 与各平台下载 URL，然后请评审者批准该 PR，并由维护者将其合并到 `main`。
3. 合并会自动启动 [Deploy to Staging & Production](https://github.com/FreeCAD/Website/actions/workflows/deploy.yaml)。请跟踪该合并对应的生产运行。成功后，在[公开下载页](/download)测试链接，并与发布经理确认版本与架构。若生产环境需要手动重新部署，请在 `main` 上使用 **Run workflow** 并选择 `production`。

### 浏览器支持

> [!IMPORTANT]
> [不支持 Internet Explorer。](https://github.com/FreeCAD/Website/blob/main/themes/trigo/layouts/_partials/utils/unsupported_browser.html)

进行改动时，请在当前的 Firefox、基于 Chromium 的浏览器以及 Safari 中测试网站。
