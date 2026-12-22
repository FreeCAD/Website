---
title: 发布新闻
linkTitle: 发布
description: 博客作者如何在 FreeCAD 网站上撰写与发布新闻文章。
weight: 10
---


新闻文章在网站的 [CMS](cms) 中撰写，并像其他页面一样存储在网站的 git 仓库里。列入仓库 [`.github/bloggers.yml`](https://github.com/FreeCAD/Website/blob/main/.github/bloggers.yml) 文件的博客作者可以无需等待评审就发布自己的文章，只要文章符合下文所述的限制。超出限制的内容会先由维护者通过常规 PR 工作流评审。

要加入博客作者名单，请提交一个把自己的姓名加入该文件的 PR，维护者会审核该申请。


## 登录

博客作者不需要在 `FreeCAD/Website` 仓库拥有任何特殊权限。CMS 在该仓库的一个副本（用 git 术语说就是 "fork"）中工作，副本位于你自己的 GitHub 账号下，并把每篇文章作为"拉取请求"发送给网站。

1. 创建一个 GitHub **经典**个人访问令牌：`<your-username>` > `Settings` > `Developer settings` > `Personal access tokens` > `Tokens (classic)` > `Generate new token (classic)`。
   - 为其命名并设置过期日期。
   - **仅**选择 `public_repo` 范围，不要选其他范围。
   - 复制令牌并妥善保存，例如保存在密码管理器中。
2. 打开[管理页面](https://www.freecad.org/admin/)，点击 **Sign In Using Access Token**，然后粘贴令牌。登录对话框里也会链接到 GitHub 的*细粒度*令牌页面：不要用那个链接，因为从 fork 工作需要第 1 步的经典令牌。
3. 首次登录时，CMS 会询问是否在你的账号下创建仓库的 fork：点击 **Fork**。没有该 fork 就无法登录。

令牌保存在你的浏览器中。任何拿到它的人都能以你的身份在公开的 GitHub 仓库中操作，因此不要分享它；如果可能已泄露，请在同一 GitHub 设置页面中将其吊销。令牌过期后，按同样方式新建一个并重新登录。


## 撰写文章

在 **News** 集合中点击 **New**。各字段如下：

- **Title** 与 **Description**：说明文字会显示在文章列表和链接预览中。
- **Date** 是发布日期。日期在未来的文章会在其日期到达后的首次生产构建中出现。参见[部署时间表](https://github.com/FreeCAD/Website/blob/main/.github/workflows/deploy.yaml)。
- **Draft** 是页面设置。当文章应出现在站点上时，请保持关闭。若要在提交前继续编辑，请使用编辑工作流的草稿状态。

- **Author**：从列表中选择你自己。列表只包含已有作者页面的人；如果你不在其中，请在第一篇文章之前请维护者添加。
- **Category**：从[网站分类](https://github.com/FreeCAD/Website/tree/main/content/en/category)中选择适合该文章的分类。
- **Tags**：任意数量，也可以不填。
- **Cover**：一张图片及其说明文字，用于文章列表与文章顶部。
- **Body**：文章正文，可在富文本编辑器中撰写，也可用 [Markdown](markdown)。

图片与视频从 Body 和 Cover 字段上传，并存储在文章旁边。

把 **Link Title** 字段留空。


## 发布

文章经由 CMS 的[编辑工作流](cms#编辑工作流)处理：

1. 在你撰写文章期间，它在编辑工作流中的状态是 **Draft**（不是上文提到的 Draft 复选框）。想保存多少次都可以；什么都不会被发布。每次保存时，CMS 都会询问是否 **Send for Review**：在文章完成前选择 **Later**，因为发送评审即意味着发布。
2. 文章就绪后，在保存时选择 **Send for Review**，或在编辑工作流中把文章移到 **In Review**。如果符合下文限制，这会自动发布：文章会被检查，网站会带上它构建，两者都成功后即被合并，并在几分钟后出现在网站上（若日期在未来，则在其日期出现）。
3. 若文章触发了标记，其 GitHub 拉取请求上会有评论列出原因，需要维护者评审。请通过 Telegram 或电子邮件联系团队其他成员，以确保及时评审（否则文章可能要等到有人注意到该 PR）。GitHub 会通知你该评论，因此请务必查看 GitHub 通知。

要修改已发布的文章，在 CMS 中编辑它并再次移到 In Review。

### 无需评审即发布的内容

当文章通过[发布检查](https://github.com/FreeCAD/Website/blob/main/tools/workflows/publish_news.py)，且[发布新闻工作流](https://github.com/FreeCAD/Website/blob/main/.github/workflows/publish-news.yaml)成功构建网站时，它便会自行发布。

其他一切内容同样受欢迎：只是会先作为普通 PR 进入评审。
