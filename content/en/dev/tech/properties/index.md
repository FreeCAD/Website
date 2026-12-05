---
title: Property Changes
description: Dealing with Property Changes. A brief introduction.
weight: 8
---

## The App side

FreeCAD represents persistent feature inputs and outputs as properties. When a property changes, its container receives `onChanged(const App::Property* prop)`. In a derived feature, retain the base class behavior and compare `prop` to the address of the property you handle. Writing to properties can trigger more change notifications.

A feature computes its result in `execute()` during document recompute. Its `mustExecute() const` override can request recomputation when a relevant input is touched. Calling `execute()` directly from a notification can re-enter the same path and bypass normal recompute ordering. Inspect a feature with the same dependency and persistence requirements. [DocumentObject contracts](https://github.com/FreeCAD/FreeCAD/blob/main/src/App/DocumentObject.h) · [Part Design fillet implementation](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/PartDesign/App/FeatureFillet.cpp)

## The Gui side

A view provider has properties of its own and observes its document object. Handle changes to a view provider property in `onChanged`. To update the display after a document property changes, use `updateData`. Keep calculations needed by headless callers in the App layer. [View provider interface](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/ViewProvider.h) · [Document and geometry guidelines](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/documents-and-geometry.md)
