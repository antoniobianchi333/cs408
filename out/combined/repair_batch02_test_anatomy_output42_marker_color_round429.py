#!/usr/bin/env python3
"""Match output 42 numbered-code bullets to the source gray."""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "RgMkIYpEoJR1VA"
SLIDE_ID = "p13"
CODE_OBJECT_ID = "p13_i424"
MARKER_RGB = {"red": 0.6, "green": 0.6, "blue": 0.6}


if __name__ == "__main__":
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "expectedRevision": EXPECTED_REVISION,
        "outputSlide": 42,
        "sourceSlide": 12,
        "sourcePdf": "slides/f26-pdfs/03-408st-Test-Anatomy.pdf",
        "sourcePdfPage": 11,
        "slideObjectId": SLIDE_ID,
        "codeObjectId": CODE_OBJECT_ID,
        "markerColorRgb": MARKER_RGB,
        "action": "Color complete numbered code paragraphs so Slides updates bullets, then restore every original syntax-run color.",
    }, ensure_ascii=False, indent=2))
