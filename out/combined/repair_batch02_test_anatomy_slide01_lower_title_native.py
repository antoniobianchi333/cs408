#!/usr/bin/env python3
"""Restore the Test Anatomy cover's editable lower title typography."""

import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "bZLyY37qzdtiXg"
SLIDE_ID = "p2"
PANEL_ID = "p2_i235"
TITLE_ID = "p2_i235_title_r310"
TITLE = "ANATOMY OF A TEST"


def text_style_request(start: int, end: int, size_pt: float) -> dict[str, object]:
    return {
        "updateTextStyle": {
            "objectId": TITLE_ID,
            "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
            "style": {
                "fontFamily": "Bebas Neue",
                "fontSize": {"magnitude": size_pt, "unit": "PT"},
                "smallCaps": False,
                "bold": False,
                "foregroundColor": {
                    "opaqueColor": {"rgbColor": {"red": 0.95686275, "green": 0.9411765, "blue": 0.8980392}}
                },
            },
            "fields": "fontFamily,fontSize,smallCaps,bold,foregroundColor",
        }
    }


def build_requests() -> list[dict[str, object]]:
    return [
        {"duplicateObject": {"objectId": PANEL_ID, "objectIds": {PANEL_ID: TITLE_ID}}},
        {
            "updateShapeProperties": {
                "objectId": TITLE_ID,
                "shapeProperties": {"shapeBackgroundFill": {"solidFill": {"alpha": 0}}},
                "fields": "shapeBackgroundFill.solidFill.alpha",
            }
        },
        {"deleteText": {"objectId": PANEL_ID, "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": 17}}},
        {"deleteText": {"objectId": TITLE_ID, "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": 17}}},
        {"insertText": {"objectId": TITLE_ID, "insertionIndex": 0, "text": TITLE}},
        text_style_request(0, 17, 80),
        text_style_request(0, 1, 100),
        text_style_request(11, 12, 100),
        text_style_request(13, 14, 100),
        {"updatePageElementsZOrder": {"pageElementObjectIds": [TITLE_ID], "operation": "BRING_TO_FRONT"}},
    ]


if __name__ == "__main__":
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "expectedRevisionId": EXPECTED_REVISION,
        "slideId": SLIDE_ID,
        "panelObjectId": PANEL_ID,
        "titleObjectId": TITLE_ID,
        "sourceStyle": {"fontFamily": "Bebas Neue", "caps": 100, "smallCaps": 80},
        "requests": build_requests(),
    }, indent=2))
