---
title: Develop - Testing
description:
weight: 13
---

This section describes automated testing strategies for your Addon. Most of them run within FreeCAD itself and use the Test workbench, but it is possible in some cases to do some external testing of certain types of addons, depending on exactly which features you provide.

## Testing with the Test Workbench

The [Test Workbench](/dev/tech/tests/#python-testing) within FreeCAD is a Python [`unittest`](https://docs.python.org/3/library/unittest.html)-based test runner. If you structure your tests to register themselves with it then a) your tests will appear in the Test Runner GUI in the FreeCAD Test Workbench (for manually-run testing), and b) you can run FreeCADCmd and FreeCAD on the command-line with an argument to run just *your* tests. Then your CI system can use FreeCAD as its test-runner, and you will have access to the full FreeCAD environment during the test runs.

### Creating a test framework

Your tests should derive from [`unittest.TestCase`](https://docs.python.org/3/library/unittest.html#unittest.TestCase), part of the Python-standard [`unittest`](https://docs.python.org/3/library/unittest.html) package:
```
import unittest

import FreeCAD

from freecad.Midvale import School, DoorException, Door

class TestMidvale(unittest.TestCase):

    def setUp(self):
        """Runs at the beginning of every single test invocation."""

        # Put code here that sets up a clean test environment. If you have to
        # access the filesystem, make sure you use a *unique* temporary directory,
        # and delete it when you are done.

    def tearDown(self):
        """Runs after the completion of each test."""

        # Clean up after yourself. Good developer.

    def test_entering_school(self):
        """Make sure the door swings the right way"""
        with self.assertRaises(DoorException):
            School.enter("Push")
```

### Writing tests

See the [FreeCAD testing guidelines](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/testing-and-validation.md#make-tests-discriminate-between-correct-and-incorrect-results) for general test-writing advice.

Within the context of FreeCAD, there are a few particular things that are useful to test. For example, if your Addon generates geometry, then you probably want to verify that a) it generates the expected geometry *today*, but also that b) if FreeCAD changes at some point, you catch the change and can update your Addon ASAP. Two good tests of this are to check the bounding box of an expected bit of geometry and to check the volume of the resulting shape. Both properties are exposed on every `Part.Shape`; see the [Part shape API](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/Part/App/TopoShape.pyi), and the [Scripted objects](/dev/academy/guides/objects/) page for the `Part::FeaturePython` proxy pattern used in the examples below.

To check the bounding box, use [`assertAlmostEqual`](https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertAlmostEqual) with a loose tolerance:
```
def test_door_bounding_box(self):
    """The Midvale standard door is 900 x 2100 x 40 mm."""
    doc = FreeCAD.newDocument("MidvaleBBoxTest")
    try:
        door = doc.addObject("Part::FeaturePython", "Door")
        Door(door)
        door.Width     =  900.0
        door.Height    = 2100.0
        door.Thickness =   40.0
        doc.recompute()

        bbox = door.Shape.BoundBox
        self.assertAlmostEqual(bbox.XLength,  900.0, delta=0.1)
        self.assertAlmostEqual(bbox.YLength,   40.0, delta=0.1)
        self.assertAlmostEqual(bbox.ZLength, 2100.0, delta=0.1)
    finally:
        FreeCAD.closeDocument(doc.Name)
```

To check the volume you can use a tighter tolerance, but still make sure to use *some* tolerance, since floating point numbers are complex beasts and you can't really expect a full every-bit-equality.
```
def test_door_volume(self):
    """A 900 x 2100 x 40 mm slab has a volume of 75,600,000 mm^3."""
    doc = FreeCAD.newDocument("MidvaleVolumeTest")
    try:
        door = doc.addObject("Part::FeaturePython", "Door")
        Door(door)
        door.Width     =  900.0
        door.Height    = 2100.0
        door.Thickness =   40.0
        doc.recompute()

        expected = 900.0 * 2100.0 * 40.0
        self.assertAlmostEqual(door.Shape.Volume, expected, delta=1.0)
    finally:
        FreeCAD.closeDocument(doc.Name)
```

### Registering your tests

FreeCAD keeps one list of registered test modules, `FreeCAD.__unit_test__`. Register headless tests during application initialization and GUI tests during GUI initialization. The Test workbench uses the resulting list for the running process. See the [test runner](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/Test/TestApp.py) and an example of [GUI test registration](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/Sketcher/InitGui.py).

In a namespaced addon, register headless tests in `init.py` (or during package initialization in `__init__.py`).
```
import FreeCAD

# All test modules that do not require a running Qt event loop go here.
# The Test workbench reads this list to populate its test runner, and the
# `--run-test` command-line flag iterates the same list.

FreeCAD.__unit_test__ += [
    "freecad.Midvale.tests.test_door",
    "freecad.Midvale.tests.test_school",
]
```

Your init_gui.py might contain:
```
import FreeCAD

# Test modules that need a Qt event loop (dialogs, signals, threading) go
# here instead. These will only be discoverable when FreeCAD is run with
# its GUI, and must be invoked via `FreeCAD --run-test`, not `FreeCADCmd`.

FreeCAD.__unit_test__ += [
    "freecad.Midvale.tests.test_door_dialog",
]
```

### Running your tests on the command line

Once your tests are registered, FreeCAD can run them from the command line and exit with a status code suitable for use in CI. The headless executable, `FreeCADCmd`, is the appropriate option for tests that do not need the GUI:

```
FreeCADCmd --run-test 0
```

The numeric `0` argument runs every module that has been added to `FreeCAD.__unit_test__`. To run a single module, pass its dotted module name in place of the number:

```
FreeCADCmd --run-test freecad.Midvale.tests.test_door
```

Run GUI-dependent tests with the GUI executable. Use the executable names supplied by your installation (for example, the build tree provides `FreeCADCmd` and `FreeCAD`).

```
FreeCAD --run-test freecad.Midvale.tests.test_door_dialog
```

The headless runner exits with status 0 when the suite passes and 1 when tests fail. Use the process status in CI. GUI runs also depend on a working Qt display backend. See the [application test entry point](https://github.com/FreeCAD/FreeCAD/blob/main/src/App/FreeCADTest.py) and the [GUI test runner](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/MainWindow.cpp).

For an addon’s headless tests, a GitHub Actions step can invoke the module directly.

```
- name: Run Midvale tests
  run: FreeCADCmd --run-test freecad.Midvale.tests.test_door
```

## Testing outside FreeCAD

Another approach to testing is to write a dedicated test app of your own that imports pieces of your addon that *don't* require FreeCAD at all (eliminating the need to install FreeCAD in your test environment, which can be quite slow). This is a much more advanced testing mechanism, and is limited to testing things that don't interact with FreeCAD, or to interactions that you create **test mocks** for. Again, this is a more advanced testing mechanism, so if the word **test mock** doesn't mean anything to you, this probably isn't the path you want to take. Python's [`unittest.mock`](https://docs.python.org/3/library/unittest.mock.html) module is the standard tool for this.
