#!/usr/bin/env python3
"""Expand Test Anatomy Keynote source slide 37 into three static states.

The full native slide is ``p38`` at WIP page 99. Outputs 99 and 100 reveal
paragraph one and paragraphs one through two; retained ``p38`` becomes output
101. The available Fall PDF page 36 is the visual comparison source. Keep the
title and narrative editable, fade the anatomy picture behind them with an
editable white wash, preserve the existing blue rule and chain picture, and
retain 9 pt speaker notes.

This script emits Google Slides API requests only. Run each phase against a
fresh revision guard, then verify the native outline and rendered pages.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p38"
SOURCE_ELEMENTS = (586, 588, 589, 590, 591)
BODY_ID = 589
CLONES = ("r267o99", "r267o100")
INSERTION_INDEX = 98  # after p37 and before output 101 / retained full-state p38
TRIM_RANGES = ((73, 259), (197, 259))
BASE_EMU = 3_000_000
SLIDE_WIDTH_EMU = 13_004_800
SLIDE_HEIGHT_EMU = 9_753_600


def object_map(target: str) -> dict[str, str]:
    return {
        SOURCE_SLIDE: target,
        **{f"{SOURCE_SLIDE}_i{n}": f"{target}_i{n}" for n in SOURCE_ELEMENTS},
    }


def duplicate_requests() -> list[dict]:
    requests = [
        {"duplicateObject": {"objectId": SOURCE_SLIDE, "objectIds": object_map(clone)}}
        for clone in CLONES
    ]
    requests.extend(
        {"updateSlidesPosition": {"slideObjectIds": [clone],
                                  "insertionIndex": INSERTION_INDEX + offset}}
        for offset, clone in enumerate(CLONES)
    )
    return requests


def trim_requests() -> list[dict]:
    requests: list[dict] = []
    for clone, (start, end) in zip(CLONES, TRIM_RANGES):
        requests.extend([
            {"deleteText": {"objectId": f"{clone}_i{BODY_ID}",
                            "textRange": {"type": "FIXED_RANGE",
                                          "startIndex": start, "endIndex": end}}},
            {"deleteParagraphBullets": {"objectId": f"{clone}_i{BODY_ID}",
                                        "textRange": {"type": "FIXED_RANGE",
                                                      "startIndex": start,
                                                      "endIndex": start + 1}}},
        ])
    return requests


def visual_requests() -> list[dict]:
    requests: list[dict] = []
    for slide in (*CLONES, SOURCE_SLIDE):
        background = f"{slide}_i588"
        wash = f"{slide}_r267_white_wash"
        requests.extend([
            {"updatePageElementsZOrder": {
                "pageElementObjectIds": [background], "operation": "SEND_TO_BACK"}},
            {"createShape": {
                "objectId": wash,
                "shapeType": "RECTANGLE",
                "elementProperties": {
                    "pageObjectId": slide,
                    "size": {"width": {"magnitude": BASE_EMU, "unit": "EMU"},
                             "height": {"magnitude": BASE_EMU, "unit": "EMU"}},
                    "transform": {"scaleX": SLIDE_WIDTH_EMU / BASE_EMU,
                                  "scaleY": SLIDE_HEIGHT_EMU / BASE_EMU,
                                  "translateX": 0, "translateY": 0, "unit": "EMU"},
                },
            }},
            {"updateShapeProperties": {
                "objectId": wash,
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
                "pageElementObjectIds": [f"{slide}_i{n}" for n in (586, 589, 590, 591)],
                "operation": "BRING_TO_FRONT",
            }},
        ])
    return requests


def typography_requests() -> list[dict]:
    requests: list[dict] = []
    for slide in (*CLONES, SOURCE_SLIDE):
        for element in (586, BODY_ID):
            requests.append({"updateTextStyle": {
                "objectId": f"{slide}_i{element}",
                "textRange": {"type": "ALL"},
                "style": {"fontFamily": "Source Sans Pro"},
                "fields": "fontFamily",
            }})
        # Google Slides resets the imported weighted-font flag when the family
        # changes, so restore the source's blue bold emphasis explicitly.
        requests.append({"updateTextStyle": {
            "objectId": f"{slide}_i{BODY_ID}",
            "textRange": {"type": "FIXED_RANGE", "startIndex": 63, "endIndex": 72},
            "style": {"bold": True},
            "fields": "bold",
        }})
        requests.append({"updateTextStyle": {
            "objectId": f"{slide}_i{BODY_ID}",
            "textRange": {"type": "FIXED_RANGE", "startIndex": 72, "endIndex": 73},
            "style": {"bold": False},
            "fields": "bold",
        }})
    return requests


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("duplicate", "trim", "visual", "typography"))
    args = parser.parse_args()
    requests = {"duplicate": duplicate_requests(), "trim": trim_requests(),
                "visual": visual_requests(), "typography": typography_requests()}[args.phase]
    print(json.dumps({"presentationId": PRESENTATION_ID,
                      "sourceSlideObjectId": SOURCE_SLIDE,
                      "phase": args.phase,
                      "expectedOutputSlides": [99, 100, 101],
                      "requests": requests}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
