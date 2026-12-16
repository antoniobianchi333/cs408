#!/usr/bin/env python3
"""Reconcile the Batch 6 WIP map to the Round 407 live Slides API order."""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-06-wip-source-map.csv"
REVISION = "Ix5uqKniV1uhgw"
NEW_ROWS = {
    "b6p27_order31_r407_s05": (
        "Order 31 candidate cloned from complete endpoint; current API object count 101; still full endpoint and not a progressive state.",
        "Retained Round 407 full endpoint clone; exact source sequence and state-specific notes not verified.",
    ),
    "b6p27_order31_r407_s04": (
        "Order 31 candidate; current API object count 77; incomplete M1/M2 panel composition.",
        "API object readback shows partial panel and M2 label state; rendered validation and exact frame mapping remain open.",
    ),
    "b6p27_order31_r407_s03": (
        "Order 31 candidate; current API object count 47; Original plus two arrows and M2 label, mutant code panels absent.",
        "Retain as unverified candidate; state does not yet match a decoded source frame.",
    ),
    "b6p27_order31_r407_s02": (
        "Order 31 candidate; current API object count 47; Original plus two arrows and M2 label, mutant code panels absent.",
        "Retain as unverified candidate; state does not yet match a decoded source frame.",
    ),
    "b6p27_order31_r407_s01": (
        "Order 31 candidate; current API object count 44; Original and lower/M2 arrow only.",
        "Fresh API export inspected: lower arrow visible and mutant panels absent; retains a stray M1 closing parenthesis. Incomplete state; repair and rerender required.",
    ),
    "b6p27_round407_probe": (
        "Round 407 full endpoint duplication probe; all 101 native elements preserved.",
        "API readback confirms a complete duplicate. Preserve as probe pending final sequence disposition; no deletion.",
    ),
}


def main() -> None:
    with MAP.open(newline="", encoding="utf-8") as stream:
        old = list(csv.DictReader(stream))
        fields = list(old[0])
    by_id = {row["native_slide_id"]: row for row in old}
    assert len(by_id) == len(old), "existing map has duplicate native slide IDs"
    expected_new_ids = set(NEW_ROWS)
    assert len(old) == 153
    rows = []
    # This is the complete live API order at revision Ix5uqKniV1uhgw.
    ordered_ids = [row["native_slide_id"] for row in old]
    ordered_ids[65:65] = [
        "b6p27_order31_r407_s05",
        "b6p27_order31_r407_s04",
        "b6p27_order31_r407_s03",
        "b6p27_order31_r407_s02",
        "b6p27_order31_r407_s01",
        "b6p27_round407_probe",
    ]
    for pos, slide_id in enumerate(ordered_ids, start=1):
        if slide_id in by_id:
            row = dict(by_id[slide_id])
        else:
            state, status = NEW_ROWS[slide_id]
            row = {
                "batch": "06",
                "wip_output_slide": str(pos),
                "native_slide_id": slide_id,
                "source_filename": "10-408st-mutation-testing.pdf",
                "source_pdf_page": "26",
                "topic": "Mutation Testing",
                "build_state": state,
                "api_revision": REVISION,
                "notes_font_pt": "9",
                "wip_status": status,
            }
        row["wip_output_slide"] = str(pos)
        row["api_revision"] = REVISION
        rows.append(row)
    assert len(rows) == 159
    assert [int(row["wip_output_slide"]) for row in rows] == list(range(1, 160))
    assert len({row["native_slide_id"] for row in rows}) == 159
    assert {row["native_slide_id"] for row in rows} == set(ordered_ids)
    assert expected_new_ids <= {row["native_slide_id"] for row in rows}
    with MAP.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
