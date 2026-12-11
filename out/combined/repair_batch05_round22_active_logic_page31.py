#!/usr/bin/env python3
"""Prepare nine cumulative, editable states for Batch 5 source page 31.

The three source illustrations are already restored on native slide p98. This
script duplicates that editable slide, removes future text groups per state,
and places the nine clones immediately before the complete source state.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
PRESENTATION_ID = "1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo"
SOURCE = "p98"
BUILD_AUDIT = ROOT / "out/.build/wip-batch-05/round58-source/09-active-logic-build-sequences.csv"
OUT = ROOT / "out/.build/wip-batch-05/round22-page31/slide-update-requests.json"
CLONES = tuple(f"b5p98s{i}" for i in range(1, 10))

# Ten ordered By Paragraph source chunks, mapped to the imported text objects.
# The bullet glyphs and their text are separate editable shapes in p98.
CHUNKS = (
    ("Opening statement", ("p98_i5770", "p98_i5771", "p98_i5772")),
    ("General ACC heading", ("p98_i5773", "p98_i5774")),
    ("General ACC Pro", ("p98_i5775", "p98_i5776")),
    ("General ACC Con", ("p98_i5777", "p98_i5778")),
    ("Correlated ACC heading", ("p98_i5779", "p98_i5780")),
    ("Correlated ACC Pro", ("p98_i5781", "p98_i5782")),
    ("Correlated ACC Con", ("p98_i5783", "p98_i5784")),
    ("Restricted ACC heading", ("p98_i5785", "p98_i5786")),
    ("Restricted ACC Pro", ("p98_i5787", "p98_i5788")),
    ("Restricted ACC Con", ("p98_i5789", "p98_i5793")),
)

SOURCE_ELEMENTS = (
    "p98_i5768", "p98_i5769",
    *(f"p98_i{i}" for i in range(5770, 5790)),
    "p98_i5793", "p98_i5794", "p98_i5795",
    "b5p98_left_gnome", "b5p98_center_gnome", "b5p98_right_gnome",
)


def read_build_rows() -> list[dict[str, str]]:
    with BUILD_AUDIT.open(newline="", encoding="utf-8-sig") as stream:
        rows = [row for row in csv.DictReader(stream)
                if row.get("source_slide_order") == "32"]
    rows.sort(key=lambda row: int(row["build_chunk_order"]))
    assert len(rows) == 10
    assert [row["build_chunk_order"] for row in rows] == [str(i) for i in range(1, 11)]
    assert all(row["delivery"] == "By Paragraph" for row in rows)
    assert all(row["animation_type"] == "In" for row in rows)
    return rows


def clone_object_id(clone: str, source_object: str) -> str:
    if source_object.startswith("p98_"):
        return f"{clone}_{source_object.removeprefix('p98_')}"
    return f"{clone}_{source_object.removeprefix('b5p98_')}"


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", required=True,
                        help="Fresh Slides API revision after all three art elements are added")
    args = parser.parse_args()

    build_rows = read_build_rows()
    assert len(SOURCE_ELEMENTS) == 28
    visible_groups = [set(ids) for _, ids in CHUNKS]
    grouped = set().union(*visible_groups)
    assert len(grouped) == 21
    assert grouped == {f"p98_i{i}" for i in range(5770, 5790)} | {"p98_i5793"}

    requests: list[dict[str, object]] = []
    for clone in CLONES:
        object_ids = {SOURCE: clone}
        object_ids.update({element: clone_object_id(clone, element)
                           for element in SOURCE_ELEMENTS})
        requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})

    for visible_count, clone in enumerate(CLONES, start=1):
        hidden = [element for _, ids in CHUNKS[visible_count:] for element in ids]
        for element in hidden:
            requests.append({"deleteObject": {"objectId": clone_object_id(clone, element)}})

    # p98 is current output 185 (index 184). Insert each state before it in order.
    for offset, clone in enumerate(CLONES):
        requests.append({"updateSlidesPosition": {
            "slideObjectIds": [clone], "insertionIndex": 184 + offset}})

    descriptions = [f"Chunk {i}/10: {name}" for i, (name, _) in enumerate(CHUNKS, 1)]
    descriptions[-1] += "; complete source state follows at output 194"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "presentation_id": PRESENTATION_ID,
        "required_revision_id": args.revision,
        "source_slide": SOURCE,
        "state_ids": [*CLONES, SOURCE],
        "state_descriptions": descriptions,
        "source_build_chunks": [
            {key: row.get(key, "") for key in (
                "slide_build_order", "build_id", "drawable_id", "delivery",
                "build_chunk_order", "build_chunk_archive_id", "build_chunk_index",
                "chunk_automatic", "chunk_referent", "build_chunk_note",
            )}
            for row in build_rows
        ],
        "requests": requests,
    }
    OUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")),
                   encoding="utf-8")
    print(json.dumps({
        "revision": args.revision,
        "source_slide": SOURCE,
        "state_ids": payload["state_ids"],
        "chunk_count": len(CHUNKS),
        "source_element_count": len(SOURCE_ELEMENTS),
        "request_count": len(requests),
        "request_file": str(OUT),
        "output_range_after_insert": "185-194",
    }, separators=(",", ":")))


if __name__ == "__main__":
    main()
