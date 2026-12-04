#!/usr/bin/env python3
"""Finish aligning the tilted code overlay on Batch 2 output 30 / slide 9.

Round 376's first shift reduced the code baseline mismatch from 92.216918 pt to
23.054226 pt. The native transform moves rendered content at 75% of the
translation amount, so this guarded follow-up shifts both editable objects up
by 30.738968 pt while retaining their size, tilt, and relative layout.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "Z2OtXGRN7_-mzQ"
SLIDE_ID = "p10"  # Output 30; Test Anatomy source slide 9.
SHIFT_EMU = 292788.67020  # 30.738968 pt × 9525 EMU/pt.


def build_requests() -> list[dict]:
    elements = [
        ("p10_i405", 14.2107, 14.2107, 2.3271, -2.3271, 5948172.6175, 17798.94),
        ("p10_i406", 2.9632, 0.5702, 0.0934, -0.4852, 6115459.295, 1426523.1525),
    ]
    return [
        {
            "updatePageElementTransform": {
                "objectId": object_id,
                "applyMode": "ABSOLUTE",
                "transform": {
                    "scaleX": scale_x,
                    "scaleY": scale_y,
                    "shearX": shear_x,
                    "shearY": shear_y,
                    "translateX": translate_x,
                    "translateY": translate_y - SHIFT_EMU,
                    "unit": "EMU",
                },
            }
        }
        for object_id, scale_x, scale_y, shear_x, shear_y, translate_x, translate_y in elements
    ]


if __name__ == "__main__":
    print(
        json.dumps(
            {
                "presentationId": PRESENTATION_ID,
                "expectedRevision": EXPECTED_REVISION,
                "slideObjectId": SLIDE_ID,
                "outputSlide": 30,
                "sourceSlide": 9,
                "sourcePdf": "slides/f26-pdfs/03-408st-Test-Anatomy.pdf",
                "sourcePdfPage": 8,
                "verticalShiftPt": 30.738968,
                "requests": build_requests(),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
