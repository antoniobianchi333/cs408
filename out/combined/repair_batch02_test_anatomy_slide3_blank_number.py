#!/usr/bin/env python3
"""Restore the source's numbered blank line on Batch 2 output 8.

The editable code paragraph is intentionally blank between source lines 4 and
6. Its imported numbered-list metadata is missing, so the following source
line is numbered 5 instead of 6 and the sequence ends at 11. Rebuild the
numbering across the entire code box, make the blank paragraph's zero-width
marker render, and restore its neighboring paragraph indent/line spacing.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "r239o8"
TEXT_OBJECT_ID = "r239o8_i244"
EXPECTED_REVISION = "SG3G_fuIpiEUOg"
PARAGRAPH_ENDS = (16, 86, 116, 150, 153, 199, 243, 292, 356, 377, 423, 464)


def build_requests() -> list[dict[str, object]]:
    requests: list[dict[str, object]] = [{"createParagraphBullets": {
        "objectId": TEXT_OBJECT_ID,
        "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": 463},
        "bulletPreset": "NUMBERED_DIGIT_ALPHA_ROMAN",
    }}]
    requests.extend([
        {"insertText": {
            "objectId": TEXT_OBJECT_ID,
            "insertionIndex": 151,
            "text": "\u200b",
        }},
        {"updateParagraphStyle": {
            "objectId": TEXT_OBJECT_ID,
            "textRange": {"type": "FIXED_RANGE", "startIndex": 150, "endIndex": 153},
            "style": {
                "lineSpacing": 250,
                "indentStart": {"magnitude": 19.389, "unit": "PT"},
                "indentFirstLine": {"magnitude": 4.05, "unit": "PT"},
            },
            "fields": "lineSpacing,indentStart,indentFirstLine",
        }},
    ])
    requests.append({"updateTextStyle": {
        "objectId": "r239o8_i242",
        "textRange": {"type": "ALL"},
        "style": {
            "fontFamily": "Source Sans Pro",
            "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400},
        },
        "fields": "fontFamily,weightedFontFamily",
    }})
    start = 0
    for end in PARAGRAPH_ENDS:
        if (start, end) != (150, 153):
            requests.append({"updateTextStyle": {
                "objectId": TEXT_OBJECT_ID,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end - 1},
                "style": {
                    "fontFamily": "Source Code Pro",
                    "weightedFontFamily": {"fontFamily": "Source Code Pro", "weight": 400},
                },
                "fields": "fontFamily,weightedFontFamily",
            }})
        start = end
    # Apply this after styling the other numbered paragraphs. The Slides API
    # syncs complete-paragraph text styles to shared list glyph styles.
    requests.append({"updateTextStyle": {
        "objectId": TEXT_OBJECT_ID,
        "textRange": {"type": "FIXED_RANGE", "startIndex": 150, "endIndex": 153},
        "style": {
            "fontFamily": "Noto Sans Symbols",
            "fontSize": {"magnitude": 8.1, "unit": "PT"},
            "foregroundColor": {"opaqueColor": {"rgbColor": {"red": 0, "green": 0, "blue": 0}}},
            "bold": False,
            "italic": False,
        },
        "fields": "fontFamily,fontSize,foregroundColor,bold,italic",
    }})
    # The Keynote code uses four leading spaces per indentation level. The
    # imported text has three; add one on each indented line, in reverse index
    # order so the original insertion offsets remain valid.
    for insertion in reversed((16, 86, 116, 152, 198, 242, 291, 355, 376, 422)):
        requests.append({"insertText": {
            "objectId": TEXT_OBJECT_ID,
            "insertionIndex": insertion,
            "text": " ",
        }})
    return requests


if __name__ == "__main__":
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "slideId": SLIDE_ID,
        "expectedRevision": EXPECTED_REVISION,
        "output": 8,
        "requests": build_requests(),
    }, indent=2))
