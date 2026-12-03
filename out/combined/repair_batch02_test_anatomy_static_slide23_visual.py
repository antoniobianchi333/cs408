#!/usr/bin/env python3
"""Repair the imported editable headline on Batch 2 output 67.

Test Anatomy source slide order 23 / Fall PDF page 22 is a static slide. The
Google import preserves the poster picture and editable headline, but gives the
headline a blank bullet paragraph, indents it, and uses wider Arial metrics than
the source; the result wraps to four lines instead of three. Remove only the
import-only leading blank/bullet, restore the source font, and align the editable
text box geometry to the exact Fall PDF. The picture remains a separate native
image, not a full-page fallback.

The script emits revision-guarded request bodies; apply them only after a fresh
native read of `p24` confirms the listed object ID and ranges.
"""
from __future__ import annotations

import json
import argparse

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p24"
TITLE_ID = "p24_i498"


def repair_requests() -> list[dict]:
    return [
        # Remove the imported one-space paragraph before the title. This shifts
        # the source title to 0–7 and retains the exact text and blue/bold run.
        {"deleteText": {"objectId": TITLE_ID,
                        "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": 2}}},
        {"deleteParagraphBullets": {"objectId": TITLE_ID,
                                    "textRange": {"type": "ALL"}}},
        {"updateParagraphStyle": {
            "objectId": TITLE_ID,
            "textRange": {"type": "ALL"},
            "style": {"indentStart": {"magnitude": 0, "unit": "PT"},
                      "indentFirstLine": {"magnitude": 0, "unit": "PT"}},
            "fields": "indentStart,indentFirstLine",
        }},
        {"updateTextStyle": {
            "objectId": TITLE_ID, "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400}},
            "fields": "fontFamily,weightedFontFamily",
        }},
        {"updateTextStyle": {
            "objectId": TITLE_ID, "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": 7},
            "style": {"fontFamily": "Source Sans Pro",
                      "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 700},
                      "bold": True},
            "fields": "fontFamily,weightedFontFamily,bold",
        }},
        # 1024×768 pt canvas: x≈19.8 pt and width≈450 pt to keep the source
        # line breaks within the left panel. Move title down 34 pt after
        # deleting the blank leading paragraph; preserve imported box height.
        {"updatePageElementTransform": {
            "objectId": TITLE_ID, "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 1.905, "scaleY": 0.88056,
                          "translateX": 250992, "translateY": 4368800,
                          "unit": "EMU"},
        }},
    ]


def width_only_requests() -> list[dict]:
    # After the first native PDF comparison, Google still wrapped “choose”.
    # Expand the transparent text box to 480 pt; its text itself remains within
    # the black panel and keeps the exact source's three-line wrap.
    return [{"updatePageElementTransform": {
        "objectId": TITLE_ID, "applyMode": "ABSOLUTE",
        "transform": {"scaleX": 2.032, "scaleY": 0.88056,
                      "translateX": 250992, "translateY": 4368800,
                      "unit": "EMU"},
    }}]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("initial", "width_only"), nargs="?", default="initial")
    phase = parser.parse_args().phase
    print(json.dumps({"presentationId": PRESENTATION_ID,
                      "sourceSlideOrder": 23, "outputSlide": 67,
                      "sourceReference": "slides/f26-pdfs/03-408st-Test-Anatomy.pdf page 22",
                      "slideObjectId": SLIDE_ID, "titleObjectId": TITLE_ID,
                      "phase": phase,
                      "requests": repair_requests() if phase == "initial" else width_only_requests()},
                     ensure_ascii=False, indent=2))
