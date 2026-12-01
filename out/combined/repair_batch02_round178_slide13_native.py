#!/usr/bin/env python3
"""Emit revision-guarded native requests for Batch 2 outputs 203–208.

Input Space Keynote slide 13 / exact Fall PDF page 13 has six cumulative
states: five left-to-right table-column reveals, followed by the final
``∈b4`` membership callout. Duplicate the existing full-WIP slide ``p53``
five times, move the retained final source state after its clones, remove
unrevealed table columns and the final callout from earlier states, and apply
the existing Round 115 editable table/example repairs. This script only emits
JSON; it makes no Drive calls.
"""

from __future__ import annotations

import argparse
import json

from repair_batch02_inputspace_slide13_build_table_examples import build_requests as style_requests


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE = "p53"
CLONES = tuple(f"r178o{output}" for output in range(203, 208))
INSERTION_INDEX = 90  # place the retained sixth state after outputs 203–207
TABLE = 537
FINAL_CALLOUT = 559


def source_object_ids(source: str) -> tuple[str, ...]:
    element_ids = (*range(533, 549), *range(550, 563))
    return (source, *(f"{source}_i{i}" for i in element_ids), f"{source}SourcePhotoExact")


def clone_map(source: str, target: str) -> dict[str, str]:
    return {object_id: target + object_id[len(source):]
            for object_id in source_object_ids(source)}


def duplicate_requests() -> list[dict]:
    requests: list[dict] = []
    previous = SOURCE
    for clone in CLONES:
        requests.append({"duplicateObject": {
            "objectId": previous,
            "objectIds": clone_map(previous, clone),
        }})
        previous = clone
    return requests


def reorder_requests(insertion_index: int = INSERTION_INDEX) -> list[dict]:
    if insertion_index < 0:
        raise ValueError("insertion index must be nonnegative")
    return [{"updateSlidesPosition": {
        "slideObjectIds": [SOURCE],
        "insertionIndex": insertion_index,
    }}]


def content_requests() -> list[dict]:
    slides = (*CLONES, SOURCE)
    requests: list[dict] = []
    for state, slide_id in enumerate(slides, start=1):
        if state < 6:
            # State N keeps the first N source columns; delete from the right.
            for column_index in reversed(range(state, 5)):
                requests.append({"deleteTableColumn": {
                    "tableObjectId": f"{slide_id}_i{TABLE}",
                    "cellLocation": {"rowIndex": 0, "columnIndex": column_index},
                }})
            requests.append({"deleteObject": {
                "objectId": f"{slide_id}_i{FINAL_CALLOUT}",
            }})

    requests.extend(style_requests(list(slides)))
    return requests


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("duplicate", "reorder", "content"))
    parser.add_argument("--insertion-index", type=int, default=INSERTION_INDEX)
    args = parser.parse_args()
    if args.phase == "duplicate":
        requests = duplicate_requests()
    elif args.phase == "reorder":
        requests = reorder_requests(args.insertion_index)
    else:
        requests = content_requests()
    print(json.dumps({"presentationId": PRESENTATION_ID, "phase": args.phase,
                      "requests": requests}, ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    main()
