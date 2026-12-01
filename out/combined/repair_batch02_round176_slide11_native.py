#!/usr/bin/env python3
"""Emit revision-guarded native Slides requests for outputs 180–197.

Input Space Keynote slide 11 / Fall PDF page 11 has 18 cumulative states:
function callout, four table-column reveals, the partition sketch, and twelve
example-label/value reveals. The existing final source slide is ``p51`` at
WIP position 62. Duplicate it 17 times, move the original final state after
the clones, and delete unrevealed objects/columns from each clone.

This script only emits API request JSON. Read the current WIP revision before
each phase. Verify slide IDs/order after ``duplicate`` and ``reorder`` before
applying ``content``. Export and inspect all 18 full-WIP pages after the write.
"""

from __future__ import annotations

import argparse
import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE = "p51"
CLONES = tuple(f"r176o{output}" for output in range(180, 197))
INSERTION_INDEX = 79  # move final source state to WIP page 79, after 17 clones
TABLE = 460
TABLE_COLUMNS_BY_STATE = {2: 1, 3: 2, 4: 3, 5: 4}
SKETCH_GROUP = 461
EXAMPLE_TARGETS = (473, 479, 478, 484, 476, 483, 475, 481, 477, 482, 474, 480)
EXAMPLE_SHAPES = tuple(range(473, 485))


def all_source_ids() -> tuple[str, ...]:
    # Includes every top-level object and the ten editable children of group
    # p51_i461, plus the separately imported exact source portrait. ID 472 is
    # intentionally absent from the source slide and must not be mapped.
    ids = (*range(456, 472), *range(473, 487))
    return tuple(f"{SOURCE}_i{i}" for i in ids) + ("p51SourcePhotoExact",)


def clone_map(source: str, target: str) -> dict[str, str]:
    result = {source: target}
    suffixes = tuple(f"_i{i}" for i in (*range(456, 472), *range(473, 487))) + ("SourcePhotoExact",)
    for suffix in suffixes:
        result[source + suffix] = target + suffix
    return result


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
    requests: list[dict] = []
    for state, slide_id in enumerate((*CLONES, SOURCE), start=1):
        visible_examples = set(EXAMPLE_TARGETS[:max(0, state - 6)])
        if state == 1:
            requests.append({"deleteObject": {"objectId": f"{slide_id}_i{TABLE}"}})
        elif state in TABLE_COLUMNS_BY_STATE:
            keep = TABLE_COLUMNS_BY_STATE[state]
            # Delete rightmost columns so the table grows left-to-right in the
            # same geometry as the decoded By Column build.
            for col in reversed(range(keep, 4)):
                requests.append({"deleteTableColumn": {
                    "tableObjectId": f"{slide_id}_i{TABLE}",
                    "cellLocation": {"rowIndex": 0, "columnIndex": col},
                }})

        if state < 6:
            requests.append({"deleteObject": {"objectId": f"{slide_id}_i{SKETCH_GROUP}"}})

        for number in EXAMPLE_SHAPES:
            if number not in visible_examples:
                requests.append({"deleteObject": {"objectId": f"{slide_id}_i{number}"}})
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
                      "requests": requests}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
