#!/usr/bin/env python3
"""Generate native Slides API requests for Batch 5 source slide 47.

The six By Paragraph chunks reveal the equation, two instruction paragraphs,
then the three predicate conditions. Five cumulative native copies precede
the retained complete slide. This script only emits requests; the connected
Google Slides API performs all presentation reads and writes.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
PRESENTATION_ID = "1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo"
SOURCE = "p112"
REVISION = "IuYw3sEKMswXcQ"
AUDIT = ROOT / "out/.build/wip-batch-05/round58-source/09-active-logic-build-sequences.csv"
CLONES = tuple(f"b5p112s{i}" for i in range(1, 6))

ELEMENTS = (
    "p112_i6406", "p112_i6407", "p112_i6408", "p112_i6409",
    "p112_i6410", "p112_i6411", "p112_i6412", "p112_i6413",
    "p112_i6414", "p112_i6415", "p112_i6416", "p112_i6417",
    "p112_i6418", "p112_i6419", "p112_i6420", "p112_i6421",
    "p112_i6422", "p112_i6423", "p112_i6424", "p112_i6425",
    "p112_i6426", "p112_i6427", "p112_i6428", "p112_i6429",
    "p112_fix_iff",
)

CHUNKS = (
    ("Equation", ("p112_i6408", "p112_i6409", "p112_i6410", "p112_fix_iff")),
    ("Identify the clauses", ("p112_i6411", "p112_i6412")),
    ("Compute and simplify", ("p112_i6413", "p112_i6414", "p112_i6415", "p112_i6416")),
    ("pa = true", ("p112_i6417", "p112_i6418", "p112_i6419", "p112_i6420")),
    ("pb = c", ("p112_i6421", "p112_i6422", "p112_i6423", "p112_i6424")),
    ("pc = b", ("p112_i6425", "p112_i6426", "p112_i6427", "p112_i6429")),
)
STATIC = {"p112_i6406", "p112_i6407", "p112_i6428"}


def object_map(clone: str) -> dict[str, str]:
    mapped = {SOURCE: clone}
    mapped.update({element: f"{clone}_{element.removeprefix(SOURCE + '_')}"
                   if element.startswith(SOURCE + "_")
                   else f"{clone}_fix_iff"
                   for element in ELEMENTS})
    return mapped


def main() -> None:
    with AUDIT.open(encoding="utf-8-sig", newline="") as stream:
        rows = [r for r in csv.DictReader(stream)
                if r["keynote_source"] == "09-408st-active-logic-coverage.key"
                and r["source_slide_order"] == "47"]
    assert len(rows) == 6
    rows.sort(key=lambda r: int(r["build_chunk_order"]))
    assert [r["build_chunk_archive_id"] for r in rows] == [
        "4399398", "4399399", "4399400", "4399401", "4399402", "4399403"]
    assert all(r["delivery"] == "By Paragraph" for r in rows)
    assert all(r["effect"] == "apple:bc-appear" for r in rows)

    requests: list[dict] = [
        {"duplicateObject": {"objectId": SOURCE, "objectIds": object_map(clone)}}
        for clone in CLONES
    ]
    for state, clone in enumerate(CLONES, start=1):
        visible = set(STATIC)
        for _, ids in CHUNKS[:state]:
            visible.update(ids)
        for element in ELEMENTS:
            if element not in visible:
                target = object_map(clone)[element]
                requests.append({"deleteObject": {"objectId": target}})

    # The source is output 230 (zero-based index 229). Insert clones in order.
    requests.extend(
        {"updateSlidesPosition": {"slideObjectIds": [clone],
                                   "insertionIndex": 229 + offset}}
        for offset, clone in enumerate(CLONES)
    )
    payload = {
        "presentation_id": PRESENTATION_ID,
        "required_revision_id": REVISION,
        "source_slide": SOURCE,
        "states": [
            {"slide": clone, "visible_chunks": state,
             "summary": "; ".join(label for label, _ in CHUNKS[:state])}
            for state, clone in enumerate(CLONES, start=1)
        ] + [{"slide": SOURCE, "visible_chunks": 6,
              "summary": "; ".join(label for label, _ in CHUNKS)}],
        "requests": requests,
    }
    target = ROOT / "out/.build/wip-batch-05/round36-page45/slide-update-requests.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")),
                      encoding="utf-8")
    print(json.dumps({"revision": REVISION, "source_slide": SOURCE,
                      "states": payload["states"], "request_count": len(requests),
                      "request_file": str(target)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
