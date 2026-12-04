#!/usr/bin/env python3
"""R333 native repair for Batch 2 Test Anatomy outputs 29–30.

Output 29 had correct editable text and geometry, but Google exported the
requested Menlo code as Times New Roman. Source Code Pro is verified in the
Google PDF and preserves the monospaced code layout. Output 30's code overlay
and its separate translucent panel were horizontal after import. Rotate both
by -9.3 degrees around their existing centers, preserving their size and
relative center positions.

This file builds a revision-guarded Slides batchUpdate. It records the exact
R333 repair; do not replay against an already repaired deck.
"""
from __future__ import annotations

import json
import math

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "NKrW_THKUL1Zjg"
RESULT_REVISION = "5uNjOQAx-VhrCg"
ANGLE_DEGREES = -9.3


def rotated_transform(
    scale_x: float,
    scale_y: float,
    translate_x: float,
    translate_y: float,
    width: float,
    height: float,
) -> dict:
    """Rotate an anisotropically scaled object around its current center."""
    angle = math.radians(ANGLE_DEGREES)
    cosine, sine = math.cos(angle), math.sin(angle)
    a = scale_x * cosine
    b = -scale_y * sine
    c = scale_x * sine
    d = scale_y * cosine
    center_x = translate_x + scale_x * width / 2
    center_y = translate_y + scale_y * height / 2
    return {
        "scaleX": a,
        "scaleY": d,
        "shearX": b,
        "shearY": c,
        "translateX": center_x - (a * width + b * height) / 2,
        "translateY": center_y - (c * width + d * height) / 2,
        "unit": "EMU",
    }


def build_requests() -> list[dict]:
    return [
        {
            "updateTextStyle": {
                "objectId": "p9_i402",
                "textRange": {"type": "ALL"},
                "style": {
                    "fontFamily": "Source Code Pro",
                    "weightedFontFamily": {
                        "fontFamily": "Source Code Pro",
                        "weight": 400,
                    },
                },
                "fields": "fontFamily,weightedFontFamily",
            }
        },
        {
            "updatePageElementTransform": {
                "objectId": "p10_i405",
                "applyMode": "ABSOLUTE",
                "transform": rotated_transform(
                    14.4, 14.4, 6196320, 143280, 625575, 264150
                ),
            }
        },
        {
            "updatePageElementTransform": {
                "objectId": "p10_i406",
                "applyMode": "ABSOLUTE",
                "transform": rotated_transform(
                    3.00264, 0.5778, 6196320, 1565640, 3000000, 3000000
                ),
            }
        },
    ]


if __name__ == "__main__":
    print(
        json.dumps(
            {
                "presentationId": PRESENTATION_ID,
                "expectedRevision": EXPECTED_REVISION,
                "resultRevision": RESULT_REVISION,
                "outputSlides": [29, 30],
                "requests": build_requests(),
            },
            indent=2,
        )
    )
