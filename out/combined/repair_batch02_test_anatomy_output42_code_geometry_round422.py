#!/usr/bin/env python3
"""Align output 42's editable code continuation geometry with Fall page 11."""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "lFmVx1SnDlRs4A"
SLIDE_ID = "p13"
CODE_OBJECT_ID = "p13_i424"
CONTINUATION_START_PT = 43.47
LINE_SPACING_PERCENT = 94.2


def build_requests() -> list[dict]:
    return [
        {
            "updateParagraphStyle": {
                "objectId": CODE_OBJECT_ID,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 36, "endIndex": 301},
                "style": {
                    "indentStart": {"magnitude": CONTINUATION_START_PT, "unit": "PT"},
                    "lineSpacing": LINE_SPACING_PERCENT,
                },
                "fields": "indentStart,lineSpacing",
            }
        }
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
                "slideObjectId": SLIDE_ID,
                "codeObjectId": CODE_OBJECT_ID,
                "continuationIndentStartPt": CONTINUATION_START_PT,
                "lineSpacingPercent": LINE_SPACING_PERCENT,
                "requests": build_requests(),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
