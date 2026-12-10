#!/usr/bin/env python3
"""Generate revision-guarded Slides API requests for Batch 5 Round16.

Active-logic source PDF page 20 / Keynote order 21 reveals the truth-table
header and rows C1–C8 as nine By Row chunks, followed by criteria A–C together
as one By Bullet Group. Nine editable copies of p87 precede the complete p87.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
PRESENTATION_ID = "1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo"
SOURCE = "p87"
ROUND_SOURCE = ROOT / "out/.build/wip-batch-05/round64-page19/raw-output.json"
BUILD_AUDIT = ROOT / "out/.build/wip-batch-05/round58-source/09-active-logic-build-sequences.csv"
CLONES = tuple(f"b5p87s{i}" for i in range(1, 10))

TABLE_ROWS = (
    ("p87_i5112", "p87_i5113", "p87_i5114", "p87_i5115"),
    ("p87_i5116", "p87_i5117", "p87_i5118", "p87_i5119", "p87_i5120"),
    ("p87_i5121", "p87_i5122", "p87_i5123", "p87_i5124", "p87_i5125"),
    ("p87_i5126", "p87_i5127", "p87_i5128", "p87_i5129", "p87_i5130"),
    ("p87_i5131", "p87_i5132", "p87_i5133", "p87_i5134", "p87_i5135"),
    ("p87_i5136", "p87_i5137", "p87_i5138", "p87_i5139", "p87_i5140"),
    ("p87_i5141", "p87_i5142", "p87_i5143", "p87_i5144", "p87_i5145"),
    ("p87_i5146", "p87_i5147", "p87_i5148", "p87_i5149", "p87_i5150"),
    ("p87_i5151", "p87_i5152", "p87_i5153", "p87_i5154", "p87_i5195"),
)
CRITERIA = tuple(f"p87_i{i}" for i in range(5094, 5109)) + ("p87_i5111",)


def main() -> None:
    raw = json.loads(ROUND_SOURCE.read_text(encoding="utf-8"))
    presentation = raw["structuredContent"]
    assert presentation["presentationId"] == PRESENTATION_ID
    revision = presentation["revisionId"]
    source_slide = next(slide for slide in presentation["slides"]
                        if slide["objectId"] == SOURCE)
    source_elements = [element["objectId"] for element in source_slide["pageElements"]]
    assert len(source_elements) == 110
    assert set(CRITERIA + tuple(element for row in TABLE_ROWS for element in row)).issubset(source_elements)

    with BUILD_AUDIT.open(encoding="utf-8-sig", newline="") as stream:
        build_rows = [row for row in csv.DictReader(stream)
                      if row["source_slide_order"] == "21"]
    assert len(build_rows) == 10
    row_event = [row for row in build_rows if row["slide_build_order"] == "1"]
    criteria_event = [row for row in build_rows if row["slide_build_order"] == "2"]
    assert len(row_event) == 9 and {row["delivery"] for row in row_event} == {"By Row"}
    assert [row["build_chunk_order"] for row in row_event] == [str(i) for i in range(2, 11)]
    assert len(criteria_event) == 1 and criteria_event[0]["delivery"] == "By Bullet Group"

    requests = []
    for clone in CLONES:
        object_ids = {SOURCE: clone}
        object_ids.update({old: f"{clone}_{old.removeprefix(SOURCE + '_')}"
                           for old in source_elements})
        requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})

    for visible_rows, clone in enumerate(CLONES, start=1):
        hidden = [element for row in TABLE_ROWS[visible_rows:] for element in row]
        hidden.extend(CRITERIA)
        for element in hidden:
            requests.append({"deleteObject": {
                "objectId": f"{clone}_{element.removeprefix(SOURCE + '_')}"}})

    # p87 is output 125, so its zero-based insertion position is 124.
    for offset, clone in enumerate(CLONES):
        requests.append({"updateSlidesPosition": {
            "slideObjectIds": [clone], "insertionIndex": 124 + offset}})

    payload = {"presentation_id": PRESENTATION_ID,
               "required_revision_id": revision,
               "source_slide": SOURCE,
               "state_ids": [*CLONES, SOURCE],
               "requests": requests}
    out = ROOT / "out/.build/wip-batch-05/round65-page20/slide-update-requests.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, separators=(",", ":")), encoding="utf-8")
    print(json.dumps({key: payload[key] for key in
                      ("presentation_id", "required_revision_id", "source_slide", "state_ids")}
                     | {"request_count": len(requests), "request_file": str(out)},
                     separators=(",", ":")))


if __name__ == "__main__":
    main()
