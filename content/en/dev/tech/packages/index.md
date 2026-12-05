---
title: Release builds and packages
description: Prepare the version commit and tag, follow the build, and verify the packages published for each platform.
weight: 17
---

## Official release packages

Publishing a GitHub Release in `FreeCAD/FreeCAD` starts **Build Release** through the `release: published` event. Publish an RC as a pre-release or a stable version as **Latest**. Both attach their downloads to the published release under its exact tag. Pushing a tag or saving a draft alone does not start the build. [Current Build Release workflow](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/build_release.yml) · [Build Release workflow for 26.3.0](https://github.com/FreeCAD/FreeCAD/blob/bdfd04f951df2520c80ef7229a83e37b1d89d4a2/.github/workflows/build_release.yml) · [Release manager checklist](release-manager)

The weekly schedule and **Run workflow** use the development-build path. On the default branch this produces a dated `weekly-YYYY.MM.DD` pre-release. On another branch, a manual run uses the branch name with unsupported characters replaced by hyphens, followed by the date. To retry an RC or stable job, use its original release run. [Build Release runs](https://github.com/FreeCAD/FreeCAD/actions/workflows/build_release.yml)

## Prepare the version commit and tag

Use the FreeCAD **source repository**, on the branch whose version is changing. Edit the root `version.json`, which CMake reads. Run these commands from that repository’s root. The sync tool writes the workspace version in `pixi.toml` and the RPM version in `package/fedora/freecad.spec`. Review and include any generated changes in the version PR. Update `version_patch` for a patch release. The separate `build_version` field is for rebuilding the same version, for example with an updated LibPack. The lint workflow checks consistency. [Version sync tool](https://github.com/FreeCAD/FreeCAD/blob/main/src/Tools/sync_version.py) · [CI version check](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/sub_lint.yml)

```sh
python3 src/Tools/sync_version.py --update
python3 src/Tools/sync_version.py --check
```

| Operation | Version fields | Tag or build example |
| --- | --- | --- |
| Advance main | Set next year/sequence, patch 0, suffix `dev` | Weeklies follow `main` automatically |
| Release candidate | Keep release numbers and set suffix `RC1`, `RC2`, etc. | Published RC example: `26.3rc1` |
| Initial stable | Keep patch 0 and clear the suffix | `27.1.0` |
| Patch | Increment the patch number and keep the suffix empty | `26.3.1` or `27.1.1` |

Use the full stable version for the Git tag and in the GitHub Release title, including patch zero. For example, publish tag `27.1.0` with the title **FreeCAD 27.1.0**.

Have the maintainer merge the version PR **last before the tag** and record the merged commit SHA. In GitHub Releases, choose **Draft a new release**. Select the existing tag on that commit, or enter a new tag and select the release branch as its target. For a new tag, check that the branch tip still matches the recorded SHA immediately before publishing. GitHub creates that tag when the release is published. Follow the published tag back to the commit to verify it. [RC1 version diff](https://github.com/FreeCAD/FreeCAD/pull/33194/files) · [Stable version diff](https://github.com/FreeCAD/FreeCAD/pull/34651/files)

## Verify the build and downloads

1. In [Build Release runs](https://github.com/FreeCAD/FreeCAD/actions/workflows/build_release.yml?query=event%3Arelease), open the release event for the tag. Match the run’s commit SHA with the tagged commit. For example, the [26.3.0 build run](https://github.com/FreeCAD/FreeCAD/actions/runs/47134836267) built `bdfd04f`.
2. Check the `upload_src` job and the release’s **Assets** list. The `freecad_source_<tag>.tar.gz` asset includes the pinned submodules. Give downstream packagers this archive.
3. <span id="conda-builds-for-linux-mac-and-windows"></span>Compare the platform matrix in the workflow at the tag with the files on the release page. Each primary job compiles in a locked Pixi environment and uploads its own packages. The experimental Windows job runs separately and can fail while the overall workflow still passes. [Build and bundling scripts](https://github.com/FreeCAD/FreeCAD/tree/main/package/bundle)

| Platform | Downloads produced for 26.3.0 |
| --- | --- |
| <span id="linux"></span><span id="conda-1"></span>Linux | x86-64 and ARM64 AppImages, each with a `.zsync` file for updates |
| <span id="macos"></span><span id="conda"></span>macOS | Intel disk image and two Apple Silicon disk images targeting different macOS versions |
| Windows | x86-64 NSIS installer and portable `.7z` archive, plus an experimental ARM64 LibPack archive |

Download the files you are verifying and compare their SHA-256 digests with the values in the release asset list. Inspect the bundling logs to confirm Windows signing and macOS Developer ID signing and notarization. The workflow can skip project signing when credentials are unavailable. [Example release assets and digests](https://github.com/FreeCAD/FreeCAD/releases/expanded_assets/1.1.4) · [Code signing](signing)

If a file is missing, check its platform job and upload step. For a failed job, resolve the cause with its maintainer and rerun the job from the original run. GitHub reuses its original commit and ref. Recheck the published assets and tell the release manager which downloads are available before the announcement. [Rerun a workflow or job](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs) · [Release manager’s publication checks](release-manager#stable-release-and-build-verification)

## Downstream packages

Snap, Flatpak, conda-forge and distribution packages are built and published separately by their respective maintainers. Give them the upstream tag and source archive so they can build and test on their own schedules. [Snap package](snap) · [Flathub manifest](https://github.com/flathub/org.freecad.FreeCAD/blob/master/org.freecad.FreeCAD.yaml) · [conda-forge feedstock](https://github.com/conda-forge/freecad-feedstock)

## Build a Windows installer locally

<span id="windows-installer"></span><span id="creating-a-windows-installer-for-freecad"></span>To package a local Windows build, start with an installed FreeCAD tree and the installer sources from the same checkout.

1. <span id="install-nsis"></span>Install NSIS 3 with large-string and logging support as described in the [Windows installer instructions](https://github.com/FreeCAD/FreeCAD/blob/main/package/WindowsInstaller/README.md).
2. <span id="build-the-installer"></span>From `package/WindowsInstaller`, set `FILES_FREECAD` to the directory containing the staged `bin/freecadcmd.exe`. For a LibPack build, also set `FILES_DEPS` to the directory with the MSVC redistributables. You can supply both settings to `makensis` with `/D`. [Installer settings](https://github.com/FreeCAD/FreeCAD/blob/main/package/WindowsInstaller/Settings.nsh)
3. Compile `FreeCAD-installer.nsi` with `makensis`. The script reads the version from the staged FreeCAD executable. For a faster test build, pass `/DFC_TEST_BUILD` to skip solid LZMA compression.
