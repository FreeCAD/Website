---
title: Code signing
description: Signing the FreeCAD executables and installers.
weight: 18
---

The release manager checks the signing steps in the build run for the tag being published. The release workflow can package artifacts when project signing credentials are unavailable. Check the logs and the distributed files before announcing a signed build. [Build Release workflow](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/build_release.yml) · [Release verification](/dev/tech/packages#verify-the-build-and-downloads)

## macOS

<span id="mac-os"></span>The bundler signs the app with a Developer ID Application certificate, creates a disk image and submits it to Apple for notarization. The release workflow prepares a temporary keychain and a named notarization profile for the runner. Use the workflow at the release tag for the inputs it expects. [macOS bundler](https://github.com/FreeCAD/FreeCAD/blob/main/package/bundle/osx/create_bundle.sh) · [Developer ID certificates](https://developer.apple.com/help/account/certificates/create-developer-id-certificates) · [Apple notarization guide](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution)

### Local signing process

For a local build, stage `FreeCAD.app` using the bundler from the same checkout. Confirm the installed identity with `security find-identity -v -p codesigning`, and store your notarization credentials in a named keychain profile. With the required disk image tools installed, run the script from `package/bundle/osx`. This example uses a profile named `FreeCAD` and a shell variable holding your certificate identity.

```sh
../../scripts/macos_sign_and_notarize.zsh -k "$FREECAD_SIGNING_KEY_ID" -p FreeCAD -o FreeCAD.dmg
```

The script signs the nested binaries and app, creates the DMG and staples the notarization ticket. Check its exit status and the notarization result. [Signing script and options](https://github.com/FreeCAD/FreeCAD/blob/main/package/scripts/macos_sign_and_notarize.zsh)

## Windows

The Windows bundler uses Microsoft Artifact Signing. It verifies files in the staged tree, signs eligible executables and libraries, verifies `FreeCAD.exe` and signs the installer when signing is available. The release workflow sets up the signing tool and Azure authentication. Check the corresponding steps and verify the downloaded installer using `signtool verify -pa` with its filename. [Windows bundler](https://github.com/FreeCAD/FreeCAD/blob/main/package/bundle/windows/create_bundle.sh) · [Release workflow](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/build_release.yml)

Maintainers renewing the project's signing access can identify the required environment and input names in that workflow and coordinate with the FPA administrator responsible for the account. For an independent build, configure an Artifact Signing account and certificate profile for your own publisher. [Microsoft setup instructions](https://learn.microsoft.com/en-us/azure/artifact-signing/quickstart) · [FPA contact](https://fpa.freecad.org/#contact)
