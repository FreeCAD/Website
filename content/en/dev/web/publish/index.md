---
title: Publishing news
linkTitle: Publishing
description: How bloggers write and publish news posts on the FreeCAD website.
weight: 10
---


News posts are written in the website's [CMS](cms) and stored in the website's git repository like any other page. Bloggers listed in the repository's `.github/bloggers.yml` file can publish their own posts without waiting for a review, as long as a post stays within the limits described below. Anything outside them is reviewed by a maintainer first, via the normal PR workflow.

To be added to the list of bloggers, submit a PR adding your name to that file and Maintainers will review the request.


## Signing in

Bloggers don't need any special permissions on the `FreeCAD/Website` repository. The CMS works in a copy of it (in git terminology, a "fork") under your own GitHub account and sends each post to the website as a "pull request".

1. Create a GitHub **classic** personal access token: `<your-username>` > `Settings` > `Developer settings` > `Personal access tokens` > `Tokens (classic)` > `Generate new token (classic)`.
   - Give it a name and an expiration date.
   - Select **only** the `public_repo` scope, no others.
   - Copy the token and keep it somewhere safe -- a password manager, a printout under your mattress, etc.
2. Open the [Admin page](/admin/), click **Sign In Using Access Token**, and paste the token. The sign-in dialog also links to GitHub's page for *fine-grained* tokens: don't use that link, because working from a fork needs the classic token from step 1.
3. The first time you sign in, the CMS asks to create a fork of the repository on your account: click **Fork**. Without the fork you can't sign in.

The token is stored in your browser. Anyone who has it can act as you on public GitHub repositories, so don't share it, and revoke it in the same GitHub settings page if it may have leaked. When it expires, create a new one the same way and sign in again.


## Writing a post

In the **News** collection, click **New**. The fields:

- **Title** and **Description**: the description is shown in post lists and link previews.
- **Date**: the publication date (a date only, without a time). A post dated today appears a few minutes after it is published. A post dated in the future appears on that date: the date starts at midnight UTC, and the website is rebuilt at least once a day, at 11:11 UTC, so the post is online by then.
- **Draft** checkbox: generally, leave it off. A post with this box ticked is never shown on the website, even after it is published, and we don't really use this feature (yet?). It is unrelated to the Draft *status* described under [Publishing](#publishing).
- **Author**: choose yourself from the list. The list only has people who already have an author page; if you aren't on it, ask a maintainer to add yours before your first post.
- **Category**: one of Announcement, Event, Feature, Showcase, Tutorial or Update. A post must have one.
- **Tags**: any number, or none.
- **Cover**: an image and a caption, used in post lists and at the top of the post.
- **Body**: the post itself, in the rich text editor or in [Markdown](markdown).

Images and videos are uploaded from the Body and Cover fields and stored next to the post. For a news overview card, choose a cover under **Cover → Image**. A 2000 × 1000 pixel WebP fits the card's 2:1 crop. Keep the subject near the center.

Use **Update** for WIP Wednesday posts. When you leave the post cover empty, the card uses the category image, such as `update.webp` for WIP Wednesday. If the category has no image, the card uses the News section’s cover or, by default, `news.webp`. Both WebP files live beside `content/en/news/_index.md`. These fallbacks appear only on cards.

Leave the **Link Title** field empty.


## Publishing

Posts go through the CMS's [Editorial Workflow](cms#editorial-workflow):

1. While you work on a post, its status in the Editorial Workflow is **Draft** (not the Draft checkbox above). Save as often as you like; nothing is published. Each time you save, the CMS asks whether to **Send for Review**: choose **Later** until the post is finished, because sending it for review publishes it.
2. When the post is ready, choose **Send for Review** when you save, or move the post to **In Review** in the Editorial Workflow. This automatically publishes it if it is within the limits below: the post is checked, the website is built with it, and if both succeed it is merged and appears on the website a few minutes later (or on its date, if that is in the future).
3. If the post trips a flag, a comment on its pull request on GitHub lists the reasons, and a maintainer must review it. Reach out to the rest of the team on Telegram or via email to ensure a timely review (otherwise the post might languish until someone notices the PR). GitHub notifies you of the comment, so make sure you see your GitHub notifications.

To change a published post, edit it in the CMS and move it to In Review again.

### What publishes without review

A post publishes on its own when:

- it changes only files under `content/<language>/news/`, at most 25 of them, and only Markdown posts and WebP, PNG, JPEG or MP4 files, each at most 5 MB (SVG images can potentially contain scripts, so they get reviewed);
- its frontmatter uses only the fields above;
- its HTML, if any, is limited to `<sub>`, `<sup>`, `<kbd>`, `<code>`, `<em>`, `<strong>` and `<br>`, and has no additional attributes. This includes code blocks, so a code sample showing HTML or XML tags gets reviewed;
- its shortcodes are the ones the editor's buttons insert: the theme's own shortcodes and YouTube (see [Shortcodes](shortcodes));
- its links use ordinary web addresses (no `javascript:` or `data:` links);
- the website builds with it.

Everything else is still welcome: it just goes to review first, as a normal PR.
