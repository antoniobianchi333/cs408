#!/usr/bin/env python3
"""Round 347 exact citation line-break and number alignment for output 91."""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p32"
CITATION_ID = "p32_i552"
NUMBER_ID = "r261_p32_reference_number"
EXPECTED_REVISION = "lW3Yo6q_-GVAtA"

requests = [
    {"updatePageElementTransform": {
        "objectId": CITATION_ID,
        "applyMode": "ABSOLUTE",
        "transform": {"scaleX": 3.72, "scaleY": 0.26,
                      "translateX": 370000, "translateY": 8880000,
                      "unit": "EMU"},
    }},
    {"updatePageElementTransform": {
        "objectId": NUMBER_ID,
        "applyMode": "ABSOLUTE",
        "transform": {"scaleX": 0.15, "scaleY": 0.12,
                      "translateX": 355600, "translateY": 8831200,
                      "unit": "EMU"},
    }},
]

if __name__ == "__main__":
    print(json.dumps({"presentationId": PRESENTATION_ID,
                      "slideObjectId": SLIDE_ID,
                      "expectedRevision": EXPECTED_REVISION,
                      "doNotReplay": True,
                      "requests": requests}, indent=2))
