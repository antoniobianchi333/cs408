#!/usr/bin/env python3
"""Round 398: widen output 101's editable body frame to match Fall wraps."""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "8-zvzIT_Li97Ig"
REQUEST = {
    "updatePageElementTransform": {
        "objectId": "p37_i582",
        "applyMode": "ABSOLUTE",
        "transform": {
            "scaleX": 3.94,
            "scaleY": 2.5324,
            "translateX": 622300,
            "translateY": 1833880,
            "unit": "EMU",
        },
    }
}

if __name__ == "__main__":
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "expectedRevision": EXPECTED_REVISION,
        "doNotReplay": True,
        "requests": [REQUEST],
    }, indent=2))
