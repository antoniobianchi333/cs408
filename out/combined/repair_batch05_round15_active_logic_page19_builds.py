#!/usr/bin/env python3
"""Generate revision-guarded Slides API requests for Batch 5 Round 15.

Active-logic source PDF page 19 / Keynote order 20 has two build events:
one By Bullet Group chunk for the criteria and nine By Row chunks for the
truth-table header and C1–C8 rows. The native p86 remains the complete tenth
state; nine editable duplicates precede it. The first state removes the table
grid and cells; later states retain the grid and reveal the table rows in order.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
PRESENTATION_ID = "1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo"
SOURCE = "p86"
ROUND_SOURCE = ROOT / "out/.build/wip-batch-05/round63-page18/raw-output.json"
BUILD_AUDIT = ROOT / "out/.build/wip-batch-05/round58-source/09-active-logic-build-sequences.csv"
CLONES = tuple(f"b5p86s{i}" for i in range(1, 10))

TABLE_ROWS = (
    ("p86_i5003", "p86_i5004", "p86_i5005", "p86_i5006"),
    ("p86_i5007", "p86_i5008", "p86_i5009", "p86_i5010", "p86_i5011"),
    ("p86_i5012", "p86_i5013", "p86_i5014", "p86_i5015", "p86_i5016"),
    ("p86_i5017", "p86_i5018", "p86_i5019", "p86_i5020", "p86_i5021"),
    ("p86_i5022", "p86_i5023", "p86_i5024", "p86_i5025", "p86_i5026"),
    ("p86_i5027", "p86_i5028", "p86_i5029", "p86_i5030", "p86_i5031"),
    ("p86_i5032", "p86_i5033", "p86_i5034", "p86_i5035", "p86_i5036"),
    ("p86_i5037", "p86_i5038", "p86_i5039", "p86_i5040", "p86_i5041"),
    ("p86_i5042", "p86_i5043", "p86_i5044", "p86_i5045", "p86_i5086"),
)
TABLE_GRID = tuple(f"p86_i{i}" for i in range(5046, 5084))
TABLE_SUPPORT = ("p86_i5001",)


def main() -> None:
    raw = json.loads(ROUND_SOURCE.read_text(encoding="utf-8"))
    presentation = raw["structuredContent"]
    assert presentation["presentationId"] == PRESENTATION_ID
    revision = presentation["revisionId"]
    source_slide = next(slide for slide in presentation["slides"]
                        if slide["objectId"] == SOURCE)
    source_elements = [element["objectId"] for element in source_slide["pageElements"]]
    assert len(source_elements) == 109
    assert set(TABLE_GRID + TABLE_SUPPORT).issubset(source_elements)
    assert {element for row in TABLE_ROWS for element in row}.issubset(source_elements)

    with BUILD_AUDIT.open(encoding="utf-8-sig", newline="") as stream:
        build_rows = [row for row in csv.DictReader(stream)
                      if row["source_slide_order"] == "20"]
    assert len(build_rows) == 10
    event1 = [row for row in build_rows if row["slide_build_order"] == "1"]
    event2 = [row for row in build_rows if row["slide_build_order"] == "2"]
    assert len(event1) == 1 and event1[0]["delivery"] == "By Bullet Group"
    assert len(event2) == 9 and {row["delivery"] for row in event2} == {"By Row"}
    assert [row["build_chunk_order"] for row in event2] == [str(i) for i in range(2, 11)]

    requests = []
    for clone in CLONES:
        object_ids = {SOURCE: clone}
        object_ids.update({old: f"{clone}_{old.removeprefix(SOURCE + '_')}"
                           for old in source_elements})
        requests.append({"duplicateObject": {"objectId": SOURCE,
                                               "objectIds": object_ids}})

    for state, clone in enumerate(CLONES, start=1):
        visible_table_rows = max(0, state - 1)
        hidden = [element for row in TABLE_ROWS[visible_table_rows:]
                  for element in row]
        if state == 1:
            hidden.extend(TABLE_GRID)
            hidden.extend(TABLE_SUPPORT)
        for element in hidden:
            requests.append({"deleteObject": {
                "objectId": f"{clone}_{element.removeprefix(SOURCE + '_')}"}})

    # p86 is output 115, so its zero-based target position is 114.
    for offset, clone in enumerate(CLONES):
        requests.append({"updateSlidesPosition": {
            "slideObjectIds": [clone], "insertionIndex": 114 + offset}})

    print(json.dumps({"presentation_id": PRESENTATION_ID,
                      "required_revision_id": revision,
                      "requests": requests}, separators=(",", ":")))


if __name__ == "__main__":
    main()
