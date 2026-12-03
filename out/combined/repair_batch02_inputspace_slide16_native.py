#!/usr/bin/env python3
"""Emit native Google Slides repairs for Input Space source slide 16.

The current WIP's portrait photo is stretched and shifted right. The Fall PDF's
embedded 1451×782 image plus its clip path gives the exact crop offsets below.
Apply that crop and the source-aligned frame to the existing native picture.
The final Key Idea text is editable but currently 27 pt; restore its source
36 pt size and give its text box enough height for the source's three lines.
Verify the live slide IDs and revision before applying these requests.
"""
from __future__ import annotations

import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p56"
PHOTO_ID = "p56_i633"
KEY_IDEA_ID = "p56_i637"

EMU_PER_PT = 12700
PHOTO_BOX_WIDTH_PT = 195.546875
PHOTO_BOX_HEIGHT_PT = 267.917969
PHOTO_TOP_PT = 499.8272
PHOTO_IMAGE_WIDTH_EMU = 48000
PHOTO_IMAGE_HEIGHT_EMU = 25875
PHOTO_SCALE_X = -51.7875
PHOTO_SCALE_Y = 131.58956521739134
KEY_IDEA_TOP_PT = 7130520 / EMU_PER_PT
KEY_IDEA_LEFT_EMU = 1033560
KEY_IDEA_SCALE_X = 3.83712
KEY_IDEA_HEIGHT_PT = 142

# Exact values derived from the source PDF's image matrix and clip rectangle.
CROP = {
    "leftOffset": 0.5316151925435213,
    "rightOffset": 0.2560440098261316,
    "topOffset": 0.0003480864104692305,
    "bottomOffset": 0.45996091747020684,
}


def build_requests() -> list[dict[str, object]]:
    image_right_edge_emu = round(PHOTO_BOX_WIDTH_PT * EMU_PER_PT)
    image_translate_x_emu = round(image_right_edge_emu)
    return [
        {
            "updateImageProperties": {
                "objectId": PHOTO_ID,
                "imageProperties": {"cropProperties": CROP},
                "fields": "cropProperties",
            }
        },
        {
            "updatePageElementTransform": {
                "objectId": PHOTO_ID,
                "applyMode": "ABSOLUTE",
                "transform": {
                    "scaleX": PHOTO_SCALE_X,
                    "scaleY": PHOTO_SCALE_Y,
                    "translateX": image_translate_x_emu,
                    "translateY": round(PHOTO_TOP_PT * EMU_PER_PT),
                    "unit": "EMU",
                },
            }
        },
        {
            "updateTextStyle": {
                "objectId": KEY_IDEA_ID,
                "textRange": {"type": "ALL"},
                "style": {"fontSize": {"magnitude": 36, "unit": "PT"}},
                "fields": "fontSize",
            }
        },
        {
            "updatePageElementTransform": {
                "objectId": KEY_IDEA_ID,
                "applyMode": "ABSOLUTE",
                "transform": {
                    "scaleX": KEY_IDEA_SCALE_X,
                    "scaleY": KEY_IDEA_HEIGHT_PT * EMU_PER_PT / 3_000_000,
                    "translateX": KEY_IDEA_LEFT_EMU,
                    "translateY": round(KEY_IDEA_TOP_PT * EMU_PER_PT),
                    "unit": "EMU",
                },
            }
        },
    ]


if __name__ == "__main__":
    print(json.dumps(build_requests(), indent=2, ensure_ascii=False))
