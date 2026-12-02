#!/usr/bin/env python3
"""Repair the nine editable states for Input Space slide 33 / outputs 276–284.

Google imported the source text and icons, but the output PDF shows the first
and nested paragraph text indented too far right, the final build wraps one line
too early, and the source bold on “Step 1” is missing. Apply these native style
updates to the existing nine states in the same full WIP; slide order, icons,
divider lines, title geometry, and 9 pt notes remain unchanged.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"

# (body object, number of cumulative paragraphs present)
STATES = [
    ("p73_i1394", 1),
    *((f"r146body{n}", n) for n in range(2, 10)),
]

TOP_LEVEL_INDENT_PT = 20.68
NESTED_INDENT_PT = 39.0


def requests() -> list[dict]:
    out: list[dict] = []
    paragraph_bounds = [
        (0, 66, TOP_LEVEL_INDENT_PT),
        (66, 101, TOP_LEVEL_INDENT_PT),
        (101, 133, NESTED_INDENT_PT),
        (133, 165, NESTED_INDENT_PT),
        (165, 197, NESTED_INDENT_PT),
        (197, 255, TOP_LEVEL_INDENT_PT),
        (255, 289, NESTED_INDENT_PT),
        (289, 323, NESTED_INDENT_PT),
        (323, 357, NESTED_INDENT_PT),
    ]
    for body_id, paragraph_count in STATES:
        out.append({
            "updateTextStyle": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": 6},
                "style": {"bold": True},
                "fields": "bold",
            }
        })
        out.append({
            "updateParagraphStyle": {
                "objectId": body_id,
                "textRange": {"type": "ALL"},
                "style": {"lineSpacing": 103},
                "fields": "lineSpacing",
            }
        })
        for start, end, indent in paragraph_bounds[:paragraph_count]:
            out.append({
                "updateParagraphStyle": {
                    "objectId": body_id,
                    "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                    "style": {"indentStart": {"magnitude": indent, "unit": "PT"}},
                    "fields": "indentStart",
                }
            })
        if paragraph_count >= 6:
            out.append({
                "updateParagraphStyle": {
                    "objectId": body_id,
                    "textRange": {"type": "FIXED_RANGE", "startIndex": 197, "endIndex": 255},
                    "style": {"indentEnd": {"magnitude": -12, "unit": "PT"}},
                    "fields": "indentEnd",
                }
            })
    return out


if __name__ == "__main__":
    print(json.dumps({"presentationId": PRESENTATION_ID, "requests": requests()}, separators=(",", ":")))
