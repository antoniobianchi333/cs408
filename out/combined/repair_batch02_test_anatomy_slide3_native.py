#!/usr/bin/env python3
"""Generate a guarded native insertion for Test Anatomy source slide 3.

The local source-mapped one-slide pilot and the existing WIP's p4 have the
same editable title, code box, and rule geometry. Duplicate that inspected
native slide, remap its element IDs, and insert the copy immediately before
p4 so the copied slide maps to source slide 3/output 8 and p4 remains output 9.

Before applying, read the canonical WIP, confirm p4 is slide position 8 with
exactly the three source elements listed here, and use its fresh revision ID as
the batchUpdate write control. The script prints requests; it never calls Drive.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p4"
TARGET_SLIDE = "r239o8"
INSERTION_INDEX = 7
SOURCE_ELEMENT_IDS = (242, 244, 245)


def requests() -> list[dict]:
    id_map = {
        SOURCE_SLIDE: TARGET_SLIDE,
        **{f"{SOURCE_SLIDE}_i{i}": f"{TARGET_SLIDE}_i{i}" for i in SOURCE_ELEMENT_IDS},
    }
    return [
        {"duplicateObject": {"objectId": SOURCE_SLIDE, "objectIds": id_map}},
        {"updateSlidesPosition": {"slideObjectIds": [TARGET_SLIDE], "insertionIndex": INSERTION_INDEX}},
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--confirm-source-elements", nargs="+", required=True)
    args = parser.parse_args()
    if set(args.confirm_source_elements) != {f"{SOURCE_SLIDE}_i{i}" for i in SOURCE_ELEMENT_IDS}:
        raise SystemExit("p4 source element IDs do not match the verified three-element source slide")
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "sourceSlide": SOURCE_SLIDE,
        "targetSlide": TARGET_SLIDE,
        "sourceOutput": 9,
        "insertedOutput": 8,
        "insertionIndex": INSERTION_INDEX,
        "requests": requests(),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
