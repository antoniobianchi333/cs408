#!/usr/bin/env python3
"""Restore source indentation on Batch 2 output 29 / Test Anatomy slide 8.

The current Google PDF and exact Fall page 7 show that the six indented code
lines begin about one monospace character too far left. The editable code has
three leading spaces; the source PDF uses four. The whole code text also sits
about 2.5 pt to the right of the source, so reduce paragraph start by 2.5 pt.
This keeps the dashed code panel and syntax-colored editable text native.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "BAX0oVmHZCeKYA"
SLIDE_ID = "p9"  # Output 29; Test Anatomy source slide 8.
CODE_OBJECT_ID = "p9_i402"


def build_requests() -> list[dict]:
    requests = [
        {
            "insertText": {
                "objectId": CODE_OBJECT_ID,
                "insertionIndex": index,
                "text": " ",
            }
        }
        for index in (261, 224, 175, 132, 84, 36)
    ]
    requests.append(
        {
            "updateParagraphStyle": {
                "objectId": CODE_OBJECT_ID,
                "textRange": {"type": "ALL"},
                "style": {
                    "indentStart": {"magnitude": -2.5, "unit": "PT"},
                    "lineSpacing": 94.2,
                },
                "fields": "indentStart,lineSpacing",
            }
        }
    )
    return requests


if __name__ == "__main__":
    print(
        json.dumps(
            {
                "presentationId": PRESENTATION_ID,
                "expectedRevision": EXPECTED_REVISION,
                "slideObjectId": SLIDE_ID,
                "outputSlide": 29,
                "sourceSlide": 8,
                "sourcePdf": "slides/f26-pdfs/03-408st-Test-Anatomy.pdf",
                "sourcePdfPage": 7,
                "sourceCodeIndent": 4,
                "requests": build_requests(),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
