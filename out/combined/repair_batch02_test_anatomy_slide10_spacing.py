#!/usr/bin/env python3
"""Refine the final cumulative Test Anatomy slide 10 state against Fall page 9."""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "-GvEdDQl43yNZg"
SLIDE_ID = "p11"  # Output 36; Test Anatomy source slide 10, final state.


def build_requests() -> list[dict]:
    return [
        {
            "updateParagraphStyle": {
                "objectId": "p11_i410",
                "textRange": {"type": "ALL"},
                "style": {"lineSpacing": 94.2},
                "fields": "lineSpacing",
            }
        },
        {
            "updateParagraphStyle": {
                "objectId": "p11_i411",
                "textRange": {"type": "FIXED_RANGE", "startIndex": 85, "endIndex": 246},
                "style": {
                    "indentStart": {"magnitude": 40, "unit": "PT"},
                    "indentFirstLine": {"magnitude": 36, "unit": "PT"},
                },
                "fields": "indentStart,indentFirstLine",
            }
        },
        {
            "updateParagraphStyle": {
                "objectId": "p11_i411",
                "textRange": {"type": "FIXED_RANGE", "startIndex": 246, "endIndex": 281},
                "style": {
                    "indentStart": {"magnitude": 69.49, "unit": "PT"},
                    "indentFirstLine": {"magnitude": 45.78, "unit": "PT"},
                },
                "fields": "indentStart,indentFirstLine",
            }
        },
        {
            "updateTextStyle": {
                "objectId": "p11_i411",
                "textRange": {"type": "FIXED_RANGE", "startIndex": 246, "endIndex": 281},
                "style": {"fontSize": {"magnitude": 31.5, "unit": "PT"}},
                "fields": "fontSize",
            }
        },
        {
            "updateTextStyle": {
                "objectId": "p11_i411",
                "textRange": {"type": "FIXED_RANGE", "startIndex": 85, "endIndex": 246},
                "style": {"fontSize": {"magnitude": 31, "unit": "PT"}},
                "fields": "fontSize",
            }
        },
    ]


if __name__ == "__main__":
    print(
        json.dumps(
            {
                "presentationId": PRESENTATION_ID,
                "expectedRevision": EXPECTED_REVISION,
                "slideObjectId": SLIDE_ID,
                "outputSlide": 36,
                "sourceSlide": 10,
                "sourcePdf": "slides/f26-pdfs/03-408st-Test-Anatomy.pdf",
                "sourcePdfPage": 9,
                "codeLineSpacing": 94.2,
                "longBodyParagraphFontSizePt": 31,
                "longBodyParagraphIndentStartPt": 40,
                "longBodyParagraphFirstLineIndentPt": 36,
                "requests": build_requests(),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
