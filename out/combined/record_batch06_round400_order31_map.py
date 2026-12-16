#!/usr/bin/env python3
"""Record Round 400 Order 31 rebuilt paragraph states in the live map."""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-06-wip-source-map.csv"
REVISION = "Uts_u86vHVQXAg"
NEW_ROWS = [
    ("b6p27_r399_s01", "Order 31 paragraph state 1/5: title and introductory sentence.", "Round 400 fresh API render inspected at 120 dpi; complete and readable, in bounds. Notes are state-specific, original suffix retained, all note runs 9 pt."),
    ("b6p27_r399_s02", "Order 31 paragraph state 2/5: intro and absolute-value heading.", "Round 400 fresh API render inspected at 120 dpi; cumulative text matches state 2/5. Notes are state-specific, original suffix retained, all note runs 9 pt."),
    ("b6p27_r399_s03", "Order 31 paragraph state 3/5: intro, absolute-value heading and formula.", "Round 400 fresh API render inspected at 120 dpi; cumulative text matches state 3/5. Notes are state-specific, original suffix retained, all note runs 9 pt."),
    ("b6p27_r399_s04", "Order 31 paragraph state 4/5: first example complete, plus negation heading.", "Round 400 fresh API render inspected at 120 dpi; cumulative text matches state 4/5. Notes are state-specific, original suffix retained, all note runs 9 pt."),
    ("b6p27_r399_s05", "Order 31 paragraph state 5/5: both examples complete.", "Round 400 fresh API render inspected at 120 dpi; cumulative text matches state 5/5. Original source notes retained, all note runs 9 pt."),
]


def main() -> None:
    with MAP.open(newline="", encoding="utf-8") as stream:
        old = list(csv.DictReader(stream))
        fields = list(old[0])
    for row in old:
        if int(row["wip_output_slide"]) >= 51:
            row["wip_output_slide"] = str(int(row["wip_output_slide"]) + 5)
        row["api_revision"] = REVISION
    old_by_id = {row["native_slide_id"]: row for row in old}
    source = old_by_id["b6p27_order31_examples_only"]
    source["build_state"] = "Order 31 complete five-paragraph source endpoint; kept before five reconstructed progressive states."
    source["wip_status"] = "Round 399 fresh API render confirms source endpoint clean after removing one duplicate negation heading; exact build order is recorded in the Round 400 states."
    rows = [row for row in old if int(row["wip_output_slide"]) <= 50]
    for i, (slide_id, state, status) in enumerate(NEW_ROWS, 51):
        rows.append({
            "batch": "06", "wip_output_slide": str(i), "native_slide_id": slide_id,
            "source_filename": "10-408st-mutation-testing.pdf", "source_pdf_page": "26",
            "topic": "Mutation Testing", "build_state": state,
            "api_revision": REVISION, "notes_font_pt": "9", "wip_status": status,
        })
    rows.extend(row for row in old if int(row["wip_output_slide"]) > 50)
    assert len(rows) == 129
    assert len({row["native_slide_id"] for row in rows}) == 129
    assert [int(row["wip_output_slide"]) for row in rows] == list(range(1, 130))
    with MAP.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
