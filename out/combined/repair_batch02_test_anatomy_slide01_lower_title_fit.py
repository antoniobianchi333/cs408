#!/usr/bin/env python3
"""Tune the editable Test Anatomy lower title to exact PDF text bounds."""

import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "iFisRJOJmESSXA"
TITLE_ID = "p2_i235_title_r310"
TITLE_RANGE = {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": 17}
SOURCE_CAP_SIZE_PT = 97
SOURCE_SMALL_CAP_SIZE_PT = 78
SOURCE_MEASURED_BBOX_PT = {"left": 455.2281, "top": 648.77792, "right": 952.2367, "bottom": 765.17792}
TRANSFORM = {
    "scaleX": 2.72172,
    "scaleY": 0.47784,
    "translateX": 4_854_780,
    "translateY": 8_154_865,
    "unit": "EMU",
}


def build_requests() -> list[dict[str, object]]:
    return [
        {
            "updateTextStyle": {
                "objectId": TITLE_ID,
                "textRange": TITLE_RANGE,
                "style": {"fontSize": {"magnitude": SOURCE_SMALL_CAP_SIZE_PT, "unit": "PT"}},
                "fields": "fontSize",
            }
        },
        *[
            {
                "updateTextStyle": {
                    "objectId": TITLE_ID,
                    "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                    "style": {"fontSize": {"magnitude": SOURCE_CAP_SIZE_PT, "unit": "PT"}},
                    "fields": "fontSize",
                }
            }
            for start, end in ((0, 1), (11, 12), (13, 14))
        ],
        {
            "updatePageElementTransform": {
                "objectId": TITLE_ID,
                "applyMode": "ABSOLUTE",
                "transform": TRANSFORM,
            }
        },
    ]


if __name__ == "__main__":
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "expectedRevisionId": EXPECTED_REVISION,
        "objectId": TITLE_ID,
        "sourceTextBBoxPt": SOURCE_MEASURED_BBOX_PT,
        "sourceCapSizePt": SOURCE_CAP_SIZE_PT,
        "sourceSmallCapsSizePt": SOURCE_SMALL_CAP_SIZE_PT,
        "requests": build_requests(),
    }, indent=2))
