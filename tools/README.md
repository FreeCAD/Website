# FreeCAD Website project Tools


This directory contains scripts and utilities used for the FreeCAD website project.
Tools are primarily for content generation, workflows, data collection, and reporting tasks related to maintenance and development.
Please see the website repository [ReadMe](https://github.com/FreeCAD/Website?tab=readme-ov-file#readme) for contributions guidelines.


## Content Scripts

### `wip_wednesday.py`

Python3 script to generate a boilerplate WIP Wednesday article based on the activity from the [`FreeCAD/FreeCAD`](https://github.com/FreeCAD/FreeCAD/) repository over the past week.
It classifies Pull Requests (PRs) and issues, and produces a Markdown file with front matter suitable for use in the Hugo website.

**Features:**

- Interactive mode to confirm or adjust the date (defaults to Wednesday 12:00 UTC)
- Class PRs by type for general information: backport, feature, fix, and other by git branch.
- Group PRs by FreeCAD workbenches with commit authors, title and link for each PR.
- Generate `index.md` in the correct `/content/en/news/<YYYY>/<MM>/wip-wednesday-<DD>-<Month>-<YYYY>/` folder.
- Support non-interactive mode and GitHub tokens to increase API rate limits.

**Usage:**

```sh
python3 wip_wednesday.py [optional arguments]
```

**Optional arguments:**

- `--time <timestamp>`: optional date input like ISO 8601 (2026-01-01T12:00:00) or RFC 2822 (Thu, 01 Jan 2026 12:00:00 GMT)
- `--author <name>`: optional article author field in front matter
- `--root <path>`: optional path to directory of website Hugo project (default: current working dir)
- `--ci`: optional non-interactive mode with automatically most recent Wednesday
- `--token <github_token>`: optional GitHub token or PAT (recommended to avoid rate limits)

**Output Example:**

```sh
Created: website/content/en/news/2026/04/wip-wednesday-01-april-2026/index.md
```

---


## Workflows Scripts

### `project_teams.py`

The handbook lists the FreeCAD maintainers, organization owners and members of the CAD, Design and Code Quality working groups. Their GitHub usernames come from the [team membership API](https://docs.github.com/en/rest/teams/members#list-team-members) and [organization membership API](https://docs.github.com/en/rest/orgs/members#list-organization-members).

In GitHub Actions, select **Update handbook team members** and run the [roster workflow](../.github/workflows/data-project-teams.yaml) on the default branch. Configure the Actions secret `FREECAD_MEMBERS_READ_TOKEN` with a fine-grained token for the FreeCAD organization with **Members** read permission.

The workflow opens or updates one pull request when membership changes. If the roster matches the published data, it creates no pull request and closes any obsolete roster pull request. Merging an update publishes the new lists. A failed GitHub request preserves the last complete roster.

To refresh locally, sign in to the GitHub CLI with access to those teams, then run the following from the repository root. Hugo renders the resulting `data/project-teams.json` on the public pages.

```sh
python3 tools/workflows/project_teams.py
```

---

### `addons.py`

Python3 script to fetch and process Addons metadata from the [FreeCAD Addons index](https://github.com/FreeCAD/Addons) repository, produce a JSON data file suitable for use in the Hugo website, and cache the results to avoid redundant processing.

**Features:**

- Download Addons cache ZIP with ETag to avoid unnecessary requests
- Extract Addons JSON from downloaded ZIP archive
- Fetch download counts (last 30 days, last 90 days and all time) from the Addons server's `addon_download_stats.json`
- Normalize Addon metadata from package XML
- Write cleaned JSON to `data/addons.json`
- Use SHA256 hashing to detect changes and skip processing when neither the Addons nor the download counts changed

**Usage:**

```sh
python3 addons.py
```

**Output Example:**

```json
{
  "SomeAddon": [
    {
      "repository": "https://github.com/FreeCAD/SomeAddon",
      "git_ref": "main",
      "downloads": {
        "last_30_days": 1234,
        "last_90_days": 3456,
        "all_time": 23456
      },
      "last_update_time": "2026-01-01T12:00:00Z",
      "metadata": {
        "name": "SomeAddon",
        "description": "A sample FreeCAD addon",
        "version": "1.2.3",
        "maintainer": "abcd",
        "license": "LGPL-2",
        "icon": "https://example.com/icon.svg"
      },
      "curated": true
    }
  ]
}
```

---

### `telemetry.py`

Python3 script to fetch and process Telemetry data provided from the optional [FreeCAD Telemetry addon](https://github.com/FreeCAD/FreeCAD-Telemetry), produce a JSON data file suitable for use in the Hugo website, and cache the results to avoid redundant processing.

**Features:**

- Fetch remote JSON telemetry data
- Detect changes via SHA256 hash and skip processing if data has not changed
- Extract most common `totalUsers` value from all telemetry metrics
- Log invalid or inconsistent keys in the dataset
- Transform telemetry data into structured dictionary with `labels` and `data` key-value pairs and `total_users` field
- Write cleaned JSON to `data/telemetry.json`
- Store hash of last fetched telemetry

**Usage:**

```sh
python3 telemetry.py
```

**Output Example:**

```json
{
  "versions": {
    "1.2.3": 123,
    "2.4.6": 456
  },
  "total_users": 7890
}
```

---

### `deploy-website.sh`

Bash script for server-side deployment of the website on the FreeCAD staging or production server.

The copy stored here in this git repository is for reference and version tracking.
The deployed server copy must be updated manually by an admin.

**Features:**

* Prevent concurrent deployments using file lock, no `root` run
* Fetch and hard-reset to pinned remote branch (`origin/main`)
* Build website with Hugo using temporary output dir
* Atomically swap new built site into place after successful build
* Preserve previous deployment as `public.old`
* Cleanup temporary files
* Log deployment progress and deployed Git revision

**Output Example:**

```
2026-07-30T12:34:56Z deploy-website: fetching origin/main
2026-07-30T12:34:57Z deploy-website: building main at 0123456789abcdef...
2026-07-30T12:35:01Z deploy-website: deployed main at 0123456789abcdef...
```

---

### `releases.py`

Python3 script to fetch and process FreeCAD release metadata from the GitHub Releases API.
Produce a JSON data file suitable for use in the Hugo website with cache from existing data to avoid unnecessary processing.

**Features:**

- Fetch all FreeCAD/FreeCAD releases with pagination
- Optional GitHub token authentication to avoid API rate limits (not required for now)
- Reuse unchanged release data based on release update
- Classify downloadable assets by platform, architecture, and package type
- Write cleaned JSON to `data/releases.json`

**Usage:**

```sh
python3 releases.py
```

**Output Example:**

```json
{
  "platform": "GitHub",
  "repository": "FreeCAD/FreeCAD",
  "releases": [
    {
      "name": "FreeCAD 1.1.0",
      "tag": "1.1.0",
      "branch": "releases/FreeCAD-1-1",
      "published": "2026-03-25T02:19:44Z",
      "updated": "2026-03-25T06:43:59Z",
      "draft": false,
      "prerelease": false,
      "latest": true,
      "url": "https://github.com/FreeCAD/FreeCAD/releases/tag/1.1.0",
      "assets": {
        "windows": {
          "x86-64": {
            "installer": {
              "name": "FreeCAD_1.1.0-Windows-x86_64-py311-installer.exe",
              "size": 519252872,
              "url": "https://github.com/FreeCAD/FreeCAD/releases/download/1.1.0/FreeCAD_1.1.0-Windows-x86_64-py311-installer.exe",
              "sha256": "82d769db2780c6d7b20bcb4587bcfee204219b088bbc7f2e74a0d89c8e0af674",
              "type": "application/x-msdownload",
              "updated": "2026-03-25T06:34:45Z"
            }
          }
        }
      }
    }
  ]
}
```

---

### `crowdin.py`

Python3 script that sits between the Hugo content and Crowdin, so translators only ever see prose: never front matter keys, shortcode syntax, URLs, or other markup.
Used by the `Update Crowdin translations` workflow; standard library only.

**Features:**

- Split each selected English page (`SOURCE_GLOBS` minus `EXCLUDED_DIRS` and drafts) into translatable strings: front matter fields (`FRONT_MATTER_FIELDS`), text parameters of shortcodes (`SHORTCODE_PARAMS`), headings, paragraphs, list items, quotes, table cells and image alt texts
- Mask non-prose inside strings (link targets, inline code, HTML, inline shortcodes, Markdown attributes) as `{0}`, `{1}`... placeholders, and drop any translation that does not keep them all
- Write Chrome JSON to `crowdin_work/` with a description per string (page, line, kind, section, placeholder meanings) that Crowdin shows as context
- Rebuild `content/<lang>/` pages from the English page plus the downloaded translations, so the page structure always follows English; untranslated strings stay in English
- Optionally align existing hand-made translations with the English structure and upload them, to bootstrap Crowdin without losing work
- Only write pages for languages in `config/_default/languages.yaml`, and remove untracked theme string files Crowdin downloads for other languages

**Usage:**

```sh
python3 tools/workflows/crowdin.py extract [--translations]  # before upload
python3 tools/workflows/crowdin.py apply                     # after download
python3 tools/workflows/crowdin.py check                     # parser round-trip test
```

---

### `script.py`