---
title: Creating an Addon
description: First steps to create an Addon.
weight: 1
---

There are two main ways to scaffold a new FreeCAD addon:

- The [GitHub template repository](https://github.com/FreeCAD/Addon-Template/tree/main): is a minimal addon of any type.
    - Option 1: git clone
    - Option 2: download the zip version from github, and unzip in local dir.
- The [cookiecutter template](https://github.com/FreeCAD/Addon-Template/tree/cookie): driven by the Python `cookiecutter` CLI, tailored to generating a minimal Addon with optional examples.

## GitHub Template

The [Addon-Template](https://github.com/FreeCAD/Addon-Template/tree/main) repository describes itself as an

> Addon example that's easy to make your own.

> **Important:** All files in the template repository are examples for a fictional addon. The `CONTRIBUTING.md` file is for the addon, not for the template.

### Usage

To use the template:

1. Click the green `Use this template` button on the [Addon-Template](https://github.com/FreeCAD/Addon-Template/tree/main) repository page.

2. Click on `Create a new repository`. This opens a dialog for creating the new repository.

3. Select the account to create the repository in and give it a simple name (typically the name of your addon).

4. After your repository is created, customize the [License](license) for your addon and any other metadata.

For a file-by-file breakdown of what the template ships with, see [Addon layout](layout).

## Cookiecutter

An alternative to the GitHub template, particularly for those interested in creating a full workbench (as opposed to a simpler addon like a theme, macro, or CAM machine), is to use the [cookiecutter](https://cookiecutter.readthedocs.io)-based mechanism in the [`cookie` branch of the template](https://github.com/FreeCAD/Addon-Template/tree/cookie).

Run the generator from the directory where you want the new repository. If you use uv, the command is:

```shell
uvx cookiecutter https://github.com/FreeCAD/Addon-Template.git --checkout cookie
```

Choose the addon name, Python module name, license, and repository details when prompted. The template maintains the [current prompts and defaults](https://github.com/FreeCAD/Addon-Template/blob/cookie/cookiecutter.json).

Link or copy the generated directory into the user `Mod` directory of the FreeCAD installation you want to test. Restart FreeCAD and select the workbench. See [Installing your addon locally](install).
