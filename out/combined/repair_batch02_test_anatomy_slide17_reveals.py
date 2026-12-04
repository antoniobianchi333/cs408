#!/usr/bin/env python3
"""Align the five editable Test Anatomy slide 17 reveal states to Fall page 16."""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "cVyUw-O-jH7tdQ"
SLIDE_IDS = ["r247o47", "r247o48", "r247o49", "r247o50", "p18"]
HEADING_INDENT_PT = 21.24
BODY_INDENT_PT = 37.24
BODY_LINE_SPACING = 113.2
BODY_TRANSLATE_Y = 5080045
CODE_FONT = "Source Code Pro"


def build_requests() -> list[dict]:
    requests = []
    for slide_id in SLIDE_IDS:
        body_id = f"{slide_id}_i460"
        code_id = f"{slide_id}_i461"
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
                        "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": 59},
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
                            "scaleY": 1.23216,
                            "translateX": 783360,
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
            ]
        )
    return requests


if __name__ == "__main__":
    print(
        json.dumps(
            {
                "presentationId": PRESENTATION_ID,
                "expectedRevision": EXPECTED_REVISION,
                "outputSlides": list(range(47, 52)),
                "sourceSlide": 17,
                "sourcePdf": "slides/f26-pdfs/03-408st-Test-Anatomy.pdf",
                "sourcePdfPage": 16,
                "headingIndentPt": HEADING_INDENT_PT,
                "nestedBulletIndentPt": BODY_INDENT_PT,
                "bodyLineSpacingPercent": BODY_LINE_SPACING,
                "bodyTranslateYEmu": BODY_TRANSLATE_Y,
                "codeFontFamily": CODE_FONT,
                "requests": build_requests(),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
