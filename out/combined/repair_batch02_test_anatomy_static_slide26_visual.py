#!/usr/bin/env python3
"""Repair Test Anatomy source slide 26 / Batch 2 output 77 in native Slides.

The source is a single static state. This generator preserves its editable
anatomy image, title, body, code, divider, blue rule, and blue Observe callout.
It emits JSON request sets only; Drive calls are made separately and must use
a freshly read presentation revision.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p27"
IMAGE_ID = "p27_i515"
TITLE_ID = "p27_i513"
BODY_ID = "p27_i516"
CODE_ID = "p27_i517"
CODE_RULE_ID = "p27_i518"
CALLOUT_ID = "p27_i519"
CALLOUT_TEXT_ID = "p27_i520"
BLUE_RULE_ID = "p27_i521"
WASH_ID = "p27_r256_visual_wash"
CALLOUT_TEXT = "Observe: An experiment (or test) is only as good as the assumptions it makes."
CALLOUT_LINE1 = "Observe: An experiment (or test) is only"


def visual_requests() -> list[dict]:
    return [
        {"updatePageElementsZOrder": {
            "pageElementObjectIds": [IMAGE_ID],
            "operation": "SEND_TO_BACK",
        }},
        {"createShape": {
            "objectId": WASH_ID,
            "shapeType": "RECTANGLE",
            "elementProperties": {
                "pageObjectId": SLIDE_ID,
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
            "pageElementObjectIds": [TITLE_ID, BODY_ID, CODE_ID, CALLOUT_ID,
                                     CALLOUT_TEXT_ID, BLUE_RULE_ID],
            "operation": "BRING_TO_FRONT",
        }},
    ]


def callout_requests() -> list[dict]:
    # Source PDF page 25 breaks after "only" and tilts the text with the blue
    # banner. Google import reduced the text via autofit and dropped that tilt.
    return [
        {"insertText": {
            "objectId": CALLOUT_TEXT_ID,
            "insertionIndex": len(CALLOUT_LINE1) + 1,
            "text": "\n",
        }},
        {"updateShapeProperties": {
            "objectId": CALLOUT_TEXT_ID,
            "shapeProperties": {"autofit": {"autofitType": "NONE"},
                                "contentAlignment": "MIDDLE"},
            "fields": "autofit.autofitType,contentAlignment",
        }},
        {"updateParagraphStyle": {
            "objectId": CALLOUT_TEXT_ID,
            "textRange": {"type": "ALL"},
            "style": {"lineSpacing": 100, "alignment": "START"},
            "fields": "lineSpacing,alignment",
        }},
        {"updatePageElementTransform": {
            "objectId": CALLOUT_TEXT_ID,
            "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 2.80044, "scaleY": 0.80,
                          "shearX": 0.12, "shearY": -0.48,
                          "translateX": 2050000, "translateY": 3480000,
                          "unit": "EMU"},
        }},
    ]


def typography_requests() -> list[dict]:
    # Google import had shrunk the text to 15.91 pt. The exact Fall PDF uses
    # approximately 34 pt in the rotated blue banner; preserve the two source
    # lines and bold lead-in while restoring the readable source scale.
    return [{"updateTextStyle": {
        "objectId": CALLOUT_TEXT_ID,
        "textRange": {"type": "ALL"},
        "style": {"fontSize": {"magnitude": 34, "unit": "PT"}},
        "fields": "fontSize",
    }}]


def rotation_requests() -> list[dict]:
    return [{"updatePageElementTransform": {
        "objectId": CALLOUT_TEXT_ID,
        "applyMode": "ABSOLUTE",
        "transform": {"scaleX": 2.80044, "scaleY": 0.80,
                      "shearX": 0.12, "shearY": -0.48,
                      "translateX": 2050000, "translateY": 3480000,
                      "unit": "EMU"},
    }}]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("visual", "callout", "typography", "rotation"))
    args = parser.parse_args()
    requests = {"visual": visual_requests(), "callout": callout_requests(),
                "typography": typography_requests(),
                "rotation": rotation_requests()}[args.phase]
    print(json.dumps({"presentationId": PRESENTATION_ID,
                      "slideObjectId": SLIDE_ID,
                      "phase": args.phase,
                      "requests": requests}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
