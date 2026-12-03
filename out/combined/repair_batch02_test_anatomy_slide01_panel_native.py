#!/usr/bin/env python3
"""Emit the revision-guarded native repair for Batch 2 output 2.

The current editable headline text box is also the translucent brown panel.
Its imported height is 350.39 pt, while the exact Fall PDF page 1 panel is
182 pt high at the same x/y position and width. Reduce only the transform's
vertical scale; retain the native editable text, image, color, alpha, and
position. Apply only to the expected live revision, export, and compare again.
"""
from __future__ import annotations

import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "H2Ce-u2B9Z-R4A"
SLIDE_ID = "p2"
PANEL_TEXT_ID = "p2_i238"
PANEL_TARGET_HEIGHT_PT = 182.0
PANEL_ELEMENT_HEIGHT_EMU = 3_000_000
EMU_PER_PDF_POINT = 12_700
CURRENT_TRANSFORM = {
    "scaleX": 2.16744,
    "scaleY": 1.48332,
    "translateX": 5_951_520,
    "translateY": 909_720,
    "unit": "EMU",
}


def build_requests() -> list[dict[str, object]]:
    transform = dict(CURRENT_TRANSFORM)
    transform["scaleY"] = (
        PANEL_TARGET_HEIGHT_PT * EMU_PER_PDF_POINT / PANEL_ELEMENT_HEIGHT_EMU
    )
    return [{
        "updatePageElementTransform": {
            "objectId": PANEL_TEXT_ID,
            "applyMode": "ABSOLUTE",
            "transform": transform,
        }
    }]


if __name__ == "__main__":
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "expectedRevisionId": EXPECTED_REVISION,
        "slideId": SLIDE_ID,
        "sourcePanelHeightPt": PANEL_TARGET_HEIGHT_PT,
        "requests": build_requests(),
    }, indent=2))
