#!/usr/bin/env python3
"""Align the transparent editable title frame to its native brown panel."""

import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "Ol6xQVvkFivsIg"
TITLE_ID = "p2_i235_title_r310"
PANEL_ID = "p2_i235"
TRANSFORM = {
    "scaleX": 2.66784,
    "scaleY": 0.47784,
    "translateX": 4_935_600,
    "translateY": 8_154_865,
    "unit": "EMU",
}


if __name__ == "__main__":
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "expectedRevisionId": EXPECTED_REVISION,
        "panelId": PANEL_ID,
        "titleId": TITLE_ID,
        "textFrameGeometry": TRANSFORM,
        "knownVisualException": "After font-size restoration, the Google PDF title bbox is about 2% narrower than the exact Fall source; text remains editable and centered.",
        "requests": [{
            "updatePageElementTransform": {
                "objectId": TITLE_ID,
                "applyMode": "ABSOLUTE",
                "transform": TRANSFORM,
            }
        }],
    }, indent=2))
