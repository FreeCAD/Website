---
title: Code signing
description: Signing the FreeCAD executables and installers.
weight: 18
---

The **Build Release** workflow signs Windows builds and signs and notarizes macOS builds when the project signing credentials are available. Release managers can check the signing steps in the run for their tag. The setup below is for maintainers configuring or renewing the signing credentials. [Build Release workflow](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/build_release.yml) · [Release manager guide](release-manager)

## macOS

<span id="mac-os"></span>You must be a member of Apple's Developer program to generate and use signing keys. See [Developer ID certificates](https://developer.apple.com/help/account/certificates/create-developer-id-certificates).

To sign an app you must have a "Developer ID Application" certificate. These can be created on the
Certificates, Identifiers & Profiles page of your Apple Developer account. Once it is created, download the certificate onto your computer
and install it into one of your Keychains (double-click on the certificate to open and install it).

### Local Signing Process

For a local build, use the signing script from the same checkout as the bundle. The macOS bundler runs it from `package/bundle/osx`, alongside the staged `FreeCAD.app`, entitlements and disk image settings. [macOS bundler](https://github.com/FreeCAD/FreeCAD/blob/main/package/bundle/osx/create_bundle.sh) · [Signing script and options](https://github.com/FreeCAD/FreeCAD/blob/main/package/scripts/macos_sign_and_notarize.zsh)

1. Identify the installed Developer ID Application certificate with `security find-identity -v -p codesigning` and set `FREECAD_SIGNING_KEY_ID` to that identity. Store your notarization credentials under a named keychain profile.
2. With the bundle staged and `dmgbuild` available, run the script from `package/bundle/osx`. Supply the certificate identity, keychain profile and output filename. For example, if the profile is named `FreeCAD`:

   ```sh
   ../../scripts/macos_sign_and_notarize.zsh -k "$FREECAD_SIGNING_KEY_ID" -p FreeCAD -o FreeCAD.dmg
   ```

   The script signs the app, creates the DMG, submits it to Apple for notarization and staples the ticket. [Apple notarization guide](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution)

## Windows

FreeCAD is currently signed using an Azure-based system sponsored by the FreeCAD Project Association (FPA). Signing during the GitHub Actions-based build is done using a combination of the `azure/login` Action provided by the Azure team and the .NET `sign` executable that is part of Microsoft's .NET family of tools. To examine the actual signing commands, see [`create_bundle.sh`](https://github.com/FreeCAD/FreeCAD/blob/main/package/bundle/windows/create_bundle.sh).

[Microsoft Artifact Signing setup](https://learn.microsoft.com/en-us/azure/artifact-signing/quickstart) · [FPA contact](https://fpa.freecad.org/#contact)
