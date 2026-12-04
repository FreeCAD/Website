---
title: C++ practices
description: C++ practices.
weight: 4
---

Most rules presented here cover the same things as the very good [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines).
Whenever something is not covered or you are in doubt - don't hesitate to consult it - it is a very good source of information.

[FreeCAD contributor guidelines](https://github.com/FreeCAD/FreeCAD/tree/main/contrib/guidelines) · [C++ compiler settings](https://github.com/FreeCAD/FreeCAD/blob/main/cMake/FreeCAD_Helpers/CompilerChecksAndSetups.cmake)

## Conditionals

### Ternary operator

You can reduce six lines:

```cpp
int r; // can’t be const

if (x == 2) {
    r = 2;
} else {
    r = 3;
}
```

to one, with a single assignment, no curly braces, no repetition, and
const option:

```cpp
const int r = x == 2 ? 2 : 3;
```

This works especially great for simplifying return statements.

## Avoid magic literals

“Magic” literals placed directly in code offer no clue as to what exactly
is being specified or its origin, and no clue if the same data is used
elsewhere. Comprehension and maintenance burden.

To document what the magic literal is, use a suitable named constant.

Instead of this:

```cpp
displayLines(80);
```

Do the following instead:

```cpp
constexpr unsigned standardScreenLength {80};
displayLines(standardScreenLength);
```

## API Documentation

API Documentation in FreeCAD consists of two main types of documentation.  **Topics** explain the concepts behind the code and **API documentation strings** explain the code itself.  Both are important but topics are especially valued.

Although it is not strictly required, developers are highly encouraged to write API documentation when applicable.  Note that it **is required** to make current API documentation up-to-date with changes that are made to the code.  This section presents a set of guidelines for that documentation.

### General guidelines

- Be as complete as possible with each item (classes, enums, public and protected members) in a file having a documentation string.
- Minimize the vertical space.  So, when possible, use a single line with `///` or `///<` for enum items (see below).
- In general, do not document C++ concepts such as destructors, friends, or constructors, except when there are arguments or if something special happens.

### Syntax

Doxygen supports two different types of syntax for commands, those with a backslash (e.g. `\brief`) and those with an `@` symbol (`@brief`).  The `@`-prefixed version is more prevalent in the FreeCAD source code and is the preferred style for new documentation.

For a single line API documentation comment, for example commenting a function, use `/// Your comment.` without using `@brief` and ending with a full stop.  Example:

```cpp
    /// Get the transaction ID of this transaction.
    int getID() const;
```

For multiple lines, use `/**` to start the docstring.  The documentation starts on the next line with a `@brief` command that ends with a full stop and then a line break.  In the case below, there are details after which the `@param[in]` and `@return` commands document the parameters and return statement, respectively.

```cpp
    /**
     * @brief Check whether the passed name is valid.
     *
     * If a name is null or an empty string it is considered invalid, and valid
     * otherwise.
     *
     * @param[in] name The name to check.
     * @return True if the name is valid, false otherwise.
     */
    static bool isValidName(const char* name);
```

Keep the number of added lines to a minimum.  For example, use `///<` to keep the comments on the same line:

```cpp
    /// The status of the transaction object.
    enum Status
    {
        New, ///< A new object is added to the document.
        Del, ///< An object is deleted from the document.
        Chn ///< An object is changed in the document.
    } status {New};
```

Use a single line to separate the documentation of different functions to make clearer to which function the documentation string belongs:

```cpp
    /// Generate a new unique transaction ID.
    static int getNewID();

    /// Get the last transaction ID.
    static int getLastID();
```

To prevent Doxygen from automatically creating an irrelevant or undesired link use a `%` prefix.  For example, since there is a namespace `Base` in FreeCAD, use `%Base` as shown in the example below to prevent Doxygen to create a link here to the `Base` package:

```cpp
/**
 * @brief %Base class of all properties.
 * @ingroup PropertyFramework
 *
 * This is the base class of all properties.  Properties are objects that are
 * ...
 */
```

It is possible to use Markdown syntax in doc comments.  For example, a Markdown list:

```cpp
    /**
     * @brief A multi index container for holding the property spec.
     *
     * The multi index has the following index:
     * - a sequence, to preserve creation order
     * - hash index on property name
     * - hash index on property pointer offset
     */
    mutable bmi::multi_index_container<
        PropertySpec,
        bmi::indexed_by<
		...
    > propertyData;
```

### Placing API documentation

The [Doxygen main page](https://github.com/FreeCAD/FreeCAD/blob/main/src/Doc/mainpage.dox.in) introduces the [published API reference](/api/) and its topic groups.

FreeCAD groups related classes in `.dox` files. For example, [the App topics](https://github.com/FreeCAD/FreeCAD/blob/main/src/App/core-app.dox) describe the document, property and expression frameworks. [Document.h](https://github.com/FreeCAD/FreeCAD/blob/main/src/App/Document.h) uses `@ingroup DocumentGroup` to connect a class to that explanation.

### Specific guidelines

| What to document | Convention and example |
| --- | --- |
| Namespace or framework | Use `@namespace`, `@defgroup` and `@ingroup` in the module’s topic file. See [the App overview](https://github.com/FreeCAD/FreeCAD/blob/main/src/App/core-app.dox). |
| Public class or method | Put the contract beside the declaration in the header. Explain inputs, outputs and exceptions when callers need them. See [Property.h](https://github.com/FreeCAD/FreeCAD/blob/main/src/App/Property.h). |
| Enum value | Use a trailing `///<` comment to document an individual enumerator. See [Transactions.h](https://github.com/FreeCAD/FreeCAD/blob/main/src/App/Transactions.h). |
| Template parameter | Explain its role with `@tparam`. See [Document.h](https://github.com/FreeCAD/FreeCAD/blob/main/src/App/Document.h). |
| Overloads with the same contract | Use `@copydoc` to share documentation, or `@copydetails` to reuse its detailed portion. See [MappedName.h](https://github.com/FreeCAD/FreeCAD/blob/main/src/App/MappedName.h) and [Application.h](https://github.com/FreeCAD/FreeCAD/blob/main/src/App/Application.h). |

Use documentation comments (`///` or `/** … */`) for grouping commands such as `@{` and `@}`. The [Doxygen manual](https://www.doxygen.nl/manual/docblocks.html) explains how it recognizes these blocks.

## Recommendations for concurrency

### Mark logically grouped variables

Often locks or mutexes protect variables that logically belong together (if one changes, another variable is very likely to change as well).  An example is some data structure that has a buffer and it needs to maintain the number of items in the buffer.  If adding to the datastructure can happen concurrently, then both the buffer variable and the number of items variable need to be protected at the same time.  In such cases, it is very helpful to explicitly mark what the lock or mutex is protecting.

```cpp
std::mutex taskMutex;
// This mutex protects the queue and the active worker count:
std::queue<std::function<void()>> tasks;
int active_worker_count = 0;
```

If you operate on one of these variables that is governed by the lock, you need to make sure that you hold the lock.  See also [CP.50](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rconc-mutex).

### Name condition variables according to what they wait for

Naming condition variables well can make the code more readable. See [Application.h](https://github.com/FreeCAD/FreeCAD/blob/main/src/App/Application.h) and [Application.cpp](https://github.com/FreeCAD/FreeCAD/blob/main/src/App/Application.cpp) for the recompute condition variables and their predicates.

### Document new concepts introduced for concurrency

If new concepts are introduced for concurrency, document the logic well and try to explain the state that needs to be maintained. [Asynchronous document recompute](https://github.com/FreeCAD/FreeCAD/blob/main/src/Doc/AsyncRecompute.dox)
