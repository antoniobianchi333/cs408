#!/usr/bin/env python3
"""Repair layering, fonts, and paragraph indents for Batch 2 output 57.

Test Anatomy source slide order 19 / Fall PDF page 18 is one complete static
slide: the source inventory reports no builds or transitions. The Google WIP
import placed the anatomy image above the editable title, made the background
too dark, and substituted Arial for the source fonts. The exact PDF embeds
Source Sans Pro and Menlo. Keep every source object editable, restore Source
Sans Pro on title/body and the project-verified Source Code Pro on code, and
measure the two body paragraph indents from the exact source page.

Run the `visual` phase once to add the background wash and repair z-order. Run
the `typography` phase after native readback confirms target text ranges. The
`code_geometry` phase restores the source-measured dashed-frame bounds and
continuation indentation after verifying the live code object's transform.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p20"
IMAGE_ID = "p20_i473"
FOREGROUND_IDS = ["p20_i471", "p20_i474", "p20_i475", "p20_i476"]
WASH_ID = "p20_output57_visual_wash"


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
            "objectId": "p20_i471",
            "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400}},
            "fields": "fontFamily,weightedFontFamily",
        }},
        {"updateTextStyle": {
            "objectId": "p20_i474",
            "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400}},
            "fields": "fontFamily,weightedFontFamily",
        }},
        {"updateTextStyle": {
            "objectId": "p20_i474",
            "textRange": {"type": "FIXED_RANGE", "startIndex": 51, "endIndex": 60},
            "style": {"fontFamily": "Source Sans Pro",
                      "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 700},
                      "bold": True},
            "fields": "fontFamily,weightedFontFamily,bold",
        }},
        {"updateTextStyle": {
            "objectId": "p20_i475",
            "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Code Pro",
                      "weightedFontFamily": {"fontFamily": "Source Code Pro", "weight": 400}},
            "fields": "fontFamily,weightedFontFamily",
        }},
        {"updateParagraphStyle": {
            "objectId": "p20_i474",
            "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": 50},
            "style": {"indentStart": {"magnitude": 21.25, "unit": "PT"},
                      "indentFirstLine": {"magnitude": 7.03, "unit": "PT"}},
            "fields": "indentStart,indentFirstLine",
        }},
        {"updateParagraphStyle": {
            "objectId": "p20_i474",
            "textRange": {"type": "FIXED_RANGE", "startIndex": 51, "endIndex": 85},
            "style": {"indentStart": {"magnitude": 37.25, "unit": "PT"},
                      "indentFirstLine": {"magnitude": 27.03, "unit": "PT"}},
            "fields": "indentStart,indentFirstLine",
        }},
    ]


def code_geometry_requests() -> list[dict]:
    # Exact Fall PDF page 18 measures the editable code frame at roughly
    # x=45.8 pt, right=935 pt, top=516 pt, bottom=648 pt (1024×768 pt page).
    # Text baselines and line starts are measured from the rendered source page.
    return [
        {"insertText": {"objectId": "p20_i475", "insertionIndex": 154, "text": " "}},
        {"insertText": {"objectId": "p20_i475", "insertionIndex": 122, "text": " "}},
        {"insertText": {"objectId": "p20_i475", "insertionIndex": 98, "text": " "}},
        {"insertText": {"objectId": "p20_i475", "insertionIndex": 26, "text": " "}},
        {"updatePageElementTransform": {
            "objectId": "p20_i475",
            "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 3.7665, "scaleY": 0.559,
                          "translateX": 582930, "translateY": 6553200, "unit": "EMU"},
        }},
        {"updateParagraphStyle": {
            "objectId": "p20_i475",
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
    print(json.dumps({"presentationId": PRESENTATION_ID, "outputSlide": 57,
                      "sourceSlideOrder": 19, "slideId": SLIDE_ID,
                      "phase": phase, "requests": requests}, ensure_ascii=False, indent=2))
