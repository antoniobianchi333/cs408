#!/usr/bin/env python3
"""Repair Batch 2 output 59, Test Anatomy source slide order 21.

The source inventory reports one complete static slide with no build events,
build chunks, or transition. The native Google import places the anatomy image
over the title and omits the source's pale image wash. Keep title, bullets,
code, image, and rule editable. The exact Fall PDF page 20 sets the editable
code frame bounds; restore Source Sans Pro and Source Code Pro after checking
native text ranges and preserve the three bold bullet labels explicitly.

Run `visual` once for layering and the editable white wash. Run `typography`
after verifying the live text ranges. Run `code_geometry` after comparing the
source render's dashed code frame and line starts.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p22"
IMAGE_ID = "p22_i485"
TITLE_ID = "p22_i483"
BODY_ID = "p22_i486"
CODE_ID = "p22_i487"
RULE_ID = "p22_i488"
WASH_ID = "p22_output59_visual_wash"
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
    font = lambda family, weight: {
        "fontFamily": family,
        "weightedFontFamily": {"fontFamily": family, "weight": weight},
    }
    return [
        {"updateTextStyle": {
            "objectId": TITLE_ID, "textRange": {"type": "ALL"},
            "style": font("Source Sans Pro", 400),
            "fields": "fontFamily,weightedFontFamily",
        }},
        {"updateTextStyle": {
            "objectId": BODY_ID, "textRange": {"type": "ALL"},
            "style": font("Source Sans Pro", 400),
            "fields": "fontFamily,weightedFontFamily",
        }},
        *[{
            "updateTextStyle": {
                "objectId": BODY_ID,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                "style": {**font("Source Sans Pro", 700), "bold": True},
                "fields": "fontFamily,weightedFontFamily,bold",
            }
        } for start, end in [(51, 60), (86, 102), (138, 149)]],
        {"updateTextStyle": {
            "objectId": CODE_ID, "textRange": {"type": "ALL"},
            "style": font("Source Code Pro", 400),
            "fields": "fontFamily,weightedFontFamily",
        }},
        *[{
            "updateParagraphStyle": {
                "objectId": BODY_ID,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                "style": {"indentStart": {"magnitude": 21.25 if start == 0 else 37.25, "unit": "PT"},
                          "indentFirstLine": {"magnitude": 7.03 if start == 0 else 27.03, "unit": "PT"}},
                "fields": "indentStart,indentFirstLine",
            }
        } for start, end in [(0, 50), (51, 85), (86, 138), (138, 187)]],
    ]


def code_geometry_requests() -> list[dict]:
    # Exact Fall PDF page 20 dashed code frame, measured on the 1024x768 pt
    # slide: x=46.5 pt, right=935.6 pt, top=527.5 pt, bottom=634.5 pt.
    # Frame bounds and code paragraph indentation are independent properties.
    return [
        # Keynote's nested code indentation uses one more monospaced space than
        # the Google import preserved. Insert at descending indices so each
        # source line's original range remains stable.
        {"insertText": {"objectId": CODE_ID, "insertionIndex": 143, "text": " "}},
        {"insertText": {"objectId": CODE_ID, "insertionIndex": 89, "text": " "}},
        {"insertText": {"objectId": CODE_ID, "insertionIndex": 25, "text": " "}},
        {"updateTextStyle": {
            "objectId": CODE_ID, "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Code Pro",
                      "weightedFontFamily": {"fontFamily": "Source Code Pro", "weight": 400}},
            "fields": "fontFamily,weightedFontFamily",
        }},
        {"updatePageElementTransform": {
            "objectId": CODE_ID,
            "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 3.7665, "scaleY": 0.453,
                          "translateX": 590550, "translateY": 6699250, "unit": "EMU"},
        }},
        {"updateParagraphStyle": {
            "objectId": CODE_ID,
            "textRange": {"type": "ALL"},
            "style": {"indentStart": {"magnitude": 27.7, "unit": "PT"},
                      "indentFirstLine": {"magnitude": 7.5, "unit": "PT"}},
            "fields": "indentStart,indentFirstLine",
        }},
    ]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("visual", "typography", "code_geometry"), nargs="?", default="visual")
    phase = parser.parse_args().phase
    requests = {"visual": visual_requests, "typography": typography_requests,
                "code_geometry": code_geometry_requests}[phase]()
    print(json.dumps({"presentationId": PRESENTATION_ID, "outputSlide": 59,
                      "sourceSlideOrder": 21, "slideId": SLIDE_ID,
                      "phase": phase, "requests": requests}, ensure_ascii=False, indent=2))
