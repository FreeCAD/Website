---
title: Object deletion
description: How to control object deletion.
weight: 9
---

It is possible for a user to attempt to delete a DocumentObject while a Task
Dialog is attempting to update that object.  See the [edit-session lifetime guidelines](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/gui-and-translations.md#own-the-document-and-edit-session).

## How the Delete command consults view providers

- `canDelete(App::DocumentObject* obj) const` is called on view providers of unselected objects that depend on the selected object. A negative answer identifies a dependency that FreeCAD can ask the user to confirm breaking.
- `onDelete(const std::vector<std::string>& subNames)` is called on the selected object's view provider. It can clean up or handle selected subelements. Its return value normally determines whether the GUI command removes the object. Explicit confirmation of a dependency warning can force deletion.
- `beforeDelete()` is a separate cleanup notification. Its contract also covers removal from the document and document deletion. Code that calls the document API directly can skip the GUI command's prompts.

[Delete command](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/CommandDoc.cpp) · [View provider interface](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/ViewProvider.h)
