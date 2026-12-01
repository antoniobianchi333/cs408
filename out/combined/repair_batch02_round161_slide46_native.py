#!/usr/bin/env python3
"""Emit the Round 161 native font-family repair for Batch 2 output 320.

The imported PWC-in-Theory slide keeps its body, title, citation, and data table
editable, but Google substituted Arial for Source Sans Pro in three text boxes.
The table is already a native editable table with source-matched typography.
Changing only the three text-box font families preserves their source sizes,
colors, geometry, and existing emphasis.

Read the current WIP revision before applying these requests. Read back the
three styles, export a fresh Google PDF, and compare WIP page 129 with exact
Fall PDF page 46.
"""

from __future__ import annotations

import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p86"
TEXT_OBJECTS = (
    "p86_i1558",  # title, 67 pt Source Sans Pro
    "p86_i1559",  # body, 36 pt Source Sans Pro
    "p86_i1561",  # citation, 22.6 pt Source Sans Pro
)


def build_requests() -> list[dict]:
    return [
        {
            "updateTextStyle": {
                "objectId": object_id,
                "textRange": {"type": "ALL"},
                "style": {
                    "weightedFontFamily": {
                        "fontFamily": "Source Sans Pro",
                        "weight": 400,
                    }
                },
                "fields": "weightedFontFamily",
            }
        }
        for object_id in TEXT_OBJECTS
    ]


if __name__ == "__main__":
    print(json.dumps(build_requests(), ensure_ascii=False, separators=(",", ":")))
