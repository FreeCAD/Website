---
title: Website introduction
description: Get involved with the FreeCAD website.
weight: 1
---

## Contributions

Contributions are always welcome!

The [FreeCAD website source](https://github.com/FreeCAD/Website) is freely accessible and open just like the FreeCAD software.

When contributing to the website, keep in mind that it acts as the public face of the FreeCAD organization and community. Substantial changes must be discussed beforehand via its usual communication channels (e.g. [GitHub](https://github.com/FreeCAD/Website/issues), [Matrix chat](https://matrix.to/#/#FreeCAD_FreeCAD:gitter.im), [Forum](https://forum.freecad.org/)). [FreeCAD's code of conduct](https://github.com/FreeCAD/Website/blob/main/CODE_OF_CONDUCT.md) must be observed at any time. Please also read the [Guidelines](guidelines).

Contributions of all kinds are welcome: content, translations, bug fixes, theme improvements, testing, documentation, bug reports, and more... Depending on the scope, some basic know-how of Git, Markdown, HTML, CSS, Javascript, YAML/JSON and Hugo template syntax is recommended. Create appropriate [feature issues](https://github.com/FreeCAD/Website/issues/new/choose) to discuss substantial changes before submitting Pull Requests. Also use the appropriate [Pull Request template](https://github.com/FreeCAD/Website/tree/main/.github/PULL_REQUEST_TEMPLATE) and make sure reviewers are assigned.

For a bug report, use the provided [issue](https://github.com/FreeCAD/Website/issues/new/choose) template.

Thank you!

## Website ecosystem

- [FreeCAD website](https://www.freecad.org/) and [its source](https://github.com/FreeCAD/Website)
- [FreeCAD software source](https://github.com/FreeCAD/FreeCAD)
- [FreeCAD user manual](/manual/)
- [FreeCAD Developers Handbook](/dev/) and [its source](https://github.com/FreeCAD/Website/tree/main/content/en/dev)
- [Website meeting notes](https://github.com/FreeCAD/Website/tree/main/notes/meetings)
- [FreeCAD Forum](https://forum.freecad.org/)
- [FreeCAD Project Association](https://fpa.freecad.org/) and [its source](https://github.com/FreeCAD/FPA)

## Development

### Building

> [!NOTE]
> Use the Hugo version specified in the [website build workflow](https://github.com/FreeCAD/Website/blob/main/.github/workflows/main.yaml).

To build the website locally:

1. Install [Hugo](https://gohugo.io/installation/) (standard edition).
2. Install [Git](https://git-scm.com/).
3. Optionally if developing Hugo modules, install [Go](https://go.dev/doc/install).
4. Clone this repository (or download the Code Zip via the green button on the top-right and unzip it):

```shell
git clone -b main https://github.com/FreeCAD/Website.git
```

5. Open the terminal at the cloned or downloaded repository location.
6. Build the site locally and launch the [live server](https://gohugo.io/commands/hugo_server/) from within the root directory of the site:

```shell
hugo server
```

To build all production languages, run `hugo --environment production`.

To view the website locally, open the web browser at the indicated address, by default `http://localhost:1313/`.

### Deployment

Changes reach the public website through pull requests to the `main` branch, which require an approving review, except for bloggers' news posts within set limits (see [Publishing news](publish)). The website has the following environments:

- **Development:** your local clone. The result can be seen on the web browser after following the [Building instructions above](#building).
- **Testing:** [GitHub Pages](https://freecad.github.io/Website/), rebuilt by **Deploy to GitHub Pages** when site changes reach `main`. The built site is stored in the `pages` branch. Maintainers can also publish a preview of a pull request at `https://freecad.github.io/Website/pr-<number>/` with the [PR Preview workflow](https://github.com/FreeCAD/Website/actions/workflows/preview.yaml); it is removed when the pull request is closed.
- **Staging:** [staging.freecad.org](https://staging.freecad.org/), on FreeCAD's server. Same server setup as production, but hidden from search engines.
- **Production:** [www.freecad.org](https://www.freecad.org/), on FreeCAD's server.

Merging changes to site content or data into `main` automatically deploys production. A daily deployment also publishes scheduled news posts. The [server deployment script](https://github.com/FreeCAD/Website/blob/main/tools/workflows/deploy-website.sh) fetches `main`, builds it with Hugo and switches the site to the new build when it succeeds. To deploy manually, open [Deploy to Staging & Production](https://github.com/FreeCAD/Website/actions/workflows/deploy.yaml), choose **Run workflow** on `main` and select the environment. The form defaults to `staging`. Select `production` for the public site.

### Update release downloads

1. After each stable release, including a patch, wait for the platform packages to appear on the [FreeCAD GitHub Release](https://github.com/FreeCAD/FreeCAD/releases). In the Website repository, open [Update Releases data](https://github.com/FreeCAD/Website/actions/workflows/data-releases.yaml), choose **Run workflow**, select `main` and start the run. See the [workflow](https://github.com/FreeCAD/Website/blob/main/.github/workflows/data-releases.yaml) for the schedule.
2. When the data changes, the workflow opens or updates a pull request for `data/releases.json`. Verify the tag and platform download URLs, then have a reviewer approve the PR and a maintainer merge it into `main`.
3. The merge starts [Deploy to Staging & Production](https://github.com/FreeCAD/Website/actions/workflows/deploy.yaml) automatically. Follow the production run for that merge. After it succeeds, test the links on the [public download page](/download) and confirm the version and architectures with the release manager. If production needs a manual redeploy, use **Run workflow** on `main` and select `production`.

### Browser support

> [!IMPORTANT]
> [Internet Explorer isn't supported.](https://github.com/FreeCAD/Website/blob/main/themes/trigo/layouts/_partials/utils/unsupported_browser.html)

When making changes, test the website in current Firefox, Chromium-based browsers and Safari.
