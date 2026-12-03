#!/usr/bin/env python3
"""Restore the three source line breaks in Batch 2 output 45's editable callout.

The text was imported as one editable 25.53 pt Arial run but Google wrapped it
into two lines and rendered it smaller than the exact Fall source. The native
edit restores the three source line breaks, uses 34 pt white Arial, moves the
text box upward, and rotates it to match the source callout. The panel and
every other slide object remain unchanged.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "goi8deGRMU_XuQ"
SLIDE_ID = "p16"  # Output 45; Test Anatomy source slide 15.
TEXT_ID = "p16_i447"
TEXT = "Take two minutes and brainstorm\neverything that can happen in the\narrange phase!"


def build_requests() -> list[dict]:
    return [
        {"deleteText": {"objectId": TEXT_ID, "textRange": {"type": "ALL"}}},
        {"insertText": {"objectId": TEXT_ID, "insertionIndex": 0, "text": TEXT}},
        {"updateTextStyle": {
            "objectId": TEXT_ID,
            "textRange": {"type": "ALL"},
            "style": {
                "fontFamily": "Arial",
                "weightedFontFamily": {"fontFamily": "Arial", "weight": 400},
                "fontSize": {"magnitude": 34, "unit": "PT"},
                "foregroundColor": {"opaqueColor": {"rgbColor": {"red": 1, "green": 1, "blue": 1}}},
                "bold": False,
                "italic": False,
            },
            "fields": "fontFamily,weightedFontFamily,fontSize,foregroundColor,bold,italic",
        }},
        {"updatePageElementTransform": {
            "objectId": TEXT_ID,
            "applyMode": "ABSOLUTE",
            "transform": {
                "scaleX": 2.53097,
                "shearX": 0.05736,
                "shearY": -0.40090,
                "scaleY": 0.36188,
                "translateX": 2520135,
                "translateY": 6772290,
                "unit": "EMU",
            },
        }},
    ]


if __name__ == "__main__":
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "slideObjectId": SLIDE_ID,
        "expectedRevision": EXPECTED_REVISION,
        "outputSlide": 45,
        "sourceSlideOrder": 15,
        "sourcePdfPage": 14,
        "objectId": TEXT_ID,
        "sourceText": "Take two minutes and brainstorm\neverything that can happen in the\narrange phase!",
        "fontFamily": "Arial",
        "fontSizePt": 34,
        "requests": build_requests(),
    }, ensure_ascii=False, indent=2))
