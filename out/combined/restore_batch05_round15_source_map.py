#!/usr/bin/env python3
"""Rebuild the preserved Round15 source map from the adjacent round ledgers."""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FINAL = ROOT / "out/combined/final-batches"
CURRENT = FINAL / "batch-05-round16-wip-source-map.csv"
ROUND15_LEDGER = FINAL / "batch-05-round15-output001-154-full-batch-review.csv"
ROUND15_MAP = FINAL / "batch-05-round15-wip-source-map.csv"
ROUND15_REVISION = "6-5v08DhJcO6pQ"
ROUND15_STATUS = (
    "WIP; Round15 Slides API export has 154 ordered slides; 145 prior native slide "
    "renders are byte-identical to Round14; full independent second pass, package audit, "
    "and acceptance remain open"
)
NEW_IDS = {f"b5p87s{i}" for i in range(1, 10)}


def load(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        return list(reader.fieldnames or []), list(reader)


def main() -> None:
    headers, current = load(CURRENT)
    _, ledger = load(ROUND15_LEDGER)
    old_by_id = {row["native_slide_id"]: row for row in ledger}
    restored = []
    for row in current:
        if row["native_slide_id"] in NEW_IDS:
            continue
        pos = int(row["wip_output_slide"])
        if pos >= 134:
            pos -= 9
        row["wip_output_slide"] = str(pos)
        row["api_revision"] = ROUND15_REVISION
        row["wip_status"] = ROUND15_STATUS
        if row["native_slide_id"] in old_by_id:
            row["build_state"] = old_by_id[row["native_slide_id"]]["build_state"]
        restored.append(row)
    restored.sort(key=lambda row: int(row["wip_output_slide"]))
    expected_ids = [row["native_slide_id"] for row in ledger]
    assert len(restored) == 154
    assert [int(row["wip_output_slide"]) for row in restored] == list(range(1, 155))
    assert [row["native_slide_id"] for row in restored] == expected_ids
    with ROUND15_MAP.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=headers, lineterminator="\n")
        writer.writeheader()
        writer.writerows(restored)
    print("Restored the 154-row Round15 source map from the current Round16 map and Round15 ledger.")


if __name__ == "__main__":
    main()
