#!/usr/bin/env python3
"""Restore source typography on Batch 2 outputs 3–7 / Test Anatomy slide 2.

The exact Fall PDF uses Source Sans Pro on the title and all body runs. Google
import substituted Arial, producing visibly wider text despite matching point
sizes. This native repair changes only the font family on the five cumulative
states and reapplies the source-confirmed bold/underline runs in case the family
change normalizes inline styling. It preserves font sizes, text, paragraph
structure, bullets, transforms, and build order. Apply only after a fresh native
read and with the revision guard below; verify the affected Google PDF pages.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "GLFNPIhlQ8pN2A"

# Output 3 through 7: source slide 2, cumulative states 1–5.
STATES = (
    ("r232o3", "r232o3_i239", "r232o3_i240", ((0, 13, True, True),)),
    ("r232o4", "r232o4_i239", "r232o4_i240", ((0, 13, True, True), (15, 18, True, False))),
    ("r232o5", "r232o5_i239", "r232o5_i240", ((0, 13, True, True), (15, 18, True, False), (92, 96, True, False))),
    ("r232o6", "r232o6_i239", "r232o6_i240", ((0, 13, True, True), (15, 18, True, False), (92, 96, True, False))),
    ("p3", "p3_i239", "p3_i240", ((0, 13, True, True), (15, 18, True, False), (92, 96, True, False), (155, 166, True, True))),
)


def build_requests() -> list[dict]:
    requests: list[dict] = []
    for _slide, title_id, body_id, styled_ranges in STATES:
        for object_id in (title_id, body_id):
            requests.append({
                "updateTextStyle": {
                    "objectId": object_id,
                    "textRange": {"type": "ALL"},
                    "style": {"fontFamily": "Source Sans Pro"},
                    "fields": "fontFamily",
                }
            })
        for start, end, bold, underline in styled_ranges:
            requests.append({
                "updateTextStyle": {
                    "objectId": body_id,
                    "textRange": {
                        "type": "FIXED_RANGE",
                        "startIndex": start,
                        "endIndex": end,
                    },
                    "style": {"bold": bold, "underline": underline},
                    "fields": "bold,underline",
                }
            })
    return requests


if __name__ == "__main__":
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "expectedRevision": EXPECTED_REVISION,
        "outputSlides": [3, 4, 5, 6, 7],
        "sourceSlideOrder": 2,
        "sourcePdf": "slides/f26-pdfs/03-408st-Test-Anatomy.pdf",
        "sourcePdfPage": 2,
        "sourceFontFamily": "Source Sans Pro",
        "requests": build_requests(),
    }, ensure_ascii=False, indent=2))
