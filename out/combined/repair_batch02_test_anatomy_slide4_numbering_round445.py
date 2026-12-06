#!/usr/bin/env python3
"""Historical failed automatic-bullet repair trial; do not run.

Round 445 replaced this approach with separate editable number-column text
boxes and restored the code paragraph indent through revision-guarded Google
Slides API updates. The final repair and review are documented in
final-batches/batch-02-diagnostic.md. This file is retained only as a record
of the superseded attempt; its generated requests do not represent the live
WIP state.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDES = {
    "p4": "p4_i244",
    **{f"r233o{i}": f"r233o{i}_i249" for i in range(10, 18)},
    "p5": "p5_i249",
}
PARAGRAPH_END = 473  # excludes the code object's terminal newline
BLANK_LINE_RANGE = (153, 156)  # includes the existing zero-width marker


def build_requests() -> list[dict[str, object]]:
    requests: list[dict[str, object]] = []
    for object_id in SLIDES.values():
        requests.extend([
            {"deleteParagraphBullets": {
                "objectId": object_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 0,
                              "endIndex": PARAGRAPH_END},
            }},
            {"createParagraphBullets": {
                "objectId": object_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 0,
                              "endIndex": PARAGRAPH_END},
                "bulletPreset": "NUMBERED_DIGIT_ALPHA_ROMAN",
            }},
            {"updateTextStyle": {
                "objectId": object_id,
                "textRange": {"type": "ALL"},
                "style": {"fontFamily": "Source Code Pro",
                          "weightedFontFamily": {"fontFamily": "Source Code Pro",
                                                 "weight": 400}},
                "fields": "fontFamily,weightedFontFamily",
            }},
            {"updateTextStyle": {
                "objectId": object_id,
                "textRange": {"type": "FIXED_RANGE",
                              "startIndex": BLANK_LINE_RANGE[0],
                              "endIndex": BLANK_LINE_RANGE[1]},
                "style": {"fontFamily": "Noto Sans Symbols",
                          "fontSize": {"magnitude": 8.1, "unit": "PT"},
                          "foregroundColor": {"opaqueColor": {"rgbColor":
                              {"red": 0, "green": 0, "blue": 0}}},
                          "bold": False, "italic": False},
                "fields": "fontFamily,fontSize,foregroundColor,bold,italic",
            }},
        ])
    return requests


if __name__ == "__main__":
    print(json.dumps({"presentationId": PRESENTATION_ID,
                      "slideObjectIds": list(SLIDES),
                      "requests": build_requests()}, indent=2))
