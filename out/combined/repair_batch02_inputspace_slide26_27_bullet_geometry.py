#!/usr/bin/env python3
"""Align editable bullet body indents and wraps on Batch 2 outputs 254–255.

The exact Fall PDF page 26/27 and current Google PDF text bounding boxes showed
that source bullet markers were already aligned, while body text needed
smaller ``indentStart`` values. After that position repair, a current-WIP
recheck found the paragraphs still wrapped too late: Google placed one extra
word on the first line of paragraph 1 and paragraph 2. A source-aligned
``indentEnd`` of 42 pt creates the matching right boundary while retaining the
word ``input`` at the end of paragraph 3's first line. Only paragraph styles
change; native text runs, emphasis, bullet markers, notes, and slide geometry
remain intact.

This one-time generator targets the two known current native text objects. Read
the live WIP revision before applying its requests with requiredRevisionId.
After the write, read both slides back and export one fresh Google PDF; inspect
pages 254–255 against exact Fall PDF pages 26–27 at 150 dpi.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDES = (
    (254, "p67", "p67_i1264"),
    (255, "r193o255", "SLIDES_API494159493_1"),
)
PARAGRAPHS = ((0, 84, 21.2803), (84, 191, 37.2795), (191, 263, 37.2795))
SOURCE_RIGHT_INDENT_PT = 42.0


def requests() -> list[dict]:
    result = []
    for output, slide_id, body_id in SLIDES:
        for start, end, indent_start in PARAGRAPHS:
            result.append({"updateParagraphStyle": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                              "endIndex": end},
                "style": {
                    "indentStart": {"magnitude": indent_start, "unit": "PT"},
                    "indentEnd": {"magnitude": SOURCE_RIGHT_INDENT_PT, "unit": "PT"},
                },
                "fields": "indentStart,indentEnd",
            }})
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--revision", required=True,
                        help="Fresh Google Slides revision ID for write control")
    args = parser.parse_args()
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "slides": [{"output": n, "slide_id": sid, "body_id": bid}
                   for n, sid, bid in SLIDES],
        "requiredRevisionId": args.revision,
        "requests": requests(),
    }, separators=(",", ":")))
