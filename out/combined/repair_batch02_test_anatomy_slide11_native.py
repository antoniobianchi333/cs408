#!/usr/bin/env python3
"""Generate native Google Slides requests for Test Anatomy source slide 11.

Outputs 37–40 are the first four cumulative paragraph states from the editable
"Anatomy of a test case" text on native slide p12. The existing p12 remains
output 41 with the complete five-paragraph state. The source/build sequence is
title, setup, run, check, cleanup. Keep the final newline when trimming so the
shape remains valid, then repair the shared source slide's image/title layering
on all five outputs.

The generator makes no Drive calls. Read the live presentation and p12 before
each phase, use a revision guard for writes, and read order/content back after.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p12"
SOURCE_ELEMENTS = (413, 415, 416, 417, 418)
OUTPUTS = tuple(range(37, 41))
CLONES = tuple(f"r244o{output}" for output in OUTPUTS)
INSERTION_INDEX = 36  # before retained output 41 / native p12
BODY_ELEMENT = 417
TRIM_END = 165  # preserve required final newline at index 165..166
TRIM_STARTS = (24, 56, 88, 133)


def object_map(source: str, target: str) -> dict[str, str]:
    return {
        source: target,
        **{f"{source}_i{element}": f"{target}_i{element}" for element in SOURCE_ELEMENTS},
    }


def duplicate_requests() -> list[dict]:
    requests = [
        {"duplicateObject": {"objectId": SOURCE_SLIDE,
                              "objectIds": object_map(SOURCE_SLIDE, clone)}}
        for clone in CLONES
    ]
    # Move each copy individually: Slides validates positions against the
    # current order and rejects a bundled forward list for adjacent clones.
    requests.extend(
        {"updateSlidesPosition": {"slideObjectIds": [clone],
                                  "insertionIndex": INSERTION_INDEX + offset}}
        for offset, clone in enumerate(CLONES)
    )
    return requests


def content_requests() -> list[dict]:
    return [
        {"deleteText": {"objectId": f"{slide}_i{BODY_ELEMENT}",
                         "textRange": {"type": "FIXED_RANGE",
                                       "startIndex": trim_start,
                                       "endIndex": TRIM_END}}}
        for slide, trim_start in zip(CLONES, TRIM_STARTS)
    ]


def bullet_cleanup_requests() -> list[dict]:
    """Remove the empty inherited bullet left after trimming each clone."""
    return [
        {"deleteParagraphBullets": {
            "objectId": f"{slide}_i{BODY_ELEMENT}",
            "textRange": {"type": "FIXED_RANGE",
                          "startIndex": trim_start,
                          "endIndex": trim_start + 1},
        }}
        for slide, trim_start in zip(CLONES, TRIM_STARTS)
    ]


def visual_repair_requests() -> list[dict]:
    """Restore title contrast and the source's washed anatomical backdrop."""
    requests = []
    for slide in (*CLONES, SOURCE_SLIDE):
        image = f"{slide}_i415"
        overlay = f"{slide}_wash"
        foreground = [f"{slide}_i{element}" for element in (413, 416, 417, 418)]
        requests.extend([
            {"updatePageElementsZOrder": {
                "pageElementObjectIds": [image], "operation": "SEND_TO_BACK"}},
            {"createShape": {
                "objectId": overlay,
                "shapeType": "RECTANGLE",
                "elementProperties": {
                    "pageObjectId": slide,
                    "size": {"width": {"magnitude": 13004800, "unit": "EMU"},
                             "height": {"magnitude": 9753600, "unit": "EMU"}},
                    "transform": {"scaleX": 1, "scaleY": 1,
                                  "translateX": 0, "translateY": 0, "unit": "EMU"},
                },
            }},
            {"updateShapeProperties": {
                "objectId": overlay,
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
                "pageElementObjectIds": foreground, "operation": "BRING_TO_FRONT"}},
        ])
    return requests


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("duplicate", "content", "bullets", "visual"))
    args = parser.parse_args()
    requests = {
        "duplicate": duplicate_requests,
        "content": content_requests,
        "bullets": bullet_cleanup_requests,
        "visual": visual_repair_requests,
    }[args.phase]()
    print(json.dumps({"presentationId": PRESENTATION_ID,
                      "phase": args.phase,
                      "expectedOutputSlides": list(OUTPUTS),
                      "requests": requests}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
