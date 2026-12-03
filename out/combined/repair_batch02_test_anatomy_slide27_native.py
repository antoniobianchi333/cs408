#!/usr/bin/env python3
"""Repair and expand Test Anatomy Keynote slide 27 in the Batch 2 WIP.

The source has three cumulative paragraph states. The existing editable p28
becomes output 80 / state 3 of 3; two editable clones are inserted at outputs
78–79. Run the visual, duplicate, and trim phases separately, using a fresh
revision ID for each Drive write and reading native order/text after changes.
This script only prints JSON request sets and makes no Drive calls.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p28"
TITLE_ID = "p28_i522"
IMAGE_ID = "p28_i524"
BODY_ID = "p28_i525"
BLUE_RULE_ID = "p28_i526"
WASH_ID = "p28_r257_visual_wash"
CLONES = ("r257o78", "r257o79")
BODY_END_INDEX = 183
TRIM_STARTS = (74, 130)
ELEMENT_IDS = ("p28_i522", "p28_i524", "p28_i525", "p28_i526", WASH_ID)


def object_map(target: str) -> dict[str, str]:
    return {
        SOURCE_SLIDE: target,
        **{source_id: f"{target}_{source_id.split('_', 1)[1]}"
           for source_id in ELEMENT_IDS if source_id != WASH_ID},
        WASH_ID: f"{target}_r257_visual_wash",
    }


def visual_requests() -> list[dict]:
    return [
        {"updatePageElementsZOrder": {
            "pageElementObjectIds": [IMAGE_ID], "operation": "SEND_TO_BACK",
        }},
        {"createShape": {
            "objectId": WASH_ID,
            "shapeType": "RECTANGLE",
            "elementProperties": {
                "pageObjectId": SOURCE_SLIDE,
                "size": {"width": {"magnitude": 13004800, "unit": "EMU"},
                        "height": {"magnitude": 9753600, "unit": "EMU"}},
                "transform": {"scaleX": 1, "scaleY": 1,
                              "translateX": 0, "translateY": 0, "unit": "EMU"},
            },
        }},
        {"updateShapeProperties": {
            "objectId": WASH_ID,
            "shapeProperties": {
                "shapeBackgroundFill": {"solidFill": {
                    "color": {"rgbColor": {"red": 1, "green": 1, "blue": 1}},
                    "alpha": 0.80,
                }},
                "outline": {"propertyState": "NOT_RENDERED"},
            },
            "fields": "shapeBackgroundFill.solidFill,outline",
        }},
        {"updatePageElementsZOrder": {
            "pageElementObjectIds": [TITLE_ID, BODY_ID, BLUE_RULE_ID],
            "operation": "BRING_TO_FRONT",
        }},
    ]


def duplicate_requests() -> list[dict]:
    requests = [
        {"duplicateObject": {"objectId": SOURCE_SLIDE,
                              "objectIds": object_map(clone)}}
        for clone in CLONES
    ]
    requests.extend([
        {"updateSlidesPosition": {"slideObjectIds": [CLONES[0]],
                                  "insertionIndex": 77}},
        {"updateSlidesPosition": {"slideObjectIds": [CLONES[1]],
                                  "insertionIndex": 78}},
    ])
    return requests


def trim_requests() -> list[dict]:
    return [
        {"deleteText": {
            "objectId": f"{slide}_i525",
            "textRange": {"type": "FIXED_RANGE",
                          "startIndex": start, "endIndex": BODY_END_INDEX},
        }}
        for slide, start in zip(CLONES, TRIM_STARTS)
    ]


def cleanup_requests() -> list[dict]:
    """Remove empty list paragraphs left by the earlier trim attempt."""
    return [
        {"deleteText": {
            "objectId": f"{slide}_i525",
            "textRange": {"type": "FIXED_RANGE",
                          "startIndex": start, "endIndex": start + 1},
        }}
        for slide, start in zip(CLONES, (74, 130))
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("visual", "duplicate", "trim", "cleanup"))
    args = parser.parse_args()
    requests = {"visual": visual_requests(), "duplicate": duplicate_requests(),
                "trim": trim_requests(), "cleanup": cleanup_requests()}[args.phase]
    print(json.dumps({"presentationId": PRESENTATION_ID,
                      "sourceSlideObjectId": SOURCE_SLIDE,
                      "phase": args.phase,
                      "requests": requests}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
