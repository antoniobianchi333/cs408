#!/usr/bin/env python3
"""Apply the gray source marker color to outputs 32–35.

Read each current native slide, style complete numbered paragraphs so Slides
updates the bullet glyphs, and restore all original syntax-run foreground
colors on their individual text ranges.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "Kw89Ih8OlXBiFA"
SLIDE_IDS = ["r243o32", "r243o33", "r243o34", "r243o35"]
MARKER_RGB = {"red": 0.6, "green": 0.6, "blue": 0.6}


def requests_from_slide(slide: dict) -> list[dict]:
    element = next(
        e for e in slide["pageElements"]
        if e.get("shape", {}).get("text", {}).get("textElements")
        and any(x.get("textRun", {}).get("content") == "def" for x in e["shape"]["text"]["textElements"])
    )
    object_id = element["objectId"]
    items = element["shape"]["text"]["textElements"]
    requests: list[dict] = []
    start = 0
    for marker in (x for x in items if "paragraphMarker" in x):
        end = marker["endIndex"]
        requests.append({"updateTextStyle": {
            "objectId": object_id,
            "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
            "style": {"foregroundColor": {"opaqueColor": {"rgbColor": MARKER_RGB}}},
            "fields": "foregroundColor",
        }})
        for item in items:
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
                    "objectId": object_id,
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
        "outputSlides": [32, 33, 34, 35],
        "nativeSlideIds": SLIDE_IDS,
        "sourceSlide": 10,
        "sourcePdf": "slides/f26-pdfs/03-408st-Test-Anatomy.pdf",
        "sourcePdfPage": 9,
        "markerColorRgb": MARKER_RGB,
        "action": "Read each current slide, style whole list paragraphs gray, restore original syntax-run colors.",
    }, ensure_ascii=False, indent=2))
