#!/usr/bin/env python3
"""Generate a native request to insert Test Anatomy source slide 5 state 1/2.

The active WIP already contains source slide 5's final state as native slide
`p6`. The build manifest hides only grouped object 388 in state 1/2. Clone the
editable final state, move the clone before `p6`, and remove that one future
group from the clone. Run this only after output 8 has been inserted, which
moves the retained final state to WIP page 19 (zero-based index 18); output 19
then occupies page 19 and shifts the retained final state to page 20.

This script makes no Drive calls. Before applying, read the live WIP and
confirm that output 19 is not already present, `p6` is still at page 19, all
53 original child IDs and 169 Round 241 diagram IDs exist, and the current
revision matches the revision guard supplied to batchUpdate. Never replay this
insertion against the already updated WIP.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p6"
TARGET_SLIDE = "r235o19"
INSERTION_INDEX_AFTER_OUTPUT8 = 18
SOURCE_ELEMENT_SUFFIXES = (
    317,
    *range(319, 355),
    377,
    *range(379, 394),
)
FUTURE_STATE_GROUP = 388
REPAIRED_GEOMETRY_IDS = tuple(
    [f"r241s5_c{i:02d}_s{j:02d}" for i in range(1, 21) for j in range(1, 8)]
    + [f"r241s5_l{i:02d}_s{j:02d}" for i in range(1, 4) for j in range(1, 3)]
    + [f"r241s5_a{i:02d}" for i in range(1, 24)]
)


def object_id_map() -> dict[str, str]:
    result = {SOURCE_SLIDE: TARGET_SLIDE}
    result.update({
        f"{SOURCE_SLIDE}_i{i}": f"{TARGET_SLIDE}_i{i}"
        for i in SOURCE_ELEMENT_SUFFIXES
    })
    result.update({
        # Round 241 applied the clone using object_id.slice(6), retaining the
        # underscore after "r241s5". Match those existing live clone IDs so a
        # reproducible future rebuild maps the same 169 geometry children.
        object_id: f"{TARGET_SLIDE}_{object_id.removeprefix('r241s5')}"
        for object_id in REPAIRED_GEOMETRY_IDS
    })
    return result


def requests() -> list[dict]:
    return [
        {"duplicateObject": {
            "objectId": SOURCE_SLIDE,
            "objectIds": object_id_map(),
        }},
        {"updateSlidesPosition": {
            "slideObjectIds": [TARGET_SLIDE],
            "insertionIndex": INSERTION_INDEX_AFTER_OUTPUT8,
        }},
        {"deleteObject": {"objectId": f"{TARGET_SLIDE}_i{FUTURE_STATE_GROUP}"}},
    ]


def main() -> None:
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "expected_inserted_output": 19,
        "expected_position_after_output8": INSERTION_INDEX_AFTER_OUTPUT8 + 1,
        "source_native_slide": SOURCE_SLIDE,
        "target_native_slide": TARGET_SLIDE,
        "deleted_future_state_group": FUTURE_STATE_GROUP,
        "mapped_source_children": len(object_id_map()) - 1,
        "requests": requests(),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
