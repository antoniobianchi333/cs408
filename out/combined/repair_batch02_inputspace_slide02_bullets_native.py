#!/usr/bin/env python3
"""Emit native text-style requests for Batch 2 output 110.

Google import rendered the four editable paragraph bullets much smaller than
the exact Fall PDF. Google Slides updates a bullet glyph when an UpdateTextStyle
range contains the complete paragraph, including its newline. These requests
reapply each paragraph's existing font size over the complete paragraph so the
bullet inherits the source-sized text style while preserving its wording,
font size, and inline bold/underline runs.

Read the WIP revision before applying this request. Export the updated Google
PDF and compare WIP output 110 with exact Fall PDF page 2 before marking the
review row as passed.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p42"
BODY_ID = "p42_i163"
PARAGRAPHS = ((0, 15, 41), (15, 53, 37), (53, 92, 37), (92, 131, 37))


def repair_requests() -> list[dict]:
    return [{
        "updateTextStyle": {
            "objectId": BODY_ID,
            "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                          "endIndex": end},
            "style": {"fontSize": {"magnitude": size, "unit": "PT"}},
            "fields": "fontSize",
        }
    } for start, end, size in PARAGRAPHS]


if __name__ == "__main__":
    print(json.dumps({"presentationId": PRESENTATION_ID,
                      "slideObjectId": SLIDE_ID,
                      "requests": repair_requests()}, separators=(",", ":")))
