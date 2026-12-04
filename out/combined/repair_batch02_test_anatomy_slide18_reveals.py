#!/usr/bin/env python3
"""Align the five editable Test Anatomy slide 18 reveal states to Fall page 17."""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "z5DgTNEYUwyz1Q"
SLIDE_IDS = ["r248o52", "r248o53", "r248o54", "r248o55", "p19"]
BODY_ENDS = [51, 99, 106, 154, 197]
HEADING_INDENT_PT = 21.24
BODY_INDENT_PT = 37.24
DEEP_INDENT_PT = 69.25
BODY_LINE_SPACING = 115.74
BODY_TRANSLATE_Y = 1722325
CODE_FONT = "Source Code Pro"
CODE_CONTINUATION_INDENT_PT = 35.7
CODE_FIRST_INDENT_PT = 17.49


def build_requests() -> list[dict]:
    requests = []
    for slide_id, body_end in zip(SLIDE_IDS, BODY_ENDS):
        body_id = f"{slide_id}_i467"
        code_id = f"{slide_id}_i466"
        requests.extend(
            [
                {
                    "updateParagraphStyle": {
                        "objectId": body_id,
                        "textRange": {"type": "ALL"},
                        "style": {"indentStart": {"magnitude": BODY_INDENT_PT, "unit": "PT"}},
                        "fields": "indentStart",
                    }
                },
                {
                    "updateParagraphStyle": {
                        "objectId": body_id,
                        "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": 51},
                        "style": {"indentStart": {"magnitude": HEADING_INDENT_PT, "unit": "PT"}},
                        "fields": "indentStart",
                    }
                },
                {
                    "updateParagraphStyle": {
                        "objectId": body_id,
                        "textRange": {"type": "ALL"},
                        "style": {"lineSpacing": BODY_LINE_SPACING},
                        "fields": "lineSpacing",
                    }
                },
                {
                    "updatePageElementTransform": {
                        "objectId": body_id,
                        "applyMode": "ABSOLUTE",
                        "transform": {
                            "scaleX": 3.88404,
                            "scaleY": 1.182,
                            "translateX": 676440,
                            "translateY": BODY_TRANSLATE_Y,
                            "unit": "EMU",
                        },
                    }
                },
                {
                    "updateTextStyle": {
                        "objectId": code_id,
                        "textRange": {"type": "ALL"},
                        "style": {
                            "fontFamily": CODE_FONT,
                            "weightedFontFamily": {"fontFamily": CODE_FONT, "weight": 400},
                        },
                        "fields": "fontFamily,weightedFontFamily",
                    }
                },
                {
                    "updateParagraphStyle": {
                        "objectId": code_id,
                        "textRange": {"type": "ALL"},
                        "style": {"indentStart": {"magnitude": CODE_CONTINUATION_INDENT_PT, "unit": "PT"}},
                        "fields": "indentStart",
                    }
                },
                {
                    "updateParagraphStyle": {
                        "objectId": code_id,
                        "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": 25},
                        "style": {"indentStart": {"magnitude": CODE_FIRST_INDENT_PT, "unit": "PT"}},
                        "fields": "indentStart",
                    }
                },
            ]
        )
        if body_end > 106:
            requests.append(
                {
                    "updateParagraphStyle": {
                        "objectId": body_id,
                        "textRange": {"type": "FIXED_RANGE", "startIndex": 106, "endIndex": body_end},
                        "style": {"indentStart": {"magnitude": DEEP_INDENT_PT, "unit": "PT"}},
                        "fields": "indentStart",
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
                "outputSlides": list(range(52, 57)),
                "bodyTextEnds": BODY_ENDS,
                "sourceSlide": 18,
                "sourcePdf": "slides/f26-pdfs/03-408st-Test-Anatomy.pdf",
                "sourcePdfPage": 17,
                "headingIndentPt": HEADING_INDENT_PT,
                "nestedBulletIndentPt": BODY_INDENT_PT,
                "deepBulletIndentPt": DEEP_INDENT_PT,
                "bodyLineSpacingPercent": BODY_LINE_SPACING,
                "bodyTranslateYEmu": BODY_TRANSLATE_Y,
                "codeFontFamily": CODE_FONT,
                "codeContinuationIndentPt": CODE_CONTINUATION_INDENT_PT,
                "codeFirstIndentPt": CODE_FIRST_INDENT_PT,
                "requests": build_requests(),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
