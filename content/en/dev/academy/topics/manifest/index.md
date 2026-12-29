---
title: Addon Manifest
description: Manifest file to describe Addons metadata.
weight: 5
---

Addons should be distributed with a manifest file describing their contents. FreeCAD uses this metadata to determine what resources to load and what dependencies to install (among other things). The file also provides information used to display the addon in the [Addon Manager](https://github.com/FreeCAD/AddonManager).

## Overall file format

This document currently describes file format version 1. See the [FreeCAD metadata parser](https://github.com/FreeCAD/FreeCAD/blob/main/src/App/Metadata.cpp) and [Addon Manager metadata reader](https://github.com/FreeCAD/AddonManager/blob/main/addonmanager_metadata.py).

*NOTE: The original XML format and contents of this page were based on [REP 149](https://ros.org/reps/rep-0149.html).*

The metadata file must be a valid, well-formed XML 1.0 document. It must be called `package.xml`, and must exist in the base directory of each of the software package's published revisions (as specified by the [Addon Index](https://github.com/FreeCAD/Addons/blob/main/Data/Index.json)) in its git repository. Each branch is expected to contain an independent `package.xml` file that pertains specifically to that branch (e.g. a "development" branch should specify a version number that makes it clear it is a development branch, etc.). Content types are case-sensitive. Most tags are optional, and some only apply to certain types of package contents (for example, only Workbenches currently provide a `classname` element). Unneeded or unrecognized elements are ignored.

Any file path specified in `package.xml` must use the slash (`/`) as the directory separator: on systems that expect a different separator during execution (e.g. Windows) FreeCAD will automatically convert to the correct separator.

## Feature availability by FreeCAD version {#availability}

The following examples describe additions to format 1. A content type can be parsed before the relevant workbench knows how to use it. For a release-specific answer, select that release tag in the metadata parser and in the workbench that consumes the content.

| Feature                                                                     | Available from |
|-----------------------------------------------------------------------------|----------------|
| Format 1 base tags, with `workbench`, `macro`, and `preferencepack` content | 0.20           |
| [`<date>`](#date)                                                           | 0.21           |
| [`<pythonmin>`](#pythonmin)                                                 | 0.21           |
| `optional` and `type` attributes on [`<depend>`](#depend)                   | 0.21           |
| `discussion` value for the [`<url>`](#url) `type` attribute                 | 0.21           |
| [`<type>Theme</type>`](#type) recognized by the theme picker                | 1.0            |
| `bundle` and `other` [`<content>`](#content) types                          | 1.1            |
| `machine` [`<content>`](#content) type                                      | 26.3           |

The format preserves the names of content types. Their behavior depends on the consumer. For example, CAM reads machine definitions on builds that implement machine addon discovery.

When an addon genuinely cannot function on an older FreeCAD release, exclude those versions explicitly with [`<freecadmin>`](#freecadmin) rather than relying on a tag being ignored. See [FreeCAD version compatibility](compatibility) for the full set of version-targeting strategies.

## Tags

### `<package>` {#package}

The `<package>` tag is the only top-level element allowed in the manifest and there can only be one. All other tags and their contents are nested within it.

```xml
<package
    format="1"
    xmlns="https://wiki.freecad.org/Package_Metadata"
>
```

#### Attributes

- `format="NUMBER"`: Specifies the version of the format being used, currently only version `"1"` exists.
- `xmlns="NAMESPACE"`: Specifies the XML namespace being used. Must be set to `"https://wiki.freecad.org/Package_Metadata"`.

#### Required tags

For an addon you intend to publish, provide the following package metadata. The core XML parser also accepts partial manifests, so successful parsing alone does not validate a catalog submission. See [index requirements](addons-index).

- [`<name>`](#name)
- [`<version>`](#version)
- [`<date>`](#date)
- [`<description>`](#description)
- [`<maintainer>`](#maintainer)
- [`<license>`](#license)
- [`<content>`](#content)

#### Optional tags

- [`<icon>`](#icon) (recommended for display)
- [`<url>`](#url)
- [`<author>`](#author)
- [`<depend>`](#depend)
- [`<conflict>`](#conflict)
- [`<replace>`](#replace)
- [`<tag>`](#tag)
- [`<freecadmin>`](#freecadmin)
- [`<freecadmax>`](#freecadmax)
- [`<pythonmin>`](#pythonmin)


### `<name>` {#name}

**REQUIRED**

The displayed name of this package. Must only contain characters that are valid for filenames (disallowed characters are `/\?%*:|"<>`). Does *not* have to match the name of the repository. Serves as the canonical name of the Addon when another Addon declares it as a dependency.


### `<version>` {#version}

**REQUIRED**

A version number that follows either the [semantic versioning 2.0 standard](https://semver.org) (e.g. `1.0.2-beta`) or the [CalVer style](https://calver.org/) (e.g. `2021.12.08`). Note that you cannot include both types, and switching between types is not supported. Internally the code has no concept of which type is chosen, when comparing versions it performs a simple numerical comparison between each successive numeric component regardless of type. This cannot be left blank: some kind of version number *must* be assigned.

Note that you should increment this *anytime* you publish a change to your addon in a branch or tag that is listed in the Addon Index. Failing to do so results in an Addon with an "available update" to an identical version number, which is confusing to users. It's generally a best-practice to maintain a separate working branch for your day-to-day pushes, and only sync that branch to your actual listed release branch when you want to increment the version.


### `<date>` {#date}

**REQUIRED** (available from FreeCAD 0.21)

The date of the current version, in the format `YYYY-MM-DD` or `YYYY.MM.DD`. Required even if the version is CalVer style.


### `<description>` {#description}

**REQUIRED**

A concise (up to several sentences) text-only description of this package. No markup is supported. The Addon Manager will truncate overly-long descriptions, depending on the user's chosen view.


### `<maintainer>` {#maintainer}

**AT LEAST ONE REQUIRED** (multiple allowed)

The name of the person maintaining the package. All packages require a maintainer. For orphaned packages see below.

#### Attributes

- `email="name@domain.tld"` (required): Email address of the maintainer.

An orphaned package is one with no current maintainer. Orphaned packages should use the following maintainer information:

```xml
<maintainer email="no-one@freecad.org">No current maintainer</maintainer>
```


### `<license>` {#license}

**AT LEAST ONE REQUIRED** (multiple allowed)

SPDX short identifier of the license(s) for this package, e.g. `BSD-2-Clause`, `GPL-3.0-or-later`, `LGPL-2.1-or-later`. In order to assist machine readability, only include the license's SPDX short identifier (see [the SPDX site](https://spdx.org/licenses/)). For multiple licenses multiple separate tags must be used. A package will have multiple licenses if different source files have different licenses. Every license occurring in the source files should have a corresponding `<license>` tag. For any explanatory text about licensing caveats, please use the `<description>` tag. To specify that no license applies (e.g. "All rights reserved.") set this value to `UNLICENSED`. To specify a custom license without an SPDX identifier set this value to `SEE LICENSE IN <filename>`.

Commonly-used license strings for code (typically in a `LICENSE-Code` file):

- `Apache-2.0`
- `BSD-2-Clause`
- `BSD-3-Clause`
- `BSL-1.0`
- `GPL-2.0-or-later`
- `GPL-3.0-or-later`
- `LGPL-2.1-or-later`
- `LGPL-3.0-or-later`
- `MIT`
- `MPL-1.1`
- `CC0-1.0`

Commonly-used license strings for other non-code resources (typically in a `LICENSE-Resources` file):

- `CC-BY-SA-4.0`
- `CC0-1.0`

Use the exact SPDX identifier from the license that covers the file. The [Addon Manager license reader](https://github.com/FreeCAD/AddonManager/blob/main/addonmanager_licenses.py) recognizes some historical spellings. That normalization affects display only.

#### Attributes

- `file="FILE"` (optional): A path relative to the `package.xml` file containing the full license text. Many licenses require including the license text when redistributing the software. E.g. the Apache License, Version 2.0 states in paragraph 4.1: "You must give any other recipients of the Work or Derivative Works a copy of this License"


### `<content>` {#content}

**REQUIRED**

The `<content>` element contains one child per item. Each item can carry its own metadata. The item names are case-sensitive. Workbenches and the Addon Manager consume different types. See [Types of addon](types) for the recognized spellings, including CAM’s `<Postprocessor>`. A theme, for example, is a preference pack:

```xml
<content>
  <preferencepack>
    <name>Unicorn Sparkles Theme</name>
    <type>Theme</type>
    <tag>light</tag>
    <url type="readme">https://github.com/chennes/FreeCAD-themes/blob/main/Unicorn%20Sparkles%20Theme/Readme.md</url>
    <icon>sparkles.svg</icon>
    <file>Unicorn Sparkles Theme.qss</file>
    <file>Unicorn Sparkles Theme.cfg</file>
  </preferencepack>
</content>
```

The existence of most `<content>` items implies a set of subfolders, one for each content item, named exactly as the given name of the item. So for the example above, the package's folder structure is:

```
Package Directory/
  package.xml
  Unicorn Sparkles Theme/
    Unicorn Sparkles Theme.qss
    Unicorn Sparkles Theme.cfg
    sparkles.svg
```

See [Themes](themes) for complete theme-authoring instructions, including overlay stylesheets and the layout of multi-theme addons.

In addition to the other elements of `<package>`, content items can optionally provide information in `<icon>`, `<classname>`, `<file>`, `<subdirectory>`, and `<type>` tags (technically these can be provided to the root `<package>` tag as well, but they are generally unused there).

**Backwards-compatibility note:** to avoid having to restructure packages that pre-date this metadata standard, the optional [`<subdirectory>`](#subdirectory) tag is allowed to specify `./` as the subdirectory for a content item, in which case no subdirectory is required. This matches the pre-standard system where a single workbench was located at the top of the directory structure.


#### `<icon>` {#icon}

**REQUIRED for Workbenches**

The path to an icon file. If it is an icon for the top-level package this path is relative to the `package.xml` file itself. If the icon is an element of a `<content>` item, then the path is relative to the content's folder. The Addon Manager will display the top-level icon as the icon for the overall package. If no top-level icon is present, the first specified workbench icon will be used as the package icon.


#### `<subdirectory>` {#subdirectory}

**Optional**

Normally a content item is assumed to be located in a subdirectory with the same name as the item. In some cases, however, it is useful to explicitly specify the subdirectory. For example, many macros may be located within a single subdirectory, but each have their own entry in the `package.xml` file. It also provides backwards-compatibility support for packages that predate the `package.xml` file format specification, and do not follow the expected subdirectory structure. Often in these cases, a `<subdirectory>./</subdirectory>` is used to indicate that the item is not located in a subdirectory at all.


#### `<classname>` {#classname}

**REQUIRED for Workbenches**

For workbenches, the name of the Python main entry class. This is the class that FreeCAD will try to load on startup to locate the workbench's icon, which should be set as a member variable of the class. For example, if your workbench defines the following class (usually in `InitGui.py`):

```py
class MyNewWB:
    Icon="resources/icon.svg"
```

then the `package.xml` file expects:

```xml
<classname>MyNewWB</classname>
```


#### `<file>` {#file}

**Optional**

Provided for convenience to other tools, any number of other files may be listed here. Their use depends on the type of content. The [Addon Manager](https://github.com/FreeCAD/AddonManager/blob/main/addonmanager_installer.py) copies `.FCMacro` files in the installed tree into the user macro directory, except for packages containing preference packs.


#### `<type>` {#type}

**Optional**

Specifies a specialized sub-type of a content item. The most important use is `<type>Theme</type>` on a `<preferencepack>` content item: it causes FreeCAD to display the pack in the theme picker rather than only in the plain Preference-pack list. Without this tag, a preference pack containing theme files (a `.qss` stylesheet, color `.cfg`, etc.) is treated as a plain preference pack and is not offered as a theme. The theme picker began honoring this value in FreeCAD 1.0; on 0.21 and earlier the tag parses without error, but the pack is only ever offered as a plain preference pack. See [Themes](themes) for the full theme-authoring pattern.


### `<url>` {#url}

**Multiple allowed.** `repository` is required, and `readme`-type is highly recommended.

A Uniform Resource Locator for the package's website, bug tracker, source repository, zip download link, readme file, or documentation (as specified by the `type` attribute, see below).

When specifying the `readme` type, a raw link to a plain Markdown version of the README should be provided. For example, on GitHub, this is a `raw`-type link such as `https://github.com/FreeCAD/Addons/raw/main/README.md`, or on a GitLab instance, `https://gitlab.com/opensimproject/cfdof/-/raw/master/README.md` (note the slightly different URL format between the two).

It is a good idea to include `<url>` tags pointing users to your package's online resources. The Addon Manager lists these URLs and provides clickable links to them in the package description.

#### Attributes

- `type="TYPE"` (required): The type should be one of the following identifiers: `website`, `bugtracker`, `repository`, `readme`, `documentation`, or `discussion`. The `discussion` type is available from FreeCAD 0.21; earlier versions fall back to treating it as `website`.
- `branch="BRANCH"` (required for `type="repository"`): The name of the branch to check out to obtain this package. Must correspond to the branch or tag that this package.xml file lives on.


### `<author>` {#author}

**Multiple allowed**

The name of a person who is an author of the package, as acknowledgement of their work and potentially for questions.

#### Attributes

- `email="name@domain.tld"` (optional): Email address of author.


### `<depend>` {#depend}

**Multiple allowed**, at least one required for bundles.

Use the `type` attribute to specify whether the dependency is an external addon, an internal FreeCAD module, or a Python package. An untyped dependency uses automatic resolution. See the [Addon Manager dependency resolver](https://github.com/FreeCAD/AddonManager/blob/main/Addon.py) and [Python dependencies](dependency).

A `bundle` content item is expected to contain multiple `<depend>` elements, one for each external addon being "bundled". Note that the bundling is not literal, in the sense that the bundle is not expected to actually contain the source code of the dependency, but only to declare that it must be installed by the Addon Manager as part of installing the bundle.

#### Attributes

The manifest format accepts the following version comparison attributes. Installation support depends on the dependency type and Addon Manager version. Python package versions come from the [per-interpreter constraints](dependency). See the [dependency resolver](https://github.com/FreeCAD/AddonManager/blob/main/Addon.py).

- `version_lt="VERSION"` (optional): The dependency to the package is restricted to versions less than the stated version number.
- `version_lte="VERSION"` (optional): The dependency to the package is restricted to versions less or equal than the stated version number.
- `version_eq="VERSION"` (optional): The dependency to the package is restricted to a version equal than the stated version number.
- `version_gte="VERSION"` (optional): The dependency to the package is restricted to versions greater or equal than the stated version number.
- `version_gt="VERSION"` (optional): The dependency to the package is restricted to versions greater than the stated version number.
- `optional="true|false"` (available from FreeCAD 0.21): If `optional` is `true`, then the dependency is treated as optional when the Addon is installed using the Addon Manager. In general this means that a failure to install the dependency does not prevent the Addon from installing, and the user may be prompted about whether they want to install it.
- `type="automatic|addon|internal|python"` (available from FreeCAD 0.21): Optional, defaults to `automatic`, but setting the true value directly is strongly recommended. Indicates what this dependency statement refers to. `addon` is for external addons, `internal` is for internal workbenches and `python` indicates a Python package dependency. Including the specific `type` is recommended to ensure the correct dependency is identified.

##### Type: internal

Declare an internal module when your addon needs functionality supplied by the FreeCAD installation. For example, use `<depend type="internal">cam</depend>` for CAM. Look up the exact identifiers in the [Addon Manager’s internal workbench mapping](https://github.com/FreeCAD/AddonManager/blob/main/Addon.py).

### `<conflict>` {#conflict}

**Multiple allowed**

Declares a package name with which this package conflicts. This package and the conflicting package should not be installed at the same time.

#### Attributes

See [`<depend>`](#depend).


### `<replace>` {#replace}

**Multiple allowed**

Declares a package name that this package is intended to replace.

#### Attributes

See [`<depend>`](#depend).


### `<tag>` {#tag}

A simple text tag used for categorization when using a package manager. Multiple `<tag>` elements may be specified.


### `<freecadmin>` {#freecadmin}

An inclusive lower bound on the FreeCAD version supported by the package or workbench item. Coordinate published branch bounds with the [Addon Index](addons-index). See [Version compatibility](compatibility).


### `<freecadmax>` {#freecadmax}

An inclusive upper bound. Omit it if you have no known upper limit. The [compatibility guide](compatibility) explains how this bound affects installation and startup.


### `<pythonmin>` {#pythonmin}

**Available from FreeCAD 0.21**

Set the minimum Python version your addon needs, for example `<pythonmin>3.11</pythonmin>`. The [Addon Manager installer](https://github.com/FreeCAD/AddonManager/blob/main/addonmanager_installer_gui.py) compares it with the Python interpreter running FreeCAD.

## Examples

Note that comments (the text between `<!--` and `-->`) are ignored by the XML parser, and are not a required part of the file format. They are provided here for information purposes and may be omitted from the final `package.xml` if desired.


### Simple workbench-only package

A simple workbench-only package (for example, to add a metadata file to a package that predates this metadata format):

```xml
<?xml version="1.0" encoding="UTF-8" standalone="no" ?>
<package format="1" xmlns="https://wiki.freecad.org/Package_Metadata">
  <name>Legacy Workbench</name> <!-- What the Addon Manager displays to users -->
  <description>Text that the Addon Manager shows for the Addon. Remember that Addon Manager's compact view only shows the first sentence or so.</description>
  <version>1.0.1</version> <!-- Semantic versioning (1.2.3-beta) or CalVer-based, (2022.01.07) -->
  <date>2022-01-07</date> <!-- Date of the last update to the version number -->
  <maintainer email="your_address@null.com">Your Name</maintainer>
  <license file="LICENSE">LGPL-2.1-or-later</license> <!-- Make sure you actually have this file in your Addon repo if the license requires it -->
  <url type="repository" branch="main">https://github.com/chennes/FreeCAD-Package</url> <!-- Don't forget to update the branch name here -->
  <url type="readme">https://github.com/chennes/FreeCAD-Package/raw/main/README.md</url> <!-- Link to the README markdown document -->
  <icon>Resources/icons/PackageIcon.svg</icon> <!-- If you include your icon here, you don't have to submit it to the main FreeCAD repo -->

  <content>
    <workbench>
      <classname>MyLegacyWorkbench</classname> <!-- Must match class name in InitGui.py -->
      <subdirectory>./</subdirectory>
    </workbench>
  </content>

</package>
```


### Complex multi-component package

```xml
<?xml version="1.0" encoding="UTF-8" standalone="no" ?>
<package format="1" xmlns="https://wiki.freecad.org/Package_Metadata">
  <name>Example Package Format</name>
  <description>An example of the package.xml file format</description>
  <version>2022.01</version>
  <date>2022-01-07</date>
  <maintainer email="no-one@freecad.org">No Maintainer</maintainer>
  <license file="LICENSE">GPL-3.0-or-later</license>
  <url type="repository" branch="main">https://github.com/chennes/FreeCAD-Package</url>
  <icon>PackageIcon.svg</icon>

  <content>
    <preferencepack>
      <name>FreeCAD Classic Colors</name>
      <description>FreeCAD default colors for core app and included Mods.</description>
      <version>1.0.0</version>
      <type>Theme</type>
      <tag>color</tag>
      <tag>stylesheet</tag>
      <tag>light</tag>
      <file>FreeCAD Classic Colors.qss</file>
      <file>FreeCAD Classic Colors.cfg</file>
    </preferencepack>
    <workbench>
      <name>Metadata Creation Workbench</name>
      <description>A set of tools to assist in creation of package.xml metadata files</description>
      <classname>MetadataCreationWorkbench</classname>
      <subdirectory>MCW</subdirectory>
      <icon>Resources/mcw.svg</icon>
      <tag>developers</tag>
      <version>0.9.0-alpha</version>
    </workbench>
    <macro>
      <name>Problem Solver 9000</name>
      <description>Deletes all emails in your inbox</description>
      <subdirectory>./</subdirectory>
      <file>PS9000.FCMacro</file>
    </macro>
  </content>

</package>
```


### Package with dependencies

```xml
<?xml version="1.0" encoding="UTF-8" standalone="no" ?>
<package format="1" xmlns="https://wiki.freecad.org/Package_Metadata">
  <name>Example with Dependencies</name>
  <description>An example of the package.xml file format</description>
  <version>1.0.1-beta3</version>
  <date>2022-01-07</date>
  <maintainer email="no-one@freecad.org">No Maintainer</maintainer>
  <license file="LICENSE">GPL-3.0-or-later</license>
  <url type="repository" branch="main">https://github.com/chennes/FreeCAD-Package</url>
  <icon>PackageIcon.svg</icon>

  <content>
    <workbench>
      <name>Metadata Creation Workbench</name>
      <description>A set of tools to assist in creation of package.xml metadata files</description>
      <classname>MetadataCreationWorkbench</classname>
      <subdirectory>MCW</subdirectory>
      <icon>Resources/mcw.svg</icon>
      <tag>developers</tag>

      <depend>FEM</depend>
      <depend version_gte="0.3.0">Curves workbench</depend>
      <depend version_gte="3.3" version_lt="4">Steel column</depend>

      <depend optional="true" type="python">markdown</depend>
      <depend type="addon">TabBar</depend>

      <!-- If this package is installed, the Addon Manager may warn the user to remove it -->
      <replace>Metadata Creation Workbench Beta</replace>

      <!-- An unresolvable conflict to prevent installation on, e.g. a specific build -->
      <conflict condition="$BuildRevision==24267">Do not use with build 24267</conflict>

      <!-- Python package dependencies (no support for version information) -->
      <depend type="python">matplotlib</depend>
      <depend>some_other_package</depend> <!-- Assumed to be a Python dependency because it's unrecognized -->
    </workbench>
  </content>

</package>
```


### Workbench addon

A complete `package.xml` for a workbench-style addon, formatted in the Academy's preferred style: [Package.xml](Package.xml)


### Toolbar extension

A `package.xml` for an addon that uses the `<other/>` content type to ship a toolbar extension to an existing workbench: [Toolbar.xml](Toolbar.xml)
