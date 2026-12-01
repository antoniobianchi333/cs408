#!/usr/bin/env python3
"""Emit the Round 158 native repair for Batch 2 output 313 / WIP page 122.

The Google import enlarged the source's 45%-size bullets to 36 pt and lost the
visible gap at a pair of adjacent whitespace runs. The exact Fall PDF page 44
provides the bullet centers below at 120 dpi. The repair keeps the text/table
editable, replaces the imported list bullets with editable 9 pt circles,
restores Source Sans Pro to the body, and replaces the collapsed double space
with a nonbreaking space. Apply only after reading the live slide and guarding
the write with the current presentation revision.
"""

from __future__ import annotations

import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p84"
BODY_ID = "p84_i1550"

# Measured from the exact Fall PDF page 44 at 120 dpi. Pixel coordinates are
# converted with 7,620 EMU per pixel (12700 EMU/pt × 72 pt/in ÷ 120 dpi).
BULLET_CENTERS = (
    (1_078_230, 2_970_962),
    (1_078_230, 4_815_002),
)
BULLET_DIAMETER = 114_300  # 0.125 in / 9 pt; source bounds are about 15×16 px.


def build_requests() -> list[dict]:
    requests: list[dict] = [
        {
            "replaceAllText": {
                "containsText": {
                    "text": "include  contain",
                    "matchCase": True,
                },
                "replaceText": "include\u00a0contain",
                "pageObjectIds": [SLIDE_ID],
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
                    "lineSpacing": 100,
                },
                "fields": "indentStart,indentFirstLine,lineSpacing",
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
        # Setting a paragraph-wide family/size may clear existing bold flags.
        # Restore the source's emphasis after that update: the opening label
        # and acronym, plus the two emphasized "all" terms.
        {
            "updateTextStyle": {
                "objectId": BODY_ID,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": 32},
                "style": {"bold": True},
                "fields": "bold",
            }
        },
        {
            "updateTextStyle": {
                "objectId": BODY_ID,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 71, "endIndex": 74},
                "style": {"bold": True},
                "fields": "bold",
            }
        },
        {
            "updateTextStyle": {
                "objectId": BODY_ID,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 100, "endIndex": 103},
                "style": {"bold": True},
                "fields": "bold",
            }
        },
    ]

    for index, (center_x, center_y) in enumerate(BULLET_CENTERS, start=1):
        object_id = f"b2r158_s44_bullet_{index:02d}"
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
