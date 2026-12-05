#!/usr/bin/env python3
"""Reduce output 107 text-frame baseline residuals after the R419 repair."""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "d-_c_MIxru_zNg"
SLIDE_ID = "p39"
EMU_PER_PT = 12700
TITLE_ID = "p39_i592"
BODY_ID = "p39_i593"
TITLE_SHIFT_UP_PT = 7.44
BODY_SHIFT_UP_PT = 5.75


def transform_request(object_id: str, shift_up_pt: float) -> dict:
    return {
        "updatePageElementTransform": {
            "objectId": object_id,
            "applyMode": "RELATIVE",
            "transform": {
                "scaleX": 1,
                "scaleY": 1,
                "translateX": 0,
                "translateY": -shift_up_pt * EMU_PER_PT,
                "unit": "EMU",
            },
        }
    }


def build_requests() -> list[dict]:
    return [transform_request(TITLE_ID, TITLE_SHIFT_UP_PT), transform_request(BODY_ID, BODY_SHIFT_UP_PT)]


if __name__ == "__main__":
    print(
        json.dumps(
            {
                "presentationId": PRESENTATION_ID,
                "expectedRevision": EXPECTED_REVISION,
                "outputSlide": 107,
                "sourceSlide": 38,
                "sourcePdf": "slides/f26-pdfs/03-408st-Test-Anatomy.pdf",
                "sourcePdfPage": 37,
                "slideObjectId": SLIDE_ID,
                "titleObjectId": TITLE_ID,
                "bodyObjectId": BODY_ID,
                "titleShiftUpPt": TITLE_SHIFT_UP_PT,
                "bodyShiftUpPt": BODY_SHIFT_UP_PT,
                "requests": build_requests(),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
