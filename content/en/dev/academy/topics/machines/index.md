---
title: Machines
description: CAM Machine definitions as Addons.
weight: 3
---

A Machine addon is a collection of CNC machine definitions used by FreeCAD's CAM workbench, introduced in FreeCAD 26.3 alongside the workbench's multi-axis operations and machine-based postprocessing features. Mechanically, a Machine addon ships a `<machine>` content item in `package.xml` that points at a subdirectory of `.fcm` JSON files; FreeCAD's CAM workbench discovers them when building the list of available machine definitions.

The canonical example is the community-maintained [FreeCAD/Machines](https://github.com/FreeCAD/Machines) repository.

## Anatomy of a machine

A machine definition is a single `.fcm` file: a JSON document describing one physical CNC machine. It typically contains:

- The **machine's kinematics**: axes, their types (linear, rotary), parent-child chain, joint origins and axis vectors, travel limits, and maximum velocities.
- **Toolheads**: spindle parameters (RPM range, max power), coolant capabilities, tool-change behavior.
- **Output preferences**: G-code units, header content, comment style, line numbering, and numeric precision per axis.
- **Postprocessor selection**: which postprocessor to invoke, plus per-machine overrides for preamble, postamble, supported commands, drill cycle translation, and so on.
- **Processing options**: optional G-code transformations such as splitting arcs, translating rapid moves, or filtering inefficient motions.

## Directory layout

A machine addon can consist of data and a manifest. Put its `.fcm` files in the directory identified in `package.xml`.

```
MyMachines/
├─ package.xml
├─ README.md
├─ LICENSE
└─ Resources/
   └─ Machines/
      ├─ MyMill.fcm
      ├─ MyLathe.fcm
      └─ MyRouter.fcm
```

## The `package.xml` declaration

A Machine addon declares a `<machine>` content item with a `<subdirectory>` pointing to the directory holding its `.fcm` files. It should also declare an internal dependency on the `cam` module:

```xml
<depend type="internal">cam</depend>

<content>
    <machine>
        <subdirectory>Resources/Machines</subdirectory>
    </machine>
</content>
```

Multiple `<machine>` blocks can appear in a single addon if you want to organize machines into separate subdirectories (for example, by manufacturer).

## The `.fcm` file

An `.fcm` file describes one machine in JSON. Start with a functioning definition from the [community machine library](https://github.com/FreeCAD/Machines). Select a machine with the same axis arrangement and review its travel limits, toolheads, units and postprocessor.

FreeCAD’s machine model implements serialization and deserialization, including the supported axis roles, toolhead types and output options. Consult the model and validator at the release tag used by the intended installation. See [the machine model](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/CAM/Machine/models/machine.py) and [the machine definition validator](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/CAM/Machine/models/validate.py).

## Related

- [Manifest](manifest): the `package.xml` schema.
- [FreeCAD/Machines](https://github.com/FreeCAD/Machines): the canonical community-maintained machine repository.
