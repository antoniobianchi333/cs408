#!/usr/bin/env python3
"""Align the first code line on output 42 without moving its line number."""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "7IL8pB6kuSp4xA"
SLIDE_ID = "p13"
CODE_OBJECT_ID = "p13_i424"
FIRST_LINE_START_PT = 29.45


def build_requests() -> list[dict]:
    return [
        {
            "updateParagraphStyle": {
                "objectId": CODE_OBJECT_ID,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": 36},
                "style": {"indentStart": {"magnitude": FIRST_LINE_START_PT, "unit": "PT"}},
                "fields": "indentStart",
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
                "firstParagraphIndentStartPt": FIRST_LINE_START_PT,
                "requests": build_requests(),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
