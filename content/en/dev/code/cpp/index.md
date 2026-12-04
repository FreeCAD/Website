---
title: C++ practices
description: C++ practices.
weight: 4
---

FreeCAD’s contributor guidelines cover the design and review decisions that commonly arise in a C++ change.

| Question | Contributor guideline |
| --- | --- |
| How do I change an existing API or choose a type? | [Check the contract](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/writing-code.md#establish-the-contract) and [identify ownership](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/writing-code.md#use-types-and-ownership-to-explain-intent) |
| Where should a helper or a dependency live? | [Identify the owning layer](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/architecture.md#identify-the-owner) and [decide how much to share](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/code-reuse.md#decide-how-much-to-share) |
| When does a guard, name or comment improve a change? | [Make the main path readable](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/writing-code.md#make-the-main-path-readable), [check the case for a guard](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/writing-code.md#guards-should-describe-real-cases) and [document intent](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/writing-code.md#comments-headers-and-generated-code) |
| How should I test the change? | [Choose coverage](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/testing-and-validation.md#choose-coverage-from-the-failure-and-the-risk) and [run FreeCAD’s tests](/dev/tech/tests/) |

The [compiler setup](https://github.com/FreeCAD/FreeCAD/blob/main/cMake/FreeCAD_Helpers/CompilerChecksAndSetups.cmake) defines the C++ standard for your branch. For general C++ guidance, see the [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines).

## Scope helper functions {#avoid-anonymous-namespaces}

An anonymous namespace keeps a helper private to its translation unit. A test in another translation unit can exercise the helper through the public operation that calls it.

## Algorithms and data structures

To test whether any coordinate is invalid, `std::ranges::any_of` stops as soon as the predicate finds a non-finite value.

```cpp
#include <algorithm>
#include <cmath>
#include <vector>

bool hasInvalidCoordinate(const std::vector<double>& coordinates)
{
    return std::ranges::any_of(coordinates, [](double value) {
        return !std::isfinite(value);
    });
}
```

## Conditionals

### Ternary operator

Use a conditional expression when selecting one of two values. The result can be initialized as a constant.

```cpp
const int radius = isSelected ? selectedRadius : defaultRadius;
```

## Const correctness

Use `const` for a value that should remain fixed after initialization. A const reference or pointer to const also expresses how a caller may access an object. Use `constexpr` for a value needed in a constant expression. A constexpr function can also be called with runtime inputs.

## Enums

A scoped enum makes modes such as `SelectionMode::Add` visible at the call site. For a mode stored in a document, check the [persistence guidance](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/documents-and-geometry.md#preserve-persisted-meanings) before changing its representation.

## Minimize getters and setters

Use a struct with public fields for simple data such as the counts below. If a class owns an invariant, expose the operation that keeps its fields consistent.

## Appropriate typing

### The use of `auto`

A structured binding can name the parts of a map entry. Here `const auto&` binds to the existing key and value.

```cpp
for (const auto& [name, value] : properties) {
    writeProperty(name, value);
}
```

## Initialization

Initialize values before reading them and declare local variables close to their first use. In-class member initializers give constructors a common default. Use a constructor initializer list when a member depends on a constructor argument.

```cpp
struct DisplayOptions {
    bool showAxes = true;
    unsigned int lineWidth = 1;
};
```

## Lambdas

A lambda passed to a Qt signal can run after the function that connected it returns. When capturing a reference, check that the referenced object lives until the last call. For cleanup that belongs at scope exit, see [FreeCAD’s scope and resource examples](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/writing-code.md#let-scope-restore-state).

## Avoid macros

Prefer a typed function or constant when it expresses the operation. Some macros are part of FreeCAD's public infrastructure, including property registration and Qt signals and slots. Follow the established registration pattern in the module you are changing.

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

## Out parameters

A named result gives the caller access to individual counts and supports structured binding.

```cpp
struct Counts {
    int vertices;
    int edges;
};

Counts topologyCounts(const Shape& shape);
```


## Static

Use file-local scope for implementation details. For shared mutable state, make the owner and lifetime explicit, particularly when multiple documents or threads can call the code. A function-local static retains its state across calls.


## Avoid variable sets

If several variables hold the same kind of data and the code repeats an operation for each, use a container. Give each field a name when the meaning of a pair of numbers would otherwise be ambiguous.

```cpp
struct ButtonSize {
    std::string_view label;
    int width;
    int height;
};

constexpr std::array<ButtonSize, 2> buttons {{
    {"Apply", 80, 24},
    {"Close", 80, 24},
}};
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

In this section we will propose a number of code conventions to make concurrent code easier to maintain, especially for other developers than the author.

### Mark logically grouped variables

Often locks or mutexes protect variables that logically belong together (if one changes, another variable is very likely to change as well).  An example is some data structure that has a buffer and it needs to maintain the number of items in the buffer.  If adding to the datastructure can happen concurrently, then both the buffer variable and the number of items variable need to be protected at the same time.  In such cases, it is very helpful to explicitly mark what the lock or mutex is protecting.

```cpp
std::mutex taskMutex;
// This mutex protects the queue and the active worker count:
// ////////
std::queue<std::function<void()>> tasks;
int active_worker_count = 0;
// ////////
```

If you operate on one of these variables that is governed by the lock, you need to make sure that you hold the lock.  See also [CP.50](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rconc-mutex).

### Combine operations that need one lock {#adopt-and-in-function-names-for-atomic-actions}

Checking whether a queue is empty and then taking its front item in separate calls allows another thread to remove the item between the calls. Provide one operation that checks and removes the item while holding the same lock. For example, a `tryPop()` method can return an empty `std::optional` when there was no work. The caller can then process the returned item after the lock is released.

### Name condition variables according to what they wait for

Name a condition variable after the change its waiters care about. FreeCAD’s application class has separate condition variables for recompute requests and recompute state changes. For their predicates, locking and notification sites, see [Application.h](https://github.com/FreeCAD/FreeCAD/blob/main/src/App/Application.h) and [Application.cpp](https://github.com/FreeCAD/FreeCAD/blob/main/src/App/Application.cpp).

### Document new concepts introduced for concurrency

Describe the shared state, the thread allowed to change it, and the condition that wakes another thread. For a FreeCAD example, see the [asynchronous document recompute documentation](https://github.com/FreeCAD/FreeCAD/blob/main/src/Doc/AsyncRecompute.dox).
