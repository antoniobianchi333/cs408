#!/usr/bin/env python3
"""Reconcile the Round 400 Batch 6 map to the verified Round 404 live order."""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-06-wip-source-map.csv"
REVISION = "CXnd9GKC8fSBiA"
DIAGNOSTIC_IDS = [
    *(f"b6p27_r404_s{i:02d}" for i in range(1, 7)),
    *(f"b6p27_r403_s{i:02d}" for i in range(1, 6)),
    *(f"b6p27_r402_s{i:02d}" for i in range(1, 7)),
    *(f"b6p27_r401_s{i:02d}" for i in range(1, 8)),
]


def main() -> None:
    with MAP.open(newline="", encoding="utf-8") as stream:
        old = list(csv.DictReader(stream))
        fields = list(old[0])
    assert len(old) == 129
    for row in old:
        position = int(row["wip_output_slide"])
        if position >= 66:
            row["wip_output_slide"] = str(position + len(DIAGNOSTIC_IDS))
        row["api_revision"] = REVISION

    new_rows = []
    for i, slide_id in enumerate(DIAGNOSTIC_IDS):
        new_rows.append({
            "batch": "06",
            "wip_output_slide": str(66 + i),
            "native_slide_id": slide_id,
            "source_filename": "10-408st-mutation-testing.pdf",
            "source_pdf_page": "26",
            "topic": "Mutation Testing",
            "build_state": "Order 31 diagnostic copy; intended intermediate reveal state not verified.",
            "api_revision": REVISION,
            "notes_font_pt": "9",
            "wip_status": "Fresh export visual inspection found incorrect or incomplete reveal content. Retained for later reconciliation; do not accept or delete.",
        })
    rows = [row for row in old if int(row["wip_output_slide"]) < 66]
    rows.extend(new_rows)
    rows.extend(row for row in old if int(row["wip_output_slide"]) >= 90)
    rows.sort(key=lambda row: int(row["wip_output_slide"]))
    assert len(rows) == 153
    assert [int(row["wip_output_slide"]) for row in rows] == list(range(1, 154))
    assert len({row["native_slide_id"] for row in rows}) == 153
    with MAP.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
