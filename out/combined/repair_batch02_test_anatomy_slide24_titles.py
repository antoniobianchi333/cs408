#!/usr/bin/env python3
"""Fit the two editable output-68 headline text boxes to source line widths."""
from __future__ import annotations
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p25"
EXPECTED_REVISION = "DePaoOnDE-5YdQ"
EMU_PER_PT = 12700
BASE_SIZE_EMU = 3000000


def transform(object_id: str, x: float, y: float, w: float, h: float) -> dict:
    return {"updatePageElementTransform": {
        "objectId": object_id, "applyMode": "ABSOLUTE",
        "transform": {
            "scaleX": w * EMU_PER_PT / BASE_SIZE_EMU,
            "scaleY": h * EMU_PER_PT / BASE_SIZE_EMU,
            "translateX": x * EMU_PER_PT,
            "translateY": y * EMU_PER_PT,
            "unit": "EMU",
        },
    }}


def style(object_id: str, size: float, weight: int = 400) -> dict:
    return {"updateTextStyle": {
        "objectId": object_id, "textRange": {"type": "ALL"},
        "style": {
            "fontFamily": "Source Sans Pro",
            "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": weight},
            "fontSize": {"magnitude": size, "unit": "PT"},
            "bold": weight >= 700,
        },
        "fields": "fontFamily,weightedFontFamily,fontSize,bold",
    }}


def build_requests() -> list[dict]:
    return [
        # The output title's prior 52 pt size wrapped after “and”. This fit
        # retains the source left edge and underline alignment.
        transform("r254_s24_head", 19.45, 16.75, 410, 59),
        style("r254_s24_head", 50, 700),
        # Keep the mixed black/blue suffix editable and on a single line.
        transform("p25_i501", 449.27, 22.76, 450, 110),
        style("p25_i501", 59, 400),
    ]


if __name__ == "__main__":
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "slideObjectId": SLIDE_ID,
        "expectedRevision": EXPECTED_REVISION,
        "outputSlide": 68,
        "sourceSlideOrder": 24,
        "sourcePdfPage": 23,
        "requests": build_requests(),
    }, ensure_ascii=False))
