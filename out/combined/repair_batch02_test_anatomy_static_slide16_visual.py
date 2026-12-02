#!/usr/bin/env python3
"""Generate the native layering repair for Batch 2 output 46.

Test Anatomy source slide order 16 (Fall PDF page 15) is a complete static
slide: the source inventory has no build events, explicit builds, or
transition. The imported full-slide anatomy image covers the editable title
and makes the background too dark. Put the image behind a 0.80-alpha white
wash, then bring the editable title, code, and body text forward.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p17"
IMAGE_ID = "p17_i452"
FOREGROUND_IDS = ["p17_i450", "p17_i453", "p17_i454", "p17_i455"]
WASH_ID = "p17_visual_review_wash"


def requests() -> list[dict]:
    return [
        {"updatePageElementsZOrder": {
            "pageElementObjectIds": [IMAGE_ID], "operation": "SEND_TO_BACK"}},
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
            "pageElementObjectIds": FOREGROUND_IDS, "operation": "BRING_TO_FRONT"}},
    ]


if __name__ == "__main__":
    print(json.dumps({"presentationId": PRESENTATION_ID, "outputSlide": 46,
                      "sourceSlideOrder": 16, "slideId": SLIDE_ID,
                      "requests": requests()}, ensure_ascii=False, indent=2))
