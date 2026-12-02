#!/usr/bin/env python3
"""Generate a native request to insert Test Anatomy source slide 5 state 1/2.

The active WIP already contains source slide 5's final state as native slide
`p6`. The build manifest hides only grouped object 388 in state 1/2. Clone the
editable final state, move the clone before `p6`, and remove that one future
group from the clone. Run this only after output 8 has been inserted, which
moves the retained final state to zero-based index 18.

This script makes no Drive calls. Before applying, read the live WIP and
confirm that `p6` is at position 19 (zero-based index 18), that its complete
child object ID set is `p6_i317` through `p6_i393`, and that the current
revision matches the revision guard supplied to batchUpdate.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0z-T-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p6"
TARGET_SLIDE = "r235o19"
INSERTION_INDEX_AFTER_OUTPUT8 = 18
SOURCE_ELEMENT_IDS = tuple(range(317, 394))
FUTURE_STATE_GROUP = 388


def object_id_map() -> dict[str, str]:
    return {
        SOURCE_SLIDE: TARGET_SLIDE,
        **{f"{SOURCE_SLIDE}_i{i}": f"{TARGET_SLIDE}_i{i}" for i in SOURCE_ELEMENT_IDS},
    }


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
        "requests": requests(),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
