#!/usr/bin/env python3
"""Align the output 110 announcement block with exact Fall PDF page 2.

The title paragraph on p42_i163 begins about 12 pt above the source. The
following first announcement begins about 4 pt above it because its imported
10 pt paragraph space is too large. Move the text box down 12 pt and reduce
that paragraph's spaceAbove to 1 pt; later lines then move about 3 pt down.
"""

import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p42"
TEXT_OBJECT_ID = "p42_i163"
EMU_PER_PT = 12_700


def build_requests() -> list[dict[str, object]]:
    return [
        {
            "updatePageElementTransform": {
                "objectId": TEXT_OBJECT_ID,
                "applyMode": "RELATIVE",
                "transform": {
                    "scaleX": 1,
                    "scaleY": 1,
                    "translateX": 0,
                    "translateY": 12 * EMU_PER_PT,
                    "unit": "EMU",
                },
            }
        },
        {
            "updateParagraphStyle": {
                "objectId": TEXT_OBJECT_ID,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 15, "endIndex": 53},
                "style": {"spaceAbove": {"magnitude": 1, "unit": "PT"}},
                "fields": "spaceAbove",
            }
        },
    ]


if __name__ == "__main__":
    print(json.dumps(build_requests(), indent=2))
