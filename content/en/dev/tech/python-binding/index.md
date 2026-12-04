---
title: Python Binding
description: Create a Python Binding for C++.
weight: 11
---

## Background

It becomes necessary at times to expand the FreeCAD API further by exposing functions that are available in the source code in C++ to Python. This process is generally referred to as creating a binding.

For this example, we will look at the wrapper for the Base::Axis C++ class. The [binding system manual](https://github.com/FreeCAD/FreeCAD/blob/main/src/Tools/bindings/readme.md) describes the declaration format.

You must create:

* A `.pyi` declaration, for example [Axis.pyi](https://github.com/FreeCAD/FreeCAD/blob/main/src/Base/Axis.pyi).
* A C++ implementation, for example [AxisPyImp.cpp](https://github.com/FreeCAD/FreeCAD/blob/main/src/Base/AxisPyImp.cpp).

Edit the appropriate [CMakeLists.txt](https://github.com/FreeCAD/FreeCAD/blob/main/src/Base/CMakeLists.txt) file to add references to these two files.

## Implementation C++ File

The implementation C++ file `YourClassPyImp.cpp` provides the "glue" that connects the C++ and Python structures together, effectively translating from one language to the other. See `getDirection` and `setDirection` in [AxisPyImp.cpp](https://github.com/FreeCAD/FreeCAD/blob/main/src/Base/AxisPyImp.cpp).

The basic structure of a program to expose functionality to Python is something like this:

* get the Py object parameters and convert them to C++ variables using PyArg_ParseTuple(),
* use various C++ routines from OpenCascade and/or FreeCAD to produce the desired result,
* convert the C++ result into a Python object using routines like `PyLong_FromLong()` or `Py::asObject()`,
* return the Py object.

## See also

- [Part module functions](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/Part/App/AppPartPy.cpp)
- [Python stubs](/dev/tech/python-stubs/)
