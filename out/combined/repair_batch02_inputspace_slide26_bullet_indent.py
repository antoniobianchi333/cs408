#!/usr/bin/env python3
"""Align the three editable bullet paragraphs on Batch 2 output 254.

Measurements from pdftotext -bbox on exact Fall PDF page 26 and Google WIP
page 254 showed matching bullet-marker x positions, but body text 15.4 pt too
far right on the first paragraph and 19.3 pt too far right on the two nested
paragraphs. This request changes only paragraph indentStart; indentFirstLine,
native bullet styling, text runs, emphasis, callout, and diagram are preserved.

Read the live WIP revision first and pass it as --revision when applying the
generated requests with Google Slides batchUpdate. Export a fresh Google PDF
after applying and inspect output 254 against the exact Fall source page 26.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p67"
BODY_ID = "p67_i1264"

# (paragraph start, paragraph end, source-aligned body indent in points)
PARAGRAPHS = ((0, 84, 21.2803), (84, 191, 37.2795), (191, 263, 37.2795))


def requests() -> list[dict]:
    return [{"updateParagraphStyle": {
        "objectId": BODY_ID,
        "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
        "style": {"indentStart": {"magnitude": indent, "unit": "PT"}},
        "fields": "indentStart",
    }} for start, end, indent in PARAGRAPHS]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--revision", required=True,
                        help="Fresh Google Slides revision ID for write control")
    args = parser.parse_args()
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "slideId": SLIDE_ID,
        "bodyId": BODY_ID,
        "requiredRevisionId": args.revision,
        "requests": requests(),
    }, separators=(",", ":")))
