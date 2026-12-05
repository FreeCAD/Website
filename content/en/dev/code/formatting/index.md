---
title: Code Formatting Guidelines
description: Guidelines for code formatting in C++ and Python.
weight: 3
---

FreeCAD runs formatting and hygiene checks on selected paths. The hook configuration defines the versions, arguments, included directories and exclusions for the branch you are changing. [Hook configuration](https://github.com/FreeCAD/FreeCAD/blob/main/.pre-commit-config.yaml) · [Module and toolchain conventions](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/writing-code.md#respect-module-and-toolchain-conventions)

## Copyright

Follow the handbook guidance on new file headers and preserve existing authorship. [SPDX annotations and header examples](/dev/code/copyright)

## Setting up pre-commit

From the source root of a [Pixi checkout](/dev/setup/build#pixi), run `pixi run pre-commit install`. With a separately installed pre-commit, run `pre-commit install` instead. The hooks check staged files when you commit. Inspect any edits they make and stage the changes you intend to keep.

To check specific files before committing, pass their repository-relative paths to `pixi run pre-commit run --files`.

## C++

The C++ hook uses clang-format. Configure your editor to read the [repository style](https://github.com/FreeCAD/FreeCAD/blob/main/.clang-format). For additional checks such as clang-tidy, consult the [lint workflow](https://github.com/FreeCAD/FreeCAD/blob/main/.github/workflows/sub_lint.yml).

## Python

The Python formatting hook uses Black. The hook definition specifies the arguments and excluded files. Follow the style already used in surrounding code for paths outside hook coverage. [Python formatting hook](https://github.com/FreeCAD/FreeCAD/blob/main/.pre-commit-config.yaml)

## Inline documentation

Document the contract of public APIs and explain any parameters, ownership rules or return values that callers need to know. The [C++ API documentation examples](/dev/code/cpp#api-documentation) illustrate FreeCAD's Doxygen conventions.
