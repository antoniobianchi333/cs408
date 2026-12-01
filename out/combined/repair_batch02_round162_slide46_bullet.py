#!/usr/bin/env python3
"""Emit the Round 162 native bullet and text-inset repair for output 320.

Round 161 restored Source Sans Pro on output 320 but a full-size comparison
showed the imported native paragraph bullet was 14 px wide and shifted the
editable body text about 32 px to the right. This repair removes only that
paragraph bullet, restores the source text inset, and adds one editable 9 pt
black ellipse at the source bullet center. All text, table cells, title,
underline, citation, and 9 pt speaker notes remain native and unchanged.

Read the current Drive metadata and presentation revision before applying the
requests. Read back the page, export a fresh Google PDF, and compare WIP page
129 with exact Fall PDF page 46.
"""

from __future__ import annotations

import argparse
import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p86"
BODY_ID = "p86_i1559"
MARKER_ID = "b2r162_p86_pwc"
EMU_PER_PIXEL = 6_096  # 150 dpi on a 13004800 × 9753600 EMU slide.
BULLET_DIAMETER = 114_300  # 9 pt; about 19 px at 150 dpi.
BULLET_CENTER_PX = (177.0, 487.5)
TEXT_INSET_PT = 31.1  # First calibrated pass; superseded by 21 pt in align-text.
ALIGNED_TEXT_INSET_PT = 21.0  # Matches the source's visible text start after bullet removal.


def build_requests() -> list[dict]:
    center_x, center_y = BULLET_CENTER_PX
    return [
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
                    "indentStart": {"magnitude": TEXT_INSET_PT, "unit": "PT"},
                    "indentFirstLine": {"magnitude": TEXT_INSET_PT, "unit": "PT"},
                },
                "fields": "indentStart,indentFirstLine",
            }
        },
        {
            "createShape": {
                "objectId": MARKER_ID,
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
                        "translateX": round(center_x * EMU_PER_PIXEL - BULLET_DIAMETER / 2),
                        "translateY": round(center_y * EMU_PER_PIXEL - BULLET_DIAMETER / 2),
                        "unit": "EMU",
                    },
                },
            }
        },
        {
            "updateShapeProperties": {
                "objectId": MARKER_ID,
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


def build_alignment_requests() -> list[dict]:
    return [{
        "updateParagraphStyle": {
            "objectId": BODY_ID,
            "textRange": {"type": "ALL"},
            "style": {
                "indentStart": {"magnitude": ALIGNED_TEXT_INSET_PT, "unit": "PT"},
                "indentFirstLine": {"magnitude": ALIGNED_TEXT_INSET_PT, "unit": "PT"},
            },
            "fields": "indentStart,indentFirstLine",
        }
    }]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("repair", "align-text"), default="repair")
    args = parser.parse_args()
    requests = build_requests() if args.phase == "repair" else build_alignment_requests()
    print(json.dumps(requests, ensure_ascii=False, separators=(",", ":")))
