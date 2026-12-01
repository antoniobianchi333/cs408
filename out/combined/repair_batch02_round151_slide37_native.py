#!/usr/bin/env python3
"""Emit the Round 151 native repair for Batch 2 output 299 / WIP page 108.

The exact Fall page uses Source Sans Pro and small circular bullets. The Google
import used Arial and oversized bullets. Round 151 restores Source Sans Pro
through a separate font update, then this request batch removes the imported
list bullets, positions the editable text to the source geometry, and creates
seven editable ellipse bullets at the exact source centers. It also restores
the source line spacing and vertical placement. This script only emits JSON;
apply it only after reading the live WIP and using a revision guard.
"""

from __future__ import annotations

import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p77"
TITLE_ID = "p77_i1425"
BODY_ID = "p77_i1426"
BODY_TRANSFORM = {
    "scaleX": 3.69996,
    "scaleY": 2.0955600000000003,
    "translateX": 952560,
    "translateY": 2613780,
    "unit": "EMU",
}

# Source page 37, normalized from its 1707 × 1280 px 120-dpi render to the
# 13,004,800 × 9,753,600 EMU Google Slides page. A 0.125-inch diameter matches
# the source bullet glyph bounds (about 15 × 16 px).
BULLET_CENTERS = (
    (1078019, 2971800),
    (1078019, 3543300),
    (1078019, 4114800),
    (1078019, 4686300),
    (1078019, 5257800),
    (1078019, 5829300),
    (1078019, 6400800),
)
BULLET_DIAMETER = 114300


def build_requests() -> list[dict]:
    requests: list[dict] = [
        {
            "updateTextStyle": {
                "objectId": TITLE_ID,
                "textRange": {"type": "ALL"},
                "style": {
                    "weightedFontFamily": {"fontFamily": "Source Sans Pro"},
                    "fontSize": {"magnitude": 59, "unit": "PT"},
                },
                "fields": "weightedFontFamily,fontSize",
            }
        },
        {
            "updateTextStyle": {
                "objectId": BODY_ID,
                "textRange": {"type": "ALL"},
                "style": {
                    "weightedFontFamily": {"fontFamily": "Source Sans Pro"},
                    "fontSize": {"magnitude": 36, "unit": "PT"},
                },
                "fields": "weightedFontFamily,fontSize",
            }
        },
        {
            "deleteParagraphBullets": {
                "objectId": BODY_ID,
                "textRange": {"type": "ALL"},
            }
        },
        {
            "updateParagraphStyle": {
                "objectId": BODY_ID,
                "textRange": {"type": "ALL"},
                "style": {
                    "indentStart": {"magnitude": 21, "unit": "PT"},
                    "indentFirstLine": {"magnitude": 21, "unit": "PT"},
                    "lineSpacing": 104,
                },
                "fields": "indentStart,indentFirstLine,lineSpacing",
            }
        },
        {
            "updatePageElementTransform": {
                "objectId": BODY_ID,
                "applyMode": "ABSOLUTE",
                "transform": BODY_TRANSFORM,
            }
        },
    ]

    for index, (center_x, center_y) in enumerate(BULLET_CENTERS, start=1):
        object_id = f"b2r151_s37_bullet_{index:02d}"
        requests.append(
            {
                "createShape": {
                    "objectId": object_id,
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
                            "translateX": round(center_x - BULLET_DIAMETER / 2),
                            "translateY": round(center_y - BULLET_DIAMETER / 2),
                            "unit": "EMU",
                        },
                    },
                }
            }
        )
        requests.append(
            {
                "updateShapeProperties": {
                    "objectId": object_id,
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
            }
        )
    return requests


if __name__ == "__main__":
    print(json.dumps(build_requests(), ensure_ascii=False, separators=(",", ":")))
