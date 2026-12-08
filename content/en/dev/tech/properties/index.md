---
title: Property Changes
description: Dealing with Property Changes. A brief introduction.
weight: 8
---

Recommended reading:

- [The Application Module](/dev/tech/app/)
- [Document objects and properties](https://github.com/FreeCAD/FreeCAD/blob/main/src/App/DocumentObject.h)

## The App side

- When a Property's value changes, its PropertyContainer calls `onChanged(const App::Property* prop)` with the Property as a parameter.  This is where you will take appropriate action based on the new property value.
- Be cautious when inserting logic into `onChanged` and `execute` as it is possible to create a loop.
- The other interesting method involving property changes is `mustExecute() const`.   This is where you control whether or not your object participates in the next recompute cycle. [Part Design fillet implementation](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/App/FeatureFillet.cpp)

## The Gui side

- On the Gui side, we must look first at your derived ViewProvider, which is attached to your DocumentObject.  The ViewProvider is notified of changed properties for both itself and the DocumentObject it belongs to.
- For properties belonging to the ViewProvider (those on the View tab in the PropertyEditor), the relevant method is again `onChanged`.
- Whenever a DocumentObject Property changes, the `updateData` method of its attached ViewProvider is called. [View provider interface](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/ViewProvider.h)
