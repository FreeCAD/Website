---
title: Contributors, welcome!
linkTitle: Welcome
description: Want to contribute to FreeCAD? Start here.
weight: 1
icon: directions
welcome:
  - id: short
    label: I have 5 minutes to help
    children:
      - id: donate
        label: Make a donation
        url: /donate/
      - id: showcase
        label: Show your projects
        url: https://forum.freecad.org/viewforum.php?f=24
      - label: Find a FreeCAD event
        url: /community/events/

  - id: medium
    label: I can spend a few hours
    children:
      - id: docs
        label: Write documentation and translate
        children:
          - id: writing
            label: Write tutorials and the user manual
            url: /dev/writing/
          - id: localization
            label: Improve translations
            url: /dev/localization/

      - id: bugs
        label: Report bugs and test new features
        children:
          - id: bug
            label: Report a bug
            url: https://github.com/FreeCAD/FreeCAD/issues/new/choose
          - id: testing
            label: Provide feedback for new features
            url: https://github.com/FreeCAD/FreeCAD/pulls

      - id: code
        label: Start coding
        children:
          - id: guidelines
            label: Read the contributor guidelines
            url: https://github.com/FreeCAD/FreeCAD/tree/main/contrib/guidelines
          - id: setup
            label: Set up your development environment
            url: /dev/setup/
          - id: fix
            label: Browse first good issues to fix
            url: https://github.com/FreeCAD/FreeCAD/issues?q=is%3Aissue%20state%3Aopen%20label%3A%22Good%20first%20issue%22

  - id: long
    label: I want to get deeply involved
    children:
      - id: design
        label: Design and UX
        url: /dev/design/

      - id: community
        label: Community and onboarding
        children:
          - id: teams
            label: Join a team
            url: /dev/teams/
          - id: web
            label: Help with the website
            url: /dev/web/

      - id: tech
        label: Code and technical development
        children:
          - id: review
            label: Review pull requests
            url: /dev/code/review/
          - id: addons
            label: Develop addons
            url: /dev/academy/
          - id: infra
            label: Help with infrastructure
            url: /dev/infra/
  - id: other
    label: Not sure? Reach out to the community.
    url: /community/
---
