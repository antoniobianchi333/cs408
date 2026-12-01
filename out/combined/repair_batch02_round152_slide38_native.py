#!/usr/bin/env python3
"""Emit native typography and paragraph requests for Batch 2 output 300.

Output 300 is Input Space Fall PDF page 38 / Keynote slide 40 / WIP page 109.
Google imported the title/body as Arial and the Menlo code as Arial. Restoring
Menlo made Google export it as Times New Roman, so use the project-verified
monospace Source Code Pro for this editable code block while preserving its
mixed syntax colors. The imported 16.2 pt prompt bullet is visibly too large
and misplaced; replace it with a 9 pt editable circle at the measured source
position. Extend the code paragraph's right text area slightly to keep the
final brace on the source line without moving the dashed frame. Read the live
slide IDs and revision before applying these requests.
"""

from __future__ import annotations

import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p78"
TITLE_ID = "p78_i1437"
CODE_ID = "p78_i1439"
PROMPT_ID = "p78_i1440"
BULLET_ID = "b2r152_s38_bullet_01"
BULLET_CENTER_X = 1_074_420
BULLET_CENTER_Y = 2_861_310
BULLET_DIAMETER = 114_300


def font_request(object_id: str, family: str, size_pt: float) -> dict:
    return {
        "updateTextStyle": {
            "objectId": object_id,
            "textRange": {"type": "ALL"},
            "style": {
                "weightedFontFamily": {"fontFamily": family, "weight": 400},
                "fontSize": {"magnitude": size_pt, "unit": "PT"},
            },
            "fields": "weightedFontFamily,fontSize",
        }
    }


def build_requests() -> list[dict]:
    return [
        font_request(TITLE_ID, "Source Sans Pro", 67),
        font_request(PROMPT_ID, "Source Sans Pro", 36),
        font_request(CODE_ID, "Source Code Pro", 24),
        {
            "deleteParagraphBullets": {
                "objectId": PROMPT_ID,
                "textRange": {"type": "ALL"},
            }
        },
        {
            "updateParagraphStyle": {
                "objectId": PROMPT_ID,
                "textRange": {"type": "ALL"},
                "style": {
                    "indentStart": {"magnitude": 21.25, "unit": "PT"},
                    "indentFirstLine": {"magnitude": 21.25, "unit": "PT"},
                },
                "fields": "indentStart,indentFirstLine",
            }
        },
        {
            "updateParagraphStyle": {
                "objectId": CODE_ID,
                "textRange": {"type": "ALL"},
                "style": {"indentEnd": {"magnitude": -5, "unit": "PT"}},
                "fields": "indentEnd",
            }
        },
        {
            "createShape": {
                "objectId": BULLET_ID,
                "shapeType": "ELLIPSE",
                "elementProperties": {
                    "pageObjectId": SLIDE_ID,
                    "size": {
                        "width": {"magnitude": BULLET_DIAMETER, "unit": "EMU"},
                        "height": {"magnitude": BULLET_DIAMETER, "unit": "EMU"},
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": BULLET_CENTER_X - BULLET_DIAMETER // 2,
                        "translateY": BULLET_CENTER_Y - BULLET_DIAMETER // 2,
                        "unit": "EMU",
                    },
                },
            }
        },
        {
            "updateShapeProperties": {
                "objectId": BULLET_ID,
                "shapeProperties": {
                    "shapeBackgroundFill": {
                        "solidFill": {
                            "color": {"rgbColor": {"red": 0, "green": 0, "blue": 0}}
                        }
                    },
                    "outline": {"propertyState": "NOT_RENDERED"},
                },
                "fields": "shapeBackgroundFill,outline",
            }
        },
    ]


if __name__ == "__main__":
    print(json.dumps(build_requests(), ensure_ascii=False, separators=(",", ":")))
