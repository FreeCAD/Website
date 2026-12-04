---
title: Python Binding
description: Create a Python Binding for C++.
weight: 11
---

FreeCAD exposes C++ classes and module functions to Python. To change an existing binding, first locate its public declaration, its C++ implementation and the CMake rule that builds it. The binding generator manual describes the declaration syntax and the supported decorators. [Binding system manual](https://github.com/FreeCAD/FreeCAD/blob/main/src/Tools/bindings/readme.md)

## Expose a C++ class

The `Base.Axis` binding shows how the pieces fit together.

1. Declare the Python API in a `.pyi` file beside the class. `Axis.pyi` describes its constructor overloads, properties and methods, including the docstrings visible to callers. [Axis declaration](https://github.com/FreeCAD/FreeCAD/blob/main/src/Base/Axis.pyi)
2. Implement the bridge in C++. `AxisPyImp.cpp` includes the generated wrapper, converts Python arguments, calls methods on the underlying `Base::Axis` and converts results back to Python. See `getDirection` and `setDirection` for a complete property implementation. [Axis binding implementation](https://github.com/FreeCAD/FreeCAD/blob/main/src/Base/AxisPyImp.cpp)
3. Register the class with the module's build rules. The Base module calls `generate_from_py(Axis)` and includes the implementation in its sources. Rebuild the affected target after editing the declaration. [Base build rules](https://github.com/FreeCAD/FreeCAD/blob/main/src/Base/CMakeLists.txt)

For a module-level API, inspect the existing module before choosing a registration mechanism. FreeCAD also has hand-written bindings and module declarations. [Part module functions](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/Part/App/AppPartPy.cpp) · [FreeCAD module declarations](https://github.com/FreeCAD/FreeCAD/blob/main/src/App/FreeCAD.module.pyi)

## Verify a binding change

In the rebuilt FreeCAD Python console, exercise the changed method with representative arguments and inspect its help text. Add the behavior to the appropriate test suite. Regenerate the [public typing stubs](/dev/tech/python-stubs) and review compatibility for scripts or addons using the existing signature. [Testing and validation](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/testing-and-validation.md) · [Contribution requirements](https://github.com/FreeCAD/FreeCAD/blob/main/CONTRIBUTING.md)
