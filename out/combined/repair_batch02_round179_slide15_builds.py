#!/usr/bin/env python3
"""Emit native requests for Batch 2 outputs 210–211, Input Space slide 15.

The source has two cumulative static states: first the red diagonal line, then
both diagonals (the completed X). Duplicate the current full-WIP source slide
p55 as r179o210, move the retained source to the second position, and remove
only the second diagonal from the first state. The repair phase replaces only
the malformed photo crop, reduces the editable example/member labels to 22 pt,
widens the null text box, and sets the table widths. On the retained source
slide, Google rendered the replaced image too small despite matching frame
transforms. The recreate-source-photo phase recreates that single native
picture with explicit size and position, then sends it behind the other slide
objects. Each phase is emitted separately so it can be revision-guarded and
verified. This script only emits JSON; it makes no Drive calls.
"""
from __future__ import annotations
import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE = "p55"
FIRST_STATE = "r179o210"
INSERTION_INDEX = 93  # current readback shows the next slot is one-based page 93
TABLE_WIDTHS_EMU = (2_830_700, 949_450, 958_450, 1_009_375, 1_009_250)
PHOTO_PATH = "/home/antoniob/git/cs408/out/.build/batch-02/round180-slide15/source-photo-crop.png"
SOURCE_ELEMENT_IDS = tuple(
    f"{SOURCE}_i{i}" for i in (*range(595, 600), *range(610, 628))
)
SECOND_DIAGONAL_ID = f"{FIRST_STATE}_i625"
SOURCE_PHOTO_ID = "p55_photo_repaired_r180"


def duplicate_requests() -> list[dict]:
    mapping = {SOURCE: FIRST_STATE}
    mapping.update({old: FIRST_STATE + old[len(SOURCE):] for old in SOURCE_ELEMENT_IDS})
    return [{"duplicateObject": {"objectId": SOURCE, "objectIds": mapping}}]


def reorder_requests(insertion_index: int = INSERTION_INDEX) -> list[dict]:
    if insertion_index < 0:
        raise ValueError("insertion index must be nonnegative")
    return [{"updateSlidesPosition": {"slideObjectIds": [SOURCE], "insertionIndex": insertion_index}}]


def content_requests() -> list[dict]:
    return [{"deleteObject": {"objectId": SECOND_DIAGONAL_ID}}]


def style_requests(slide_id: str) -> list[dict]:
    table_id = f"{slide_id}_i623"
    requests = [
        {
            "updateTableColumnProperties": {
                "objectId": table_id,
                "columnIndices": [index],
                "tableColumnProperties": {
                    "columnWidth": {"magnitude": width, "unit": "EMU"}
                },
                "fields": "columnWidth",
            }
        }
        for index, width in enumerate(TABLE_WIDTHS_EMU)
    ]
    requests.extend(
        {
            "updateTextStyle": {
                "objectId": f"{slide_id}_i{shape_id}",
                "textRange": {"type": "ALL"},
                "style": {"fontSize": {"magnitude": 22, "unit": "PT"}},
                "fields": "fontSize",
            }
        }
        for shape_id in range(611, 623)
    )
    requests.extend([
        {
            "updatePageElementTransform": {
                "objectId": f"{slide_id}_i611",
                "applyMode": "ABSOLUTE",
                "transform": {
                    "scaleX": 0.32,
                    "scaleY": 0.429,
                    "translateX": 3_226_680,
                    "translateY": 7_763_760,
                    "unit": "EMU",
                },
            }
        },
        {
            "updatePageElementTransform": {
                "objectId": f"{slide_id}_i618",
                "applyMode": "ABSOLUTE",
                "transform": {
                    "scaleX": 0.5718,
                    "scaleY": 0.429,
                    "translateX": 3_709_800,
                    "translateY": 8_960_760,
                    "unit": "EMU",
                },
            }
        },
    ])
    return requests


def repair_requests(slide_id: str) -> list[dict]:
    requests = style_requests(slide_id)
    requests.extend([
        {
            "updatePageElementTransform": {
                "objectId": f"{slide_id}_i610",
                "applyMode": "ABSOLUTE",
                "transform": {
                    "scaleX": 51.7875,
                    "scaleY": 131.58956521739134,
                    "translateX": 0,
                    "translateY": 6_347_880,
                    "unit": "EMU",
                },
            }
        },
        {"replaceImage": {"imageObjectId": f"{slide_id}_i610", "url": PHOTO_PATH}},
    ])
    return requests


def recreate_source_photo_requests() -> list[dict]:
    return [
        {"deleteObject": {"objectId": f"{SOURCE}_i610"}},
        {
            "createImage": {
                "objectId": SOURCE_PHOTO_ID,
                "url": PHOTO_PATH,
                "elementProperties": {
                    "pageObjectId": SOURCE,
                    "size": {
                        "width": {"magnitude": 2_480_699, "unit": "EMU"},
                        "height": {"magnitude": 3_404_881, "unit": "EMU"},
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 2_551,
                        "translateY": 6_347_880,
                        "unit": "EMU",
                    },
                },
            }
        },
        {
            "updatePageElementsZOrder": {
                "pageElementObjectIds": [SOURCE_PHOTO_ID],
                "operation": "SEND_TO_BACK",
            }
        },
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("duplicate", "reorder", "content", "repair", "finish", "recreate-source-photo"))
    parser.add_argument("--insertion-index", type=int, default=INSERTION_INDEX)
    parser.add_argument("--slide-id", default=SOURCE,
                        help="slide to repair (p55 or r179o210)")
    args = parser.parse_args()
    requests = {"duplicate": duplicate_requests,
                "reorder": lambda: reorder_requests(args.insertion_index),
                "content": content_requests,
                "repair": lambda: repair_requests(args.slide_id),
                "finish": lambda: style_requests(args.slide_id),
                "recreate-source-photo": recreate_source_photo_requests}[args.phase]()
    print(json.dumps({"presentationId": PRESENTATION_ID, "phase": args.phase,
                      "requests": requests}, ensure_ascii=False, separators=(",", ":")))

if __name__ == "__main__":
    main()
