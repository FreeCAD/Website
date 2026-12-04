---
title: Object deletion
description: How to control object deletion.
weight: 9
---

When a task panel can outlive the object it edits, follow the [edit-session lifetime guidelines](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/gui-and-translations.md#own-the-document-and-edit-session). The Delete command also has hooks for objects that own or depend on the selection.

## How the Delete command consults view providers

- `canDelete(App::DocumentObject* obj) const` is called on view providers of unselected objects that depend on the selected object. A negative answer identifies a dependency that FreeCAD can ask the user to confirm breaking.
- `onDelete(const std::vector<std::string>& subNames)` is called on the selected object's view provider. It can clean up or handle selected subelements. Its return value normally determines whether the GUI command removes the object. Explicit confirmation of a dependency warning can force deletion.
- `beforeDelete()` is a separate cleanup notification. Its contract also covers removal from the document and document deletion. Code that calls the document API directly can skip the GUI command's prompts.

Check the command and view provider contract when implementing an edit mode or dependency check. [Delete command](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/CommandDoc.cpp) · [View provider interface](https://github.com/FreeCAD/FreeCAD/blob/main/src/Gui/ViewProvider.h)
