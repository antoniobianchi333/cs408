#!/usr/bin/env python3
"""Color output 31's numbered-list glyphs gray while preserving syntax colors.

For each paragraph, apply gray to the complete paragraph range so Slides also
updates the list glyph, then restore each original text-run foreground color
on its smaller range. Smaller restoration ranges do not recolor the bullet.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "K7HGhOsYGKEpcA"
SLIDE_ID = "r243o31"
CODE_OBJECT_ID = "r243o31_i410"
MARKER_RGB = {"red": 0.6, "green": 0.6, "blue": 0.6}


def build_requests_from_slide(slide: dict) -> list[dict]:
    element = next(x for x in slide["pageElements"] if x["objectId"] == CODE_OBJECT_ID)
    text_elements = element["shape"]["text"]["textElements"]
    markers = [x for x in text_elements if "paragraphMarker" in x]
    requests: list[dict] = []
    start = 0
    for marker in markers:
        end = marker["endIndex"]
        requests.append({"updateTextStyle": {
            "objectId": CODE_OBJECT_ID,
            "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
            "style": {"foregroundColor": {"opaqueColor": {"rgbColor": MARKER_RGB}}},
            "fields": "foregroundColor",
        }})
        for item in text_elements:
            run = item.get("textRun")
            if run is None or "endIndex" not in item:
                continue
            run_start = item.get("startIndex")
            if run_start is None and start == 0:
                run_start = 0
            if run_start is None or run_start < start or item["endIndex"] > end:
                continue
            color = run.get("style", {}).get("foregroundColor")
            if color is not None:
                requests.append({"updateTextStyle": {
                    "objectId": CODE_OBJECT_ID,
                    "textRange": {"type": "FIXED_RANGE", "startIndex": run_start, "endIndex": item["endIndex"]},
                    "style": {"foregroundColor": color},
                    "fields": "foregroundColor",
                }})
        start = end
    return requests


if __name__ == "__main__":
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "expectedRevision": EXPECTED_REVISION,
        "outputSlide": 31,
        "sourceSlide": 10,
        "sourcePdf": "slides/f26-pdfs/03-408st-Test-Anatomy.pdf",
        "sourcePdfPage": 9,
        "slideObjectId": SLIDE_ID,
        "codeObjectId": CODE_OBJECT_ID,
        "markerColorRgb": MARKER_RGB,
        "action": "Read current text ranges, recolor full numbered paragraphs, restore original syntax-token colors.",
    }, ensure_ascii=False, indent=2))
