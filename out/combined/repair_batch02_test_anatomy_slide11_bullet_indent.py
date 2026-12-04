#!/usr/bin/env python3
"""Align the editable Test Anatomy source slide 11 body to Fall PDF page 10."""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "7i9yOGEWTL4lJg"
SLIDES = ["r244o37", "r244o38", "r244o39", "r244o40", "p12"]
TEXT_OBJECTS = [f"{slide_id}_i417" for slide_id in SLIDES]
HEADING_START_PT = 21.24  # Moves heading left by the measured 15.44 pt.
BODY_START_PT = 37.24  # Moves nested bullets left by the measured 19.34 pt.
BODY_LINE_SPACING = 104.2
BODY_TRANSLATE_Y = 5080045  # Fine correction for the measured 1.72 pt residual.


def build_requests() -> list[dict]:
    requests = []
    for object_id in TEXT_OBJECTS:
        p12 = object_id == "p12_i417"
        requests.extend(
            [
                {
                    "updateParagraphStyle": {
                        "objectId": object_id,
                        "textRange": {"type": "ALL"},
                        "style": {"indentStart": {"magnitude": BODY_START_PT, "unit": "PT"}},
                        "fields": "indentStart",
                    }
                },
                {
                    "updateParagraphStyle": {
                        "objectId": object_id,
                        "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": 24},
                        "style": {"indentStart": {"magnitude": HEADING_START_PT, "unit": "PT"}},
                        "fields": "indentStart",
                    }
                },
                {
                    "updateParagraphStyle": {
                        "objectId": object_id,
                        "textRange": {"type": "ALL"},
                        "style": {"lineSpacing": BODY_LINE_SPACING},
                        "fields": "lineSpacing",
                    }
                },
                {
                    "updatePageElementTransform": {
                        "objectId": object_id,
                        "applyMode": "ABSOLUTE",
                        "transform": {
                            "scaleX": 3.88404,
                            "scaleY": 1.23216 if p12 else 1.2322,
                            "translateX": 783360,
                            "translateY": BODY_TRANSLATE_Y,
                            "unit": "EMU",
                        },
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
                "outputSlides": list(range(37, 42)),
                "sourceSlide": 11,
                "sourcePdf": "slides/f26-pdfs/03-408st-Test-Anatomy.pdf",
                "sourcePdfPage": 10,
                "headingIndentStartPt": HEADING_START_PT,
                "nestedBulletIndentStartPt": BODY_START_PT,
                "bodyLineSpacingPercent": BODY_LINE_SPACING,
                "bodyTranslateYEmu": BODY_TRANSLATE_Y,
                "requests": build_requests(),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
