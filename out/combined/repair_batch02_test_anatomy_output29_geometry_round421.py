#!/usr/bin/env python3
"""Correct the measured horizontal placement of Batch 2 output 29 code.

The exact Fall PDF page 7 and current Google PDF show the editable code text
starts 2.5 pt to the right. Its line baselines already align, so preserve the
vertical position and shift only native code object p9_i402 left by 2.5 pt.
"""

from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "m4JU0YhtAmpk2g"
OUTPUT_SLIDE = 29
SLIDE_ID = "p9"
CODE_OBJECT_ID = "p9_i402"
EMU_PER_PT = 12_700


def build_requests() -> list[dict]:
    return [
        {
            "updatePageElementTransform": {
                "objectId": CODE_OBJECT_ID,
                "applyMode": "RELATIVE",
                "transform": {
                    "scaleX": 1,
                    "scaleY": 1,
                    "shearX": 0,
                    "shearY": 0,
                    "translateX": -2.5 * EMU_PER_PT,
                    "translateY": 0,
                    "unit": "EMU",
                },
            }
        }
    ]


if __name__ == "__main__":
    print(
        json.dumps(
            {
                "presentationId": PRESENTATION_ID,
                "expectedRevision": EXPECTED_REVISION,
                "slideObjectId": SLIDE_ID,
                "outputSlide": OUTPUT_SLIDE,
                "sourceSlide": 8,
                "sourcePdf": "slides/f26-pdfs/03-408st-Test-Anatomy.pdf",
                "sourcePdfPage": 7,
                "sourceBaselineStatus": "aligned; preserve vertical transform",
                "requests": build_requests(),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
