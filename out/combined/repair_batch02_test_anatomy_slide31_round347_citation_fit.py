#!/usr/bin/env python3
"""Round 347 final citation line-break adjustment for output 91.

After the initial width correction, Google fit ``of the`` at the end of line
one. This revision makes the source's two-line break after ``Proceedings``.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p32"
CITATION_ID = "p32_i552"
EXPECTED_REVISION = "H__hIMTMCA66hA"

requests = [{
    "updatePageElementTransform": {
        "objectId": CITATION_ID,
        "applyMode": "ABSOLUTE",
        "transform": {"scaleX": 3.90, "scaleY": 0.26,
                      "translateX": 370000, "translateY": 8880000,
                      "unit": "EMU"},
    },
}]

if __name__ == "__main__":
    print(json.dumps({"presentationId": PRESENTATION_ID,
                      "slideObjectId": SLIDE_ID,
                      "expectedRevision": EXPECTED_REVISION,
                      "doNotReplay": True,
                      "requests": requests}, indent=2))
