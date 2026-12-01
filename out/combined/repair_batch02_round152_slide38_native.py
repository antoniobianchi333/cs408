#!/usr/bin/env python3
"""Emit native typography and paragraph requests for Batch 2 output 300.

Output 300 is Input Space Fall PDF page 38 / Keynote slide 40 / WIP page 109.
Google imported the title/body as Arial and the Menlo code as Arial. Restore the
source families while preserving the mixed syntax colors and editable bullet.
The source comparison also shows the first-line text needs a smaller hanging
indent. Read the live slide IDs and revision before applying these requests.
"""

from __future__ import annotations

import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p78"
TITLE_ID = "p78_i1437"
CODE_ID = "p78_i1439"
PROMPT_ID = "p78_i1440"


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
        font_request(CODE_ID, "Menlo", 24),
        {
            "updateParagraphStyle": {
                "objectId": PROMPT_ID,
                "textRange": {"type": "ALL"},
                "style": {"indentStart": {"magnitude": 21.25, "unit": "PT"}},
                "fields": "indentStart",
            }
        },
    ]


if __name__ == "__main__":
    print(json.dumps(build_requests(), ensure_ascii=False, separators=(",", ":")))
