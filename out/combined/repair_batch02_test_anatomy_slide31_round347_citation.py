#!/usr/bin/env python3
"""Round 347 citation fit/placement repair for Batch 2 output 91.

The editable citation's text is already correct. Widen and lower its text box,
and match the source's two-line line spacing. This does not touch the callout's
retained wording/strikethrough or the slide body.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p32"
CITATION_ID = "p32_i552"
EXPECTED_REVISION = "zQT8aaScC-EFEw"

requests = [
    {"updatePageElementTransform": {
        "objectId": CITATION_ID,
        "applyMode": "ABSOLUTE",
        "transform": {"scaleX": 4.05, "scaleY": 0.26,
                      "translateX": 370000, "translateY": 8880000,
                      "unit": "EMU"},
    }},
    {"updateParagraphStyle": {
        "objectId": CITATION_ID,
        "textRange": {"type": "ALL"},
        "style": {"lineSpacing": 116},
        "fields": "lineSpacing",
    }},
]

if __name__ == "__main__":
    print(json.dumps({"presentationId": PRESENTATION_ID,
                      "slideObjectId": SLIDE_ID,
                      "expectedRevision": EXPECTED_REVISION,
                      "doNotReplay": True,
                      "requests": requests}, indent=2))
