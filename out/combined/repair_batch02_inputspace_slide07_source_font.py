#!/usr/bin/env python3
"""Emit revision-guarded native font repairs for Input Space source slide 7.

The initial import of the first cumulative state and the leading phrase in the
completed state retained Arial, although the source and repaired build pilot
use Source Sans Pro for all prose. Apply this only after verifying the current
slide and text object IDs. It leaves the orange "Saturday" run and Source Code
Pro code untouched.
"""
from __future__ import annotations
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_PROSE_PREFIX_UTF16_END = 36


def build_requests() -> list[dict]:
    return [
        {
            "updateTextStyle": {
                "objectId": object_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 0,
                    "endIndex": SOURCE_PROSE_PREFIX_UTF16_END,
                },
                "style": {
                    "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400},
                    "fontSize": {"magnitude": 36, "unit": "PT"},
                },
                "fields": "weightedFontFamily,fontSize",
            }
        }
        for object_id in ("p47_i423", "r172o166_i423")
    ]


if __name__ == "__main__":
    print(json.dumps(build_requests(), indent=2, ensure_ascii=False))
