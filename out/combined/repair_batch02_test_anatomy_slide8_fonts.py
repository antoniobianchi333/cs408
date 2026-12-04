#!/usr/bin/env python3
"""Restore source font families on Batch 2 output 29 / Test Anatomy slide 8.

The exact Fall PDF embeds Source Sans Pro for the 60 pt title and Menlo for
the code. Google import substituted Arial, changing title width and code
character/indent metrics. This revision-guarded native repair changes only
the two editable text families; it does not change size, text, line spacing,
geometry, or object order. Inspect a fresh Google PDF after applying it.

This generator records the original Round 330 repair. Its expected revision
is intentionally the pre-edit revision; do not rerun its requests against an
already repaired deck.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "_qhcffK7uHR5gw"
SLIDE_ID = "p9"  # Output 29; Test Anatomy source slide 8.


def build_requests() -> list[dict]:
    return [
        {
            "updateTextStyle": {
                "objectId": "p9_i399",
                "textRange": {"type": "ALL"},
                "style": {
                    "fontFamily": "Source Sans Pro",
                    "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400},
                },
                "fields": "fontFamily,weightedFontFamily",
            }
        },
        {
            "updateTextStyle": {
                "objectId": "p9_i402",
                "textRange": {"type": "ALL"},
                "style": {
                    "fontFamily": "Menlo",
                    "weightedFontFamily": {"fontFamily": "Menlo", "weight": 400},
                },
                "fields": "fontFamily,weightedFontFamily",
            }
        },
    ]


if __name__ == "__main__":
    print(
        json.dumps(
            {
                "presentationId": PRESENTATION_ID,
                "slideObjectId": SLIDE_ID,
                "expectedRevision": EXPECTED_REVISION,
                "outputSlide": 29,
                "sourceSlideOrder": 8,
                "sourcePdf": "slides/f26-pdfs/03-408st-Test-Anatomy.pdf",
                "sourcePdfPage": 7,
                "sourceTitleFont": "Source Sans Pro 60 pt",
                "sourceCodeFont": "Menlo",
                "requests": build_requests(),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
