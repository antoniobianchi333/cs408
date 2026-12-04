#!/usr/bin/env python3
"""Round 401: give output 101's second paragraph the source-matched wrap."""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "unPcv5NeJFzvnQ"
REQUEST = {
    "updateParagraphStyle": {
        "objectId": "p38_i589",
        "style": {
            "indentStart": {"magnitude": 36.68, "unit": "PT"},
            "indentEnd": {"magnitude": -70, "unit": "PT"},
        },
        "textRange": {
            "type": "FIXED_RANGE",
            "startIndex": 73,
            "endIndex": 197,
        },
        "fields": "indentStart,indentEnd",
    }
}

if __name__ == "__main__":
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "expectedRevision": EXPECTED_REVISION,
        "doNotReplay": True,
        "requests": [REQUEST],
    }, indent=2))
