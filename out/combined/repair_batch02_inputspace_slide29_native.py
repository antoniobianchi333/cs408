#!/usr/bin/env python3
"""Repair imported typography and bullet geometry on Batch 2 output 260.

The current native Google slide imported the source body at 32 pt instead of
36 pt, dropped five source bold ranges, and shifted bullet bodies/wraps. The
source slide's body is one editable text box at p69_i1377. This generator
restores 36 pt Source Sans Pro, source paragraph leading, source bullet/body
positions, and emphasis while leaving the editable 4x5 table, title, notes,
content, and slide order unchanged.

Read the live presentation revision and p69 before applying the output with
requiredRevisionId. Then read the native slide back, export one fresh Google
PDF, and compare output 260 with exact Fall PDF page 29.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p69"
BODY_ID = "p69_i1377"
BODY_TEXT = (
    "Choosing a reasonably small set of ‘good’ blocks requires creativity and domain knowledge\n"
    "Two high-level strategies:\n"
    "Interface-based partitioning: use the types of arguments\n"
    "Functionality-based partitioning: use knowledge about what program under test is (or should be) doing \n"
)
PARAGRAPHS = (
    (0, 90, 21.2803, 16.6),
    (90, 117, 21.2803, 16.6),
    (117, 174, 37.2795, 36.6),
    (174, 277, 37.2795, 36.6),
)


def requests() -> list[dict]:
    result: list[dict] = [{"updatePageElementTransform": {
        "objectId": BODY_ID,
        "applyMode": "RELATIVE",
        "transform": {"scaleX": 1, "scaleY": 1, "translateX": 0,
                      "translateY": -86614, "unit": "EMU"},
    }}, {"updateTextStyle": {
        "objectId": BODY_ID,
        "textRange": {"type": "FIXED_RANGE", "startIndex": 0,
                      "endIndex": len(BODY_TEXT)},
        "style": {"fontSize": {"magnitude": 36, "unit": "PT"},
                  "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400}},
        "fields": "fontSize,weightedFontFamily",
    }}]
    for start, end, indent_start, indent_first_line in PARAGRAPHS:
        result.append({"updateParagraphStyle": {
            "objectId": BODY_ID,
            "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                          "endIndex": end},
            "style": {"indentStart": {"magnitude": indent_start, "unit": "PT"},
                      "indentFirstLine": {"magnitude": indent_first_line, "unit": "PT"},
                      "lineSpacing": 104.1667},
            "fields": "indentStart,indentFirstLine,lineSpacing",
        }})
    for start, end, underline in (
        (58, 68, False),       # creativity
        (73, 79, False),       # domain
        (117, 145, True),      # Interface-based partitioning
        (155, 160, False),     # types
        (174, 206, True),      # Functionality-based partitioning
    ):
        style = {"bold": True}
        fields = "bold"
        if underline:
            style["underline"] = True
            fields += ",underline"
        result.append({"updateTextStyle": {
            "objectId": BODY_ID,
            "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                          "endIndex": end},
            "style": style,
            "fields": fields,
        }})
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--revision", required=True,
                        help="Fresh Google Slides revision for write control")
    args = parser.parse_args()
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "slideId": SLIDE_ID,
        "bodyId": BODY_ID,
        "requiredRevisionId": args.revision,
        "expectedTextLength": len(BODY_TEXT),
        "requests": requests(),
    }, ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    main()
