#!/usr/bin/env python3
"""Prepare seven cumulative, editable states for Batch 5 source page 24."""
from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
PRESENTATION_ID = "1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo"
SOURCE = "p91"
REVISION = "TokqlxrIEaByQg"
BUILD_AUDIT = ROOT / "out/.build/wip-batch-05/round58-source/09-active-logic-build-sequences.csv"
SOURCE_MAP = ROOT / "out/combined/final-batches/batch-05-wip-source-map.csv"
OUT = ROOT / "out/.build/wip-batch-05/round66-page24/slide-update-requests.json"
CLONES = tuple(f"b5p91s{i}" for i in range(1, 8))

# Slides API page element IDs returned by the live API for p91 at REVISION.
SOURCE_ELEMENTS = tuple(f"p91_i{i}" for i in range(5242, 5292)) + ("SLIDES_API757687234_0",)

# Each chunk is the next visible paragraph/equation group in the decoded source.
CHUNKS = (
    ("Strategy 2 heading", ("p91_i5243", "p91_i5244", "p91_i5281")),
    ("Definition of p_ci", tuple(f"p91_i{i}" for i in range(5245, 5254))),
    ("First p_ci equation", tuple(f"p91_i{i}" for i in range(5254, 5261))),
    ("Expanded logical equation", tuple(f"p91_i{i}" for i in range(5261, 5270))),
    ("Satisfying assignments statement", tuple(f"p91_i{i}" for i in range(5270, 5275))),
    ("Simplifying statement", tuple(f"p91_i{i}" for i in range(5275, 5281)) + ("p91_i5282",)),
    ("Footnote definition", tuple(f"p91_i{i}" for i in range(5285, 5292))),
)

STATIC_ELEMENTS = {"p91_i5242", "p91_i5283", "p91_i5284", "SLIDES_API757687234_0"}


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        return list(reader.fieldnames or []), list(reader)


def main() -> None:
    _, build_rows = read_csv(BUILD_AUDIT)
    page_rows = sorted(
        (row for row in build_rows if row.get("source_slide_order") == "25"),
        key=lambda row: int(row["build_chunk_order"]),
    )
    assert len(page_rows) == 7
    assert [row["build_chunk_order"] for row in page_rows] == [str(i) for i in range(1, 8)]
    assert all(row["decoded_build_chunk_count"] == "7" for row in page_rows)
    assert [row["delivery"] for row in page_rows] == [
        "By Paragraph", "By Paragraph", "By Paragraph", "All at Once",
        "By Paragraph", "By Paragraph", "By Paragraph",
    ]
    assert page_rows[2]["chunk_automatic"] == "1" and page_rows[3]["chunk_automatic"] == "1"

    _, map_rows = read_csv(SOURCE_MAP)
    page24 = next(row for row in map_rows if row.get("wip_output_slide") == "138")
    assert page24["native_slide_id"] == SOURCE and page24["source_pdf_page"] == "24"
    assert len(SOURCE_ELEMENTS) == 51
    grouped = {item for _, ids in CHUNKS for item in ids}
    assert len(grouped) == 47
    assert grouped.isdisjoint(STATIC_ELEMENTS)
    assert grouped | STATIC_ELEMENTS == set(SOURCE_ELEMENTS)

    requests: list[dict[str, object]] = []
    for clone in CLONES:
        object_ids = {SOURCE: clone}
        object_ids.update({
            element: f"{clone}_{element.removeprefix('p91_')}"
            if element.startswith("p91_") else f"{clone}_image"
            for element in SOURCE_ELEMENTS
        })
        requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})

    for visible_count, clone in enumerate(CLONES, start=1):
        hidden = [element for _, ids in CHUNKS[visible_count:] for element in ids]
        for element in hidden:
            clone_id = (f"{clone}_{element.removeprefix('p91_')}"
                        if element.startswith("p91_") else f"{clone}_image")
            requests.append({"deleteObject": {"objectId": clone_id}})

    # The source slide is currently output 138 (zero-based index 137). Insert seven
    # clones immediately before it in the chunk order, leaving p91 as the final state.
    for offset, clone in enumerate(CLONES):
        requests.append({"updateSlidesPosition": {
            "slideObjectIds": [clone], "insertionIndex": 137 + offset}})

    descriptions = [
        "Chunk 1/7: Strategy 2 heading",
        "Chunk 2/7: definition of p_ci",
        "Chunk 3/7: first p_ci equation",
        "Chunk 4/7: automatic expanded logical equation",
        "Chunk 5/7: satisfying assignments statement",
        "Chunk 6/7: simplifying statement",
        "Chunk 7/7: footnote definition; complete source state",
    ]
    payload = {
        "presentation_id": PRESENTATION_ID,
        "required_revision_id": REVISION,
        "source_slide": SOURCE,
        "state_ids": [*CLONES, SOURCE],
        "state_descriptions": descriptions,
        "source_build_chunks": [
            {key: row.get(key, "") for key in (
                "slide_build_order", "build_id", "drawable_id", "delivery",
                "build_chunk_order", "build_chunk_archive_id", "build_chunk_index",
                "chunk_automatic", "chunk_referent", "build_chunk_note",
            )}
            for row in page_rows
        ],
        "requests": requests,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, separators=(",", ":")), encoding="utf-8")
    print(json.dumps({
        "presentation_id": PRESENTATION_ID,
        "required_revision_id": REVISION,
        "source_slide": SOURCE,
        "state_ids": payload["state_ids"],
        "chunk_count": len(CHUNKS),
        "request_count": len(requests),
        "request_file": str(OUT),
        "output_range_after_insert": "138-145",
    }, separators=(",", ":")))


if __name__ == "__main__":
    main()
