# SPDX-License-Identifier: CC0-1.0
# SPDX-FileNotice: Part of the Addon Academy "Extend Toolbar" demo.

from FreeCAD import Gui

from .command import Command
from .manipulator import Manipulator

#   Creates a command and registers it with the given name.

Gui.addCommand('Example_Command', Command())


#   Creates & registers a manipulator.

Gui.addWorkbenchManipulator(Manipulator())
