---
title: Addon coordination
description: Coordinate addon maintenance, handoffs and changes to the official index.
weight: 5
---

When an addon stops working, start with its own issue tracker. Include the FreeCAD and addon versions, the steps that fail and any relevant error message. Use the official Addon Index for problems with a listing, such as a repository move or an addon that needs a new maintainer. [Addon Index](https://github.com/FreeCAD/Addons) · [Addon developer meetings](https://github.com/FreeCAD/Meetings/tree/main/meetings/addon-developers)

## Unmaintained addons

Contact the maintainer named in the package manifest and link the public issue describing the problem. An author may still be able to review a fix, arrange a handoff or recommend a successor. The FPA's coordinator role includes helping maintainers bring addons back into compatibility and transfer maintenance. [FPA role description](https://github.com/FreeCAD/FPA/blob/main/jobs/addon_ecosystem_coordinator.md)

### Adoption

Record who will maintain the code and where users should report issues. Preserve licensing and author credits, update the maintainer and repository URL in the manifest, and update the index entry if the repository moves. [Maintainer handoff](/dev/academy/guides/handoff)

### Archiving or removing a listing

If an addon depends on a discontinued service or its functionality has moved into FreeCAD, document the last usable version and any replacement before proposing removal from the index. An archived repository can still help people working with older documents. [Removed addons](/dev/academy/topics/removed) · [FPA meeting record on addon removals](https://github.com/FreeCAD/FPA/blob/main/minutes/2026-04-01-admin.md)
