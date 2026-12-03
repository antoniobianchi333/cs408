#!/usr/bin/env python3
"""Align editable sublist text with source after replacing colored bullets."""
from __future__ import annotations
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p25"
EXPECTED_REVISION = "Yug3H-sb224Rew"
TEXT_OBJECTS = (
    "r254_s24_driver_sub1",
    "r254_s24_driver_sub2",
    "r254_s24_stub_sub1",
    "r254_s24_stub_sub2",
    "r254_s24_stub_sub3",
)


def build_requests() -> list[dict]:
    # Removing the imported black list bullets left the text 7.4 pt too far
    # right. The original native shape begins at x=111 pt; 4.2 pt indentation
    # puts the visible text at the PDF-measured x=122.6 pt source column.
    return [{"updateParagraphStyle": {
        "objectId": oid,
        "textRange": {"type": "ALL"},
        "style": {"indentStart": {"magnitude": 4.2, "unit": "PT"},
                  "indentFirstLine": {"magnitude": 4.2, "unit": "PT"}},
        "fields": "indentStart,indentFirstLine",
    }} for oid in TEXT_OBJECTS]


if __name__ == "__main__":
    print(json.dumps({"presentationId": PRESENTATION_ID,
                      "slideObjectId": SLIDE_ID,
                      "expectedRevision": EXPECTED_REVISION,
                      "outputSlide": 68, "sourceSlideOrder": 24,
                      "sourcePdfPage": 23, "speakerNotesFontPt": 9,
                      "requests": build_requests()}, ensure_ascii=False))
