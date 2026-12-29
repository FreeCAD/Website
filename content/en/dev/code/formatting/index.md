---
title: Code Formatting Guidelines
description: Guidelines for code formatting in C++ and Python.
weight: 3
---

FreeCAD is written primarily in C++ and Python (with a few files in other languages such as CMake). To smooth the process of merging new contributions it is desirable to minimize formatting changes to existing code, and to use a uniform code formatting style when writing new code.

## Copyright

Every file in the FreeCAD project should contain [SPDX Annotations](/dev/code/copyright/) if possible.

## Setting up pre-commit

For the sections of the code that have already been auto-formatted, we use [git pre-commit hooks](https://git-scm.com/book/en/v2/Customizing-Git-Git-Hooks) to enforce that formatting. We use the [pre-commit](https://pre-commit.com/) framework to install and manage our hooks. From the source root of a [Pixi checkout](/dev/setup/build/#pixi), run `pixi run pre-commit install`. With a separately installed pre-commit, run `pre-commit install`.

When making a new commit, the hooks examine your changed files and ensure that they follow the appropriate formatting for the section of code you are working on. See the [hook configuration](https://github.com/FreeCAD/FreeCAD/blob/main/.pre-commit-config.yaml) for the files and tools it covers.

## C++

FreeCAD's codebase currently includes a [.clang-format](https://github.com/FreeCAD/FreeCAD/blob/main/.clang-format) file. Many IDEs will automatically apply these settings when editing files. [Lint workflow](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/sub_lint.yml)

## Python

The Python formatting hook uses Black. Developers working on an existing module should format their code in the prevailing style of the module they are working in. [Python formatting hook](https://github.com/FreeCAD/FreeCAD/blob/main/.pre-commit-config.yaml)

## Inline documentation

You will find a mix of different generations of comment-based inline documentation systems in the code base depending on when the code was written. See the [C++ API documentation examples](/dev/code/cpp#api-documentation).
