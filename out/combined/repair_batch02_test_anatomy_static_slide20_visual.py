#!/usr/bin/env python3
"""Repair Batch 2 output 58, Test Anatomy source slide order 20.

The exact Fall PDF page 19 and native Google import have the same title/body,
anatomy image, and five-line editable code layout as the preceding static
slide. The import places the image over the title, leaves the image too dark,
and substitutes Arial for the source fonts. Keep the title, body, code, image,
rule, and wash editable. Measure the code frame and text starts on the exact
PDF render; keep the frame bounds and paragraph indentation as separate fixes.

Run `visual` once to restore layering and add the white wash. Run `typography`
after native readback verifies IDs and text ranges. Run `code_geometry` once
after confirming the current object text and transform.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p21"
IMAGE_ID = "p21_i479"
TITLE_ID = "p21_i477"
BODY_ID = "p21_i480"
CODE_ID = "p21_i481"
RULE_ID = "p21_i482"
WASH_ID = "p21_output58_visual_wash"
FOREGROUND_IDS = [TITLE_ID, BODY_ID, CODE_ID, RULE_ID]


def visual_requests() -> list[dict]:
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


def typography_requests() -> list[dict]:
    return [
        {"updateTextStyle": {
            "objectId": TITLE_ID,
            "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400}},
            "fields": "fontFamily,weightedFontFamily",
        }},
        {"updateTextStyle": {
            "objectId": BODY_ID,
            "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400}},
            "fields": "fontFamily,weightedFontFamily",
        }},
        {"updateTextStyle": {
            "objectId": BODY_ID,
            "textRange": {"type": "FIXED_RANGE", "startIndex": 51, "endIndex": 60},
            "style": {"fontFamily": "Source Sans Pro",
                      "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 700},
                      "bold": True},
            "fields": "fontFamily,weightedFontFamily,bold",
        }},
        {"updateTextStyle": {
            "objectId": BODY_ID,
            "textRange": {"type": "FIXED_RANGE", "startIndex": 86, "endIndex": 102},
            "style": {"fontFamily": "Source Sans Pro",
                      "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 700},
                      "bold": True},
            "fields": "fontFamily,weightedFontFamily,bold",
        }},
        {"updateTextStyle": {
            "objectId": CODE_ID,
            "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Code Pro",
                      "weightedFontFamily": {"fontFamily": "Source Code Pro", "weight": 400}},
            "fields": "fontFamily,weightedFontFamily",
        }},
        {"updateParagraphStyle": {
            "objectId": BODY_ID,
            "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": 50},
            "style": {"indentStart": {"magnitude": 21.25, "unit": "PT"},
                      "indentFirstLine": {"magnitude": 7.03, "unit": "PT"}},
            "fields": "indentStart,indentFirstLine",
        }},
        {"updateParagraphStyle": {
            "objectId": BODY_ID,
            "textRange": {"type": "FIXED_RANGE", "startIndex": 51, "endIndex": 85},
            "style": {"indentStart": {"magnitude": 37.25, "unit": "PT"},
                      "indentFirstLine": {"magnitude": 27.03, "unit": "PT"}},
            "fields": "indentStart,indentFirstLine",
        }},
        {"updateParagraphStyle": {
            "objectId": BODY_ID,
            "textRange": {"type": "FIXED_RANGE", "startIndex": 86, "endIndex": 138},
            "style": {"indentStart": {"magnitude": 37.25, "unit": "PT"},
                      "indentFirstLine": {"magnitude": 27.03, "unit": "PT"}},
            "fields": "indentStart,indentFirstLine",
        }},
    ]


def code_geometry_requests() -> list[dict]:
    # The exact Fall PDF page 19 measures the frame at approximately
    # x=45.8 pt, right=935 pt, top=516 pt, bottom=648 pt on a 1024×768 pt page.
    return [
        {"insertText": {"objectId": CODE_ID, "insertionIndex": 153, "text": " "}},
        {"insertText": {"objectId": CODE_ID, "insertionIndex": 121, "text": " "}},
        {"insertText": {"objectId": CODE_ID, "insertionIndex": 97, "text": " "}},
        {"insertText": {"objectId": CODE_ID, "insertionIndex": 33, "text": " "}},
        {"updatePageElementTransform": {
            "objectId": CODE_ID,
            "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 3.7665, "scaleY": 0.559,
                          "translateX": 582930, "translateY": 6553200, "unit": "EMU"},
        }},
        {"updateParagraphStyle": {
            "objectId": CODE_ID,
            "textRange": {"type": "ALL"},
            "style": {"indentStart": {"magnitude": 28.4, "unit": "PT"},
                      "indentFirstLine": {"magnitude": 10.7, "unit": "PT"}},
            "fields": "indentStart,indentFirstLine",
        }},
    ]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("visual", "typography", "code_geometry"), nargs="?", default="visual")
    phase = parser.parse_args().phase
    requests = {"visual": visual_requests, "typography": typography_requests,
                "code_geometry": code_geometry_requests}[phase]()
    print(json.dumps({"presentationId": PRESENTATION_ID, "outputSlide": 58,
                      "sourceSlideOrder": 20, "slideId": SLIDE_ID,
                      "phase": phase, "requests": requests}, ensure_ascii=False, indent=2))
