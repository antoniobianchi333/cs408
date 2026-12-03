#!/usr/bin/env python3
"""Restore source line breaks in Batch 2 output 21's editable quote.

The current Keynote file has 38 slides while the older Fall PDF has 37 and
omits source slide 6. LibreOffice converted the exact current .key file to a
38-page comparison PDF; its page 6 shows the quote on seven lines. The Google
import kept the editable Arial 36 pt text but wrapped it into six lines. This
repair replaces only the quote text with the source line breaks and explicitly
retains its editable Arial 36 pt dark-green style. Apply with a revision guard
after reading the live slide.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "EENXVG5tHbTwhA"
SLIDE_ID = "p7"  # Output 21; Test Anatomy source slide 6.
TEXT_ID = "p7_i394"
TEXT = (
    "“The purpose of\n"
    "abstraction is not to\n"
    "be vague, but to\n"
    "create a new semantic\n"
    "level in which one can\n"
    "be absolutely\n"
    "precise.”"
)


def build_requests() -> list[dict]:
    return [
        {"deleteText": {"objectId": TEXT_ID, "textRange": {"type": "ALL"}}},
        {"insertText": {"objectId": TEXT_ID, "insertionIndex": 0, "text": TEXT}},
        {
            "updateTextStyle": {
                "objectId": TEXT_ID,
                "textRange": {"type": "ALL"},
                "style": {
                    "fontFamily": "Arial",
                    "weightedFontFamily": {"fontFamily": "Arial", "weight": 400},
                    "fontSize": {"magnitude": 36, "unit": "PT"},
                    "foregroundColor": {
                        "opaqueColor": {
                            "rgbColor": {"red": 0, "green": 0.27450982, "blue": 0.15294118}
                        }
                    },
                    "bold": False,
                    "italic": False,
                },
                "fields": "fontFamily,weightedFontFamily,fontSize,foregroundColor,bold,italic",
            }
        },
    ]


if __name__ == "__main__":
    print(
        json.dumps(
            {
                "presentationId": PRESENTATION_ID,
                "slideObjectId": SLIDE_ID,
                "expectedRevision": EXPECTED_REVISION,
                "outputSlide": 21,
                "sourceSlideOrder": 6,
                "sourcePdfPage": 6,
                "sourcePdfSHA256": "197a262253a5bcf82bf8784939e0a1b6599579f3fde047c981968f8c1937a75c",
                "objectId": TEXT_ID,
                "text": TEXT,
                "fontFamily": "Arial",
                "fontSizePt": 36,
                "requests": build_requests(),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
