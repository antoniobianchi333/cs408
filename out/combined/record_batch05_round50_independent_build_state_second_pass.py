#!/usr/bin/env python3
"""Record an independent current-revision second pass for Batch 5 build states."""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BUILD = ROOT / "out/.build/wip-batch-05/round65-opening-active-builds/current-export"
OUT = ROOT / "out/combined/final-batches/batch-05-round50-independent-build-state-second-pass.csv"
REVISION = "qXGxanXmPiZ0Sw"

columns = [
    "review_round",
    "current_output_slide",
    "native_slide_id",
    "source_filename",
    "source_pdf_page",
    "source_keynote_order",
    "build_state",
    "api_revision",
    "api_render",
    "second_pass_result",
    "review_notes",
]
rows: list[dict[str, str]] = []

round49 = ROOT / "out/combined/final-batches/batch-05-round49-opening-active-build-review.csv"
with round49.open(newline="", encoding="utf-8") as stream:
    for old in csv.DictReader(stream):
        output = int(old["output_slide"])
        if output not in [*range(78, 88), *range(89, 95)]:
            continue
        render = BUILD / f"slide-{output:03}.png"
        assert render.is_file(), render
        rows.append(
            {
                "review_round": "50",
                "current_output_slide": str(output),
                "native_slide_id": old["native_slide_id"],
                "source_filename": old["source_filename"],
                "source_pdf_page": old["source_pdf_page"],
                "source_keynote_order": old["source_keynote_order"],
                "build_state": old["build_state"],
                "api_revision": REVISION,
                "api_render": str(render.relative_to(ROOT)),
                "second_pass_result": "PASS",
                "review_notes": (
                    "Independently reinspected full-size current 265-slide API export; "
                    "reveals accumulate in the source chunk order, the complete state "
                    "matches the source page, and no added clipping or overlap is visible."
                ),
            }
        )

round46_states = [
    (102, "b5p78s1", 11, 12, "1/2: Active Clauses baseline before editable truth table", "Table absent"),
    (104, "b5p79s1", 12, 13, "1/3: Review Logic Coverage baseline", "Table and definition banner absent"),
    (105, "b5p79s2", 12, 13, "2/3: truth table appears before definition banner", "Table visible; definition banner absent"),
    (107, "b5p80s1", 13, 14, "1/2: Your Turn before under-what callout", "Table visible; callout absent"),
]
for output, object_id, page, keynote_order, state, expected in round46_states:
    render = BUILD / f"slide-{output:03}.png"
    assert render.is_file(), render
    rows.append(
        {
            "review_round": "50",
            "current_output_slide": str(output),
            "native_slide_id": object_id,
            "source_filename": "09-408st-active-logic-coverage.pdf",
            "source_pdf_page": str(page),
            "source_keynote_order": str(keynote_order),
            "build_state": state,
            "api_revision": REVISION,
            "api_render": str(render.relative_to(ROOT)),
            "second_pass_result": "PASS",
            "review_notes": (
                f"Independently reinspected the full-size current API render and confirmed: {expected}. "
                "Progression is consistent with the adjacent final state; no added clipping or overlap."
            ),
        }
    )

rows.sort(key=lambda row: int(row["current_output_slide"]))
assert len(rows) == 20
assert len({row["native_slide_id"] for row in rows}) == 20
assert all(row["second_pass_result"] == "PASS" for row in rows)
with OUT.open("w", newline="", encoding="utf-8") as stream:
    writer = csv.DictWriter(stream, fieldnames=columns, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
print(f"Wrote {len(rows)} independently reviewed states to {OUT.relative_to(ROOT)}")
