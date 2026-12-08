---
title: Release communication templates
description: Example messages for branching, testing release candidates, and announcing stable and patch releases.
weight: 16
---

The [release manager guide](/dev/tech/release-manager) explains when to send each message. Keep the drafts and publishing time in the coordination issue so everyone works from the same version. Use the release-notes link for the series recorded in that issue. Fill in the placeholders and remove any optional lines that do not apply. The [26.3 coordination issue](https://github.com/FreeCAD/Assets/issues/12) shows how the drafts changed as builds became available.

Use the two-part series name for branching and candidates, for example `27.1` and `27.1 RC1`. Use the full three-part version in stable release titles and tags, including the initial zero, for example `27.1.0`, followed by `27.1.1` for the first patch.

## Branch announcement

Post the dates where contributors, addon authors and users will see them. For the January quality-focused release, include the start of the four-week light feature freeze and what can still merge. [26.3 branch announcement](https://github.com/FreeCAD/FreeCAD/discussions/32821)

```text
FreeCAD <series> branches on <date>. We expect the first release candidate by <date> and aim to publish the stable release in <target window>.

If your change needs to ship in <series>, mark the PR ready for review and tag <coordinator> before branching. Please add the user-visible change to <release notes URL>.

After branching, weekly builds from main will become <next development version>. Fixes go to main first. Ask for the label “backport <release branch>” on fixes needed in <series>.

Review queue: <release milestone or priority board URL>
Support FreeCAD: https://freecad.org/donate
```

## Translator handoff

Use the FreeCAD project discussion on Crowdin. Replace the target date once the final candidate has been scheduled. [26.3 translator discussion](https://crowdin.com/project/freecad/discussions/129)

```text
Translators, FreeCAD <series> now takes its source strings from <release branch>. The interface strings freeze at RC1 on <date>. Please review the remaining strings in your language by <date> so we can include your work in the final candidate.

Translate at https://crowdin.com/project/freecad. Reply here if a source string needs clarification.
Support FreeCAD: https://freecad.org/donate
```

When the sync returns to main, tell translators when the next upload is due and that it may include several weeks of changes.

## Release candidate

Use the link to the specific candidate so testers get the intended build. For RC2 and later, add a comparison with the previous candidate and invite people who filed issues to retest them. [26.3 testing call](https://devtalk.freecad.org/t/freecad-26-3-release-candidates/7249)

```text
FreeCAD <series> RC<number> is ready to test. Get the build for your operating system at <GitHub RC URL>. Please try a copy of a model you know well and run through your usual workflow. Weekly builds are already on <next development version>.

If something worked in <previous stable version> and fails here, please search https://github.com/FreeCAD/FreeCAD/issues and report new regressions with the affected versions, platform and steps to reproduce. If you reported a problem in the last candidate, please try it again and update your issue.

Addon maintainers, please try your addon against this candidate. Developers can help by testing the fixes in <release review queue URL>.

Changes in this candidate: <comparison or notes URL>
Open release blockers: <blocker query URL>
Support FreeCAD: https://freecad.org/donate
```

## Handoff to channel owners

A day ahead where possible, send the publishing window, draft copy and links to the people coordinating the website, news post, video and social accounts. In 26.3 the team moved the video back an hour while platform builds finished. [Release-day handoff](https://github.com/FreeCAD/Assets/issues/12#issuecomment-7385756470)

```text
We plan to announce FreeCAD <stable version> on <date> at <time UTC>. Please prepare your post using <approved copy>. Include the release notes at <release notes URL>, downloads at https://www.freecad.org/download and donations at https://freecad.org/donate

I’ll confirm here when downloads are ready and the announcement can go live. Please flag any missing builds or links here. After posting, reply with your published URL. <Channel owner>, please confirm whether the news post will cross-post automatically to <channel>.
```

## Stable release on GitHub

Use a few highlights that a user can try. If the release changes a default or follows a change in version numbering, explain what that means for someone upgrading from the previous stable release. Where relevant, include a specific invitation to contribute. For example, the 26.3.0 announcement invited readers to install the optional Telemetry addon from the Addon Manager. While packages are arriving, include the final status line below and remove it when the uploads finish. [26.3.0 announcement drafts](https://github.com/FreeCAD/Assets/issues/12)

```text
FreeCAD <stable version> is out!

- <Workbench or command>: <what users can now do>.
- <Workbench or command>: <what changed in a familiar workflow>.

Full release notes: <release notes URL>
Download: https://www.freecad.org/download
Watch the release video: <public video URL>

Thank you to the contributors, translators, testers, documentation writers and donors who made this release possible.
Support FreeCAD: https://freecad.org/donate

Release files appear below as the platform builds finish.
```

## News article

Expand the highlights into short paragraphs and include a model, screenshot or release video when available. The [26.3 news article](https://blog.freecad.org/2026/12/03/freecad-26-3-is-out/) shows the longer format.

```text
FreeCAD <stable version> is available for Linux, macOS and Windows. With <feature>, you can now <specific task>. In <workbench>, <change> makes it easier to <user benefit>.

<Describe another change using an actual modeling workflow. Mention any changed default or migration step readers need to know.>

See it in action: <public video URL>
Read the full release notes: <release notes URL>
Get FreeCAD: https://www.freecad.org/download

Thanks to everyone who built, tested, translated, documented or supported this release. Donations help fund FreeCAD development: https://freecad.org/donate
```

## Discord announcement

Use the announcements channel and agree with its owner whether to notify everyone. For a video launch, the first post can introduce the public video. Paste its URL as plain text so Discord shows the player. The angle brackets around the donation URL suppress its preview. [Discord link previews](https://support.discord.com/hc/en-us/articles/206342858--How-do-I-disable-auto-embed)

```text
@everyone 🎉 FreeCAD <stable version> is out! Watch what’s new:
<public video URL>
❤️ Support FreeCAD: <https://freecad.org/donate>
```

Follow with the highlights and verified links. Send the highlights as a single announcement when there is no video.

```text
FreeCAD <stable version> lets you <feature a community member will recognize>. There are also improvements to <workbench or workflow> and fixes for <common issue>.

📋 Release notes: <release notes URL>
⬇️ Download: <https://www.freecad.org/download>
❤️ Support FreeCAD: <https://freecad.org/donate>

Thanks to everyone who tested the candidates and reported problems!
```

## Short social post

On Bluesky, lead with a change users will recognize. Check the character count with the final links in place.

```text
#FreeCAD <stable version> is out! <One or two things you can now do.>
What’s new: <release highlights URL>
Download: https://www.freecad.org/download
Donate: https://freecad.org/donate
```

For example, the 26.3.0 highlights can be shortened to leave room for all three links.

```text
#FreeCAD 26.3.0 is out! Edit multiple documents at once, measure mass properties and add text in Sketcher.
Highlights: https://www.freecad.org/releases/26-3/
Download: https://www.freecad.org/download
Donate: https://freecad.org/donate
```

## Patch release

Name the stable series and lead with the fixes users are most likely to recognize. Link the full change list and any published advisory relevant to the update. [1.1.4 patch announcement](/news/2026/09/freecad-1-1-4-released)

```text
FreeCAD <patch version> is available for the <series> stable series. This update fixes <symptom users saw> when <affected workflow>. It also fixes <second user-visible issue>. This series is supported until the next release branches on <date>.

Full list of fixes: <GitHub release or comparison URL>
Download: https://www.freecad.org/download
Support FreeCAD: https://freecad.org/donate
```

## Wikipedia and Wikidata

There are two occasions to update the [FreeCAD version history](https://en.wikipedia.org/wiki/FreeCAD#Release_history) and [FreeCAD on Wikidata](https://www.wikidata.org/wiki/Q251322).

1. Once RC1 is published **and** `main` has advanced, add the next development version to the Wikipedia history and preview information, and to Wikidata as a development version. Cite the merged version-bump PR and a public record for that series, such as its milestone or branch announcement. Keep the current stable version in place. [Example development-version PR](https://github.com/FreeCAD/FreeCAD/pull/32855)
2. When stable ships, use the public release as the reference for its version, publication date and a short factual summary. On Wikidata, set the new stable version to preferred rank and return the previous stable version to normal rank. [Example dated release record](https://github.com/FreeCAD/FreeCAD/releases/tag/1.1.4)

Use the first two passages for the entries. The last line is a handoff to the FreeCAD project channel after the edits.

```text
Development entry: FreeCAD <next development version> is in development. Weekly builds are available.
Reference: <merged version-bump PR URL>

Stable entry: FreeCAD <stable version> was released on <date>. It introduced <feature> and added <capability> to <workbench>.
Reference: <dated public release announcement URL>

Project-channel handoff only: The FreeCAD version history and Wikidata record have been updated: <links to the edits>. Support FreeCAD: https://freecad.org/donate
```
