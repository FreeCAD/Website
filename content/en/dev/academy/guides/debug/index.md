---
title: Develop - Debugging
description:
weight: 12
---

When something inside an addon goes wrong, FreeCAD provides several ways to investigate, ranging from quick instrumentation through full attached-debugger sessions. This page covers the practical options in roughly increasing order of involvement.

## Quick instrumentation

For a one-off "what is this value?" question, the fastest approach is to print into the Report view through `FreeCAD.Console`:

```py
FreeCAD.Console.PrintMessage(f"selection has {len(FreeCADGui.Selection.getSelection())} objects\n")
```

See [Logging & console](log) for the full set of console functions and when each is appropriate. Quick instrumentation is appropriate when:

- The question is small and self-contained.
- You can edit, save, and reload the affected file without restarting FreeCAD.
- You only need a few values, not a full call-stack inspection.

For anything more involved, move to one of the interactive options below.

## `breakpoint()` and `pdb`

Python's standard library provides `pdb`, an interactive command-line debugger, and a built-in `breakpoint()` that drops into it by default. In a regular Python script, calling `breakpoint()` halts execution at that line and presents a `(Pdb)` prompt for stepping, inspecting variables, and continuing.

A `pdb` session needs an interactive input stream. How you launch FreeCAD determines whether you have an attached terminal. If your build has no interactive terminal, use the IDE attachment workflow below.

## Reading the Report view

When a command fails with an unhandled exception, FreeCAD writes the traceback to the Report view (**View → Panels → Report view**). The Report view does not pop up a dialog by default; users and addon authors alike sometimes click a button, see no visible result, and miss that the traceback is sitting in a panel they have not opened.

Habits worth forming:

- Open the Report view at startup and dock it where it remains visible during development.
- When a command appears to do nothing, check the Report view first.
- For FreeCAD core's own debug output, enable the **Log** category from the Report view's context menu. By default the Report view shows `PrintMessage`, `PrintWarning`, and `PrintError` but suppresses `PrintLog`.

## Attaching VS Code with `debugpy`

For step-through debugging with persistent breakpoints, variable inspection, and conditional pauses, attach Visual Studio Code to FreeCAD's Python process via the `debugpy` package.

### One-time setup

Install `debugpy` in the Python environment used by your development build, then try `import debugpy` in FreeCAD’s Python console. In a Pixi checkout, run installation and debugging commands from that checkout’s environment. Packaged builds can use a different interpreter from the system Python. See [debugpy’s installation and attachment instructions](https://github.com/microsoft/debugpy) and [FreeCAD’s development setup](/dev/setup/).

### Code-side setup

At the entry point of interest (a command's `Activated()`, the workbench's `Initialize()`, the start of a long-running operation), insert:

```py
import debugpy

debugpy.listen(("localhost", 5678))
print("Waiting for debugger to attach...")
debugpy.wait_for_client()
```

`listen()` opens a TCP port (`5678` is the conventional default). `wait_for_client()` blocks until VS Code attaches; FreeCAD's GUI will appear frozen during this wait, which is expected behaviour.

### VS Code launch configuration

In your project's `.vscode/launch.json`:

```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Attach to FreeCAD",
            "type": "debugpy",
            "request": "attach",
            "connect": { "host": "localhost", "port": 5678 },
            "pathMappings": [
                {
                    "localRoot": "${workspaceFolder}",
                    "remoteRoot": "${workspaceFolder}"
                }
            ]
        }
    ]
}
```

The `pathMappings` block tells VS Code that the file paths the debugger reports correspond to files in the workspace. When your addon is symlinked into the user `Mod/` directory rather than copied, set `remoteRoot` to the symlink target (which FreeCAD reports as `__file__`) and `localRoot` to the workspace path where you edit. Without correct mappings, breakpoints set in VS Code will be marked "unverified" and will never trigger.

### Attaching

1. Start FreeCAD and trigger the code path that calls `debugpy.listen()` / `wait_for_client()`. FreeCAD's GUI will freeze.
2. In VS Code, run the **Attach to FreeCAD** configuration.
3. Set breakpoints in VS Code. Execution resumes from `wait_for_client()` and halts at any breakpoint subsequently reached.

`debugpy` connections are per-session: when you stop debugging in VS Code, the connection closes, and the next breakpoint will require a re-attach. To attach repeatedly without modifying source, guard the `listen()` / `wait_for_client()` calls behind an environment variable:

```py
import os
if os.environ.get("FREECAD_DEBUG"):
    import debugpy
    debugpy.listen(("localhost", 5678))
    debugpy.wait_for_client()
```

Start FreeCAD with `FREECAD_DEBUG=1` set when you want to debug, and start it without when you do not.

## PyCharm

PyCharm's remote-debug workflow operates on the same principle, using either `debugpy` or PyCharm's own bundled `pydevd_pycharm` package. The mechanical differences:

- PyCharm's run-configuration type for an attached process is **Python Debug Server**, set to listen on a port matching your `debugpy.listen()` call.
- Path mappings are configured per run-configuration in PyCharm's UI rather than in a JSON file.

The general "freeze FreeCAD with `wait_for_client()`, attach the IDE, hit breakpoints" pattern is identical.

## Debugging native code

If an addon triggers a crash inside FreeCAD's C++ code, run your local FreeCAD build under a native debugger. Follow the handbook setup for [VS Code](/dev/setup/vscode/#launching-the-built-executable-and-debugging) or [CLion](/dev/setup/clion/#debugging).

## See also

- [Logging & console](log): the cheap-instrumentation cousin to interactive debugging.
- [Installing your addon locally](install): getting your code into a FreeCAD reachable for a debugger to attach.
- [Testing](test): automated alternatives that catch regressions before they need debugging.
