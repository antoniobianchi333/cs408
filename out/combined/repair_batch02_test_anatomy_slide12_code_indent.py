#!/usr/bin/env python3
"""Restore the source code font and continuation indent on output 42."""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "qkPyBFnm_AJyhQ"
SLIDE_ID = "p13"  # Test Anatomy source slide 12 / Fall PDF page 11.
CODE_OBJECT_ID = "p13_i424"
CONTINUATION_START_PT = 50.2


def build_requests() -> list[dict]:
    return [
        {
            "updateTextStyle": {
                "objectId": CODE_OBJECT_ID,
                "textRange": {"type": "ALL"},
                "style": {
                    "fontFamily": "Source Code Pro",
                    "weightedFontFamily": {"fontFamily": "Source Code Pro", "weight": 400},
                },
                "fields": "fontFamily,weightedFontFamily",
            }
        },
        {
            "updateParagraphStyle": {
                "objectId": CODE_OBJECT_ID,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 36, "endIndex": 301},
                "style": {"indentStart": {"magnitude": CONTINUATION_START_PT, "unit": "PT"}},
                "fields": "indentStart",
            }
        },
    ]


if __name__ == "__main__":
    print(
        json.dumps(
            {
                "presentationId": PRESENTATION_ID,
                "expectedRevision": EXPECTED_REVISION,
                "outputSlide": 42,
                "sourceSlide": 12,
                "sourcePdf": "slides/f26-pdfs/03-408st-Test-Anatomy.pdf",
                "sourcePdfPage": 11,
                "codeObjectId": CODE_OBJECT_ID,
                "codeFontFamily": "Source Code Pro",
                "continuationIndentStartPt": CONTINUATION_START_PT,
                "requests": build_requests(),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
