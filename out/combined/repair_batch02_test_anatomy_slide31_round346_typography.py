#!/usr/bin/env python3
"""Round 346 body/title typography repair for Batch 2 output 91.

Preserves the Round 262 source wording, strikethrough, callout and citation.
Only adjusts editable title/body font metrics, paragraph indents and placement.
The generated request is revision-guarded and must not be replayed.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p32"
TITLE_ID = "p32_i544"
BODY_ID = "p32_i547"
EXPECTED_REVISION = "LdVGIol4eS1GeQ"


def requests() -> list[dict]:
    paragraphs = (
        (0, 75, 21.28, 19.0),
        (75, 131, 37.28, 39.0),
        (131, 184, 37.28, 39.0),
        (184, 205, 69.25, 67.0),
        (205, 245, 37.28, 39.0),
        (245, 277, 37.28, 39.0),
        (277, 297, 37.28, 39.0),
    )
    bold = ((75, 93), (131, 146), (205, 214), (245, 276), (277, 296))
    return [
        {"updateTextStyle": {
            "objectId": TITLE_ID,
            "textRange": {"type": "ALL"},
            "style": {"weightedFontFamily": {"fontFamily": "Source Sans Pro"}},
            "fields": "weightedFontFamily",
        }},
        {"updateTextStyle": {
            "objectId": BODY_ID,
            "textRange": {"type": "ALL"},
            "style": {"weightedFontFamily": {"fontFamily": "Source Sans Pro"}},
            "fields": "weightedFontFamily",
        }},
        *[{
            "updateTextStyle": {
                "objectId": BODY_ID,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                              "endIndex": end},
                "style": {"bold": True, "weightedFontFamily": {
                    "fontFamily": "Source Sans Pro", "weight": 700}},
                "fields": "bold,weightedFontFamily",
            }
        } for start, end in bold],
        *[{
            "updateParagraphStyle": {
                "objectId": BODY_ID,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                              "endIndex": end},
                "style": {
                    "indentStart": {"magnitude": indent, "unit": "PT"},
                    "indentFirstLine": {"magnitude": first, "unit": "PT"},
                    "lineSpacing": 104.1667,
                },
                "fields": "indentStart,indentFirstLine,lineSpacing",
            }
        } for start, end, indent, first in paragraphs],
        {"updatePageElementTransform": {
            "objectId": TITLE_ID, "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 3.7, "scaleY": 0.7196,
                          "translateX": 952560, "translateY": 161768,
                          "unit": "EMU"},
        }},
        {"updatePageElementTransform": {
            "objectId": BODY_ID, "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 3.88404, "scaleY": 2.53236,
                          "translateX": 676440, "translateY": 1744230,
                          "unit": "EMU"},
        }},
    ]


if __name__ == "__main__":
    print(json.dumps({"presentationId": PRESENTATION_ID,
                      "expectedRevision": EXPECTED_REVISION,
                      "slideObjectId": SLIDE_ID,
                      "doNotReplay": True,
                      "requests": requests()}, indent=2))
