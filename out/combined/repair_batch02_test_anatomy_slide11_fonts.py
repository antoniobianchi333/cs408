#!/usr/bin/env python3
"""R342 font-family repair for Batch 2 Test Anatomy outputs 37–41.

Google import had substituted Arial for Source Sans Pro on the title/body and
Arial for Menlo on the code. Source Code Pro is the verified Google-export
monospaced replacement for Menlo. Apply only to the editable title, code, and
body objects; this preserves text, emphasis, geometry, and paragraph styles.

This file builds a revision-guarded Slides batchUpdate. It records the R342
repair; do not replay against an already repaired deck.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "MptFiGWgiGsHbQ"
RESULT_REVISION = "NNErz4ev_xrAwg"
SLIDES = ("r244o37", "r244o38", "r244o39", "r244o40", "p12")
ELEMENT_FONTS = ((413, "Source Sans Pro"), (416, "Source Code Pro"), (417, "Source Sans Pro"))


def build_requests() -> list[dict]:
    return [
        {
            "updateTextStyle": {
                "objectId": f"{slide}_i{element}",
                "textRange": {"type": "ALL"},
                "style": {"fontFamily": family},
                "fields": "fontFamily",
            }
        }
        for slide in SLIDES
        for element, family in ELEMENT_FONTS
    ]


if __name__ == "__main__":
    print(
        json.dumps(
            {
                "presentationId": PRESENTATION_ID,
                "expectedRevision": EXPECTED_REVISION,
                "resultRevision": RESULT_REVISION,
                "outputSlides": list(range(37, 42)),
                "requests": build_requests(),
            },
            indent=2,
        )
    )
