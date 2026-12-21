# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 FreeCAD
# SPDX-FileNotice: Part of the FreeCAD website.


"""
Fetch and process FreeCAD telemetry data as JSON for website use.

- Download telemetry data
- Retain dated release counts for comparisons
- Transform data into key-value maps
"""


import json
import logging

from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import requests


TELEMETRY_URL: str = "https://www.freecad.org/chart_data.json"
REQUEST_TIMEOUT: int = 30

ROOT: Path = Path(__file__).resolve().parents[2]
DATA_DIR: Path = ROOT / "data"
OUTPUT_JSON: Path = DATA_DIR / "telemetry.json"
HISTORY_JSON: Path = DATA_DIR / "telemetry_history.json"


logger = logging.getLogger(__name__)


def read_json(path: Path) -> dict:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def fetch_telemetry_json() -> dict:
    try:
        response: requests.Response = requests.get(
            TELEMETRY_URL,
            timeout=REQUEST_TIMEOUT,
        )
        response.raise_for_status()
        data: dict = response.json()

    except requests.RequestException as err:
        raise RuntimeError(f"Failed to fetch telemetry data: {err}") from err

    except ValueError as err:
        raise RuntimeError(f"Invalid telemetry JSON: {err}") from err

    if not isinstance(data, dict) or not data:
        raise RuntimeError("Expected a nonempty telemetry JSON object")

    return data


def extract_most_common_total_users(data: dict) -> int | None:
    user_counts: list[int] = [
        value.get("totalUsers")
        for value in data.values()
        if isinstance(value, dict) and value.get("totalUsers") is not None
    ]

    if not user_counts:
        return None

    return Counter(user_counts).most_common(1)[0][0]


def is_count(value: object) -> bool:
    return type(value) is int and value >= 0


def transform_telemetry_data(data: dict) -> dict:
    transformed = {}
    for key, chart in data.items():
        if not isinstance(chart, dict):
            transformed[key] = chart
            continue

        labels = chart.get("labels")
        counts = chart.get("data")
        if not isinstance(labels, list) or not isinstance(counts, list) or len(labels) != len(counts):
            raise RuntimeError(f"Invalid label and count arrays for {key}")
        if not all(isinstance(label, str) or type(label) is int for label in labels):
            raise RuntimeError(f"Invalid labels for {key}")
        if not all(is_count(value) for value in counts):
            raise RuntimeError(f"Invalid counts for {key}")
        if chart.get("totalUsers") is not None and not is_count(chart["totalUsers"]):
            raise RuntimeError(f"Invalid participant total for {key}")

        entries = dict(zip(map(str, labels), counts))
        if len(entries) != len(labels):
            raise RuntimeError(f"Duplicate labels for {key}")
        transformed[key] = entries

    transformed["total_users"] = extract_most_common_total_users(data)
    return transformed


def write_json(path: Path, data: dict) -> None:
    tmp_path: Path = path.with_suffix(".tmp")

    with tmp_path.open("w", encoding="utf-8") as file:
        json.dump(
            data,
            file,
            indent=2,
            sort_keys=True,
            ensure_ascii=False,
        )
        file.write("\n")

    tmp_path.replace(path)


def update_snapshot(snapshot: dict, day: str) -> None:
    history = read_json(HISTORY_JSON)
    previous = read_json(OUTPUT_JSON)
    versions = snapshot.get("freecad_version")
    users = snapshot.get("total_users")
    if not isinstance(versions, dict) or not all(is_count(n) for n in versions.values()) or not is_count(users):
        raise RuntimeError("Telemetry snapshot is missing release counts or participant total")

    summary = {"users": users, "versions": versions}
    if snapshot == previous and history and history[max(history)] == summary:
        logger.info("No changes to the published telemetry data.")
        return

    history[day] = summary
    # Write history first so an interrupted run can retry against the old snapshot.
    write_json(HISTORY_JSON, history)
    write_json(OUTPUT_JSON, snapshot)


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    try:
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        logger.info("Fetching remote telemetry data...")
        data = fetch_telemetry_json()

        transformed = transform_telemetry_data(data)
        update_snapshot(transformed, datetime.now(timezone.utc).date().isoformat())
        logger.info("Done.")
        return 0

    except RuntimeError as err:
        logger.error("%s", err)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())