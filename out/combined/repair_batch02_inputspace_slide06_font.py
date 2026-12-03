#!/usr/bin/env python3
"""Restore the exact source font on Batch 2 output 164 / native p46.

The complete question paragraph wraps one line too early after PPTX import.
The exact Fall page uses Source Sans Pro; the native Google object imported
Arial and its list text sits about 20–22 pt too far right. Changing font family
in Slides can reset bold runs, so this request restores source-confirmed bold
ranges after applying Source Sans Pro, then adjusts only each paragraph's
indentStart. The bullet-marker positions remain unchanged.

Inspect the current WIP revision and slide p46 before applying the emitted
revision-guarded Slides request. Verify the result in a fresh Google PDF.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p46"
TEXT_OBJECT_ID = "p46_i415"
TEXT_END_INDEX = 162
TITLE_OBJECT_ID = "p46_i414"
TITLE_END_INDEX = 10
PARAGRAPHS = (
    (0, 12, 19.53),
    (12, 29, 57.53),
    (29, 56, 57.53),
    (56, 64, 57.53),
    (64, 71, 19.53),
    (71, 162, 57.53),
)


def build() -> list[dict]:
    requests = [{
        "updateTextStyle": {
            "objectId": TITLE_OBJECT_ID,
            "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": TITLE_END_INDEX},
            "style": {"fontFamily": "Source Sans Pro"},
            "fields": "fontFamily",
        }
    }, {
        "updateTextStyle": {
            "objectId": TEXT_OBJECT_ID,
            "textRange": {
                "type": "FIXED_RANGE",
                "startIndex": 0,
                "endIndex": TEXT_END_INDEX,
            },
            "style": {"fontFamily": "Source Sans Pro"},
            "fields": "fontFamily",
        }
    }]
    for start, end in ((0, 11), (64, 70), (90, 100), (108, 160)):
        requests.append({
            "updateTextStyle": {
                "objectId": TEXT_OBJECT_ID,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                "style": {"bold": True},
                "fields": "bold",
            }
        })
    for start, end, indent in PARAGRAPHS:
        requests.append({
            "updateParagraphStyle": {
                "objectId": TEXT_OBJECT_ID,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                "style": {"indentStart": {"magnitude": indent, "unit": "PT"}},
                "fields": "indentStart",
            }
        })
    return requests


if __name__ == "__main__":
    print(json.dumps(build(), separators=(",", ":")))
