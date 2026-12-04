---
title: Website introduction
description: Get involved with the FreeCAD website.
weight: 1
---

## Contributions

For a correction to the website or this handbook, edit the page in the [Website repository](https://github.com/FreeCAD/Website) and open a pull request. Use the [issue templates](https://github.com/FreeCAD/Website/issues/new/choose) to report a website problem or discuss a substantial change. Follow the [website guidelines](guidelines) and [code of conduct](https://github.com/FreeCAD/Website/blob/main/CODE_OF_CONDUCT.md).

The [website meeting notes](https://github.com/FreeCAD/Website/tree/main/notes/meetings) record the design and migration discussions. For application changes, start with the [Development Handbook](/dev/). To update user documentation, follow the [writing guide](/dev/writing/). For association business, see the [FreeCAD Project Association](https://fpa.freecad.org/).

## Development

### Building

Install [Git](https://git-scm.com/) and the standard edition of [Hugo](https://gohugo.io/installation/). Use the `HUGO_VERSION` specified in the [website build workflow](https://github.com/FreeCAD/Website/blob/main/.github/workflows/main.yaml) to reproduce CI locally.

```shell
git clone https://github.com/FreeCAD/Website.git
cd Website
hugo server
```

Open the local address printed by Hugo. Edit a page in `content/en/` and the preview will reload. To check the published configuration, including the production languages, run `hugo --environment production`.

### Deployment

- **Local preview** uses your working tree, including changes you have yet to commit.
- **GitHub Pages** hosts the [testing site](https://freecad.github.io/Website/). The [Pages workflow](https://github.com/FreeCAD/Website/blob/main/.github/workflows/main.yaml) builds from `main`. Maintainers can also build a pull request at a separate URL with the [PR Preview workflow](https://github.com/FreeCAD/Website/actions/workflows/preview.yaml).
- **Staging and production** deploy from `main`. Merging site content or data triggers production deployment. The scheduled deployment picks up future-dated news posts. To deploy manually, run [Deploy to Staging & Production](https://github.com/FreeCAD/Website/actions/workflows/deploy.yaml) on `main` and select the environment. The [workflow](https://github.com/FreeCAD/Website/blob/main/.github/workflows/deploy.yaml) defines the triggers and the [server deployment script](https://github.com/FreeCAD/Website/blob/main/tools/workflows/deploy-website.sh) describes how a successful build becomes the live site.

### Update release downloads

1. After a stable or patch release, wait for the platform packages to appear on the [FreeCAD release](https://github.com/FreeCAD/FreeCAD/releases). Run [Update Releases data](https://github.com/FreeCAD/Website/actions/workflows/data-releases.yaml) on `main`. The same [workflow](https://github.com/FreeCAD/Website/blob/main/.github/workflows/data-releases.yaml) also runs on a schedule.
2. Review its pull request for `data/releases.json`. Match the tag, platforms and architectures to the release assets before merging.
3. Follow the production deployment for the merge, then test the links on the [public download page](/download/) with the release manager. See the [release manager workflow](/dev/tech/release-manager/).

### Browser support

Test changes in current Firefox, Chromium-based browsers and Safari. The theme provides an [unsupported-browser notice](https://github.com/FreeCAD/Website/blob/main/themes/trigo/layouts/_partials/utils/unsupported_browser.html) for Internet Explorer.
