# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 FreeCAD
# SPDX-FileNotice: Part of the FreeCAD website.

"""Refresh the handbook rosters using gh authenticated with FreeCAD Members: read."""

import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory


OUTPUT = Path(__file__).resolve().parents[2] / "data" / "project-teams.json"
TEAMS = (
    "maintainers",
    "cad-working-group",
    "design-working-group",
    "code-quality-working-group",
)


def fetch_logins(endpoint: str) -> list[str]:
    response = subprocess.check_output(
        ["gh", "api", "--hostname", "github.com", "--paginate", "--slurp", endpoint],
        text=True,
    )
    pages = json.loads(response)
    if not isinstance(pages, list) or not pages:
        raise ValueError(f"No GitHub response pages from {endpoint}")
    logins = set()
    for page in pages:
        if not isinstance(page, list):
            raise ValueError(f"Expected a page of GitHub members from {endpoint}")
        for member in page:
            login = member["login"]
            if not isinstance(login, str) or not login:
                raise ValueError(f"Missing GitHub login in {endpoint}")
            logins.add(login)
    return sorted(logins, key=str.casefold)


def main() -> None:
    rosters = {
        team: fetch_logins(f"/orgs/FreeCAD/teams/{team}/members?per_page=100")
        for team in TEAMS
    }
    rosters["owners"] = fetch_logins("/orgs/FreeCAD/members?role=admin&per_page=100")
    if not rosters["owners"]:
        raise RuntimeError("No FreeCAD organization owners returned. Check org member access.")

    # Publish a complete snapshot only after all pages of every roster have arrived.
    with TemporaryDirectory(dir=OUTPUT.parent) as directory:
        snapshot = Path(directory) / OUTPUT.name
        snapshot.write_text(json.dumps(rosters, indent=2) + "\n", encoding="utf-8")
        snapshot.replace(OUTPUT)


if __name__ == "__main__":
    main()
