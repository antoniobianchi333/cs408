#!/usr/bin/env python3
"""Emit in-place native Slides style repairs for source slide 30 / outputs 261–267.

The existing seven slides are already in the Batch 2 WIP. This repair restores
the Fall PDF's paragraph hierarchy and selected emphasis while keeping all
body text editable. Read the live deck revision before applying requests.
"""
from __future__ import annotations
import json
import argparse

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_IDS = tuple(f"r137s{i}" for i in range(1, 8))
BODY_IDS = tuple(f"r137b{i}" for i in range(1, 8))

# start,end,indentStart,indentFirstLine,spaceAbove. The source has one top
# level item, one level-1 heading, two level-2 examples, two level-1 siblings,
# and one final level-2 supporting point.
PARAGRAPHS = (
    (0, 55, 36.680313, 7.452, 0),
    (55, 89, 56.579529, 27.464598, 4.99),
    (89, 166, 84.670868, 55.442551, 4.99),
    (166, 218, 84.670868, 55.442551, 4.99),
    (218, 276, 56.579529, 27.464598, 4.99),
    (276, 329, 56.579529, 27.464598, 4.99),
    (329, 373, 84.670868, 55.442551, 4.99),
)
EMPHASIS = ((55, 87), (218, 249), (276, 290))
BLUE_RANGE = (166, 178)
BLUE = {"opaqueColor": {"rgbColor": {"red": 0.1882353, "green": 0.56078434, "blue": 0.8156863}}}
TITLE_TRANSFORM = {"scaleX": 3.69996, "scaleY": 0.71964,
                   "translateX": 952560, "translateY": 254160, "unit": "EMU"}
BODY_TRANSFORM = {"scaleX": 3.87564, "scaleY": 2.09556,
                  "translateX": 952560, "translateY": 2590920, "unit": "EMU"}
RULE_ID = lambda n: f"r197underline{n}"


def requests() -> list[dict]:
    out: list[dict] = []
    for state, body in enumerate(BODY_IDS, start=1):
        max_end = PARAGRAPHS[state - 1][1]
        title = f"r137t{state}"
        out.extend((
            {"updatePageElementTransform": {
                "objectId": title, "applyMode": "ABSOLUTE", "transform": TITLE_TRANSFORM}},
            {"updatePageElementTransform": {
                "objectId": body, "applyMode": "ABSOLUTE", "transform": BODY_TRANSFORM}},
            {"updateParagraphStyle": {
                "objectId": title,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": 18},
                "style": {"alignment": "CENTER"}, "fields": "alignment",
            }},
            {"updateTextStyle": {
                "objectId": title,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": 17},
                "style": {"fontFamily": "Arial", "fontSize": {"magnitude": 67, "unit": "PT"}},
                "fields": "fontFamily,fontSize",
            }},
            {"updateTextStyle": {
                "objectId": body,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": max_end - 1},
                "style": {"fontFamily": "Arial", "fontSize": {"magnitude": 36, "unit": "PT"}},
                "fields": "fontFamily,fontSize",
            }},
            {"createShape": {
                "objectId": RULE_ID(state), "shapeType": "RECTANGLE",
                "elementProperties": {
                    "pageObjectId": SLIDE_IDS[state - 1],
                    "size": {"width": {"magnitude": 5905800, "unit": "EMU"},
                             "height": {"magnitude": 50800, "unit": "EMU"}},
                    "transform": {"scaleX": 1, "scaleY": 1,
                                  "translateX": 3549600, "translateY": 1758240, "unit": "EMU"},
                },
            }},
            {"updateShapeProperties": {
                "objectId": RULE_ID(state),
                "shapeProperties": {
                    "shapeBackgroundFill": {"solidFill": {"color": {"rgbColor": {
                        "red": 0.1882353, "green": 0.56078434, "blue": 0.8156863}}}},
                    "outline": {"propertyState": "NOT_RENDERED"},
                },
                "fields": "shapeBackgroundFill.solidFill.color,outline.propertyState",
            }},
        ))
        for start, end, indent, first, above in PARAGRAPHS[:state]:
            out.append({"updateParagraphStyle": {
                "objectId": body,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                "style": {"indentStart": {"magnitude": indent, "unit": "PT"},
                          "indentFirstLine": {"magnitude": first, "unit": "PT"},
                          "spaceAbove": {"magnitude": above, "unit": "PT"}},
                "fields": "indentStart,indentFirstLine,spaceAbove",
            }})
        for start, end in EMPHASIS:
            if end > max_end:
                continue
            out.append({"updateTextStyle": {
                "objectId": body,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                "style": {"bold": True, "fontFamily": "Arial", "weightedFontFamily": {"fontFamily": "Arial", "weight": 700}},
                "fields": "bold,weightedFontFamily",
            }})
        start, end = BLUE_RANGE
        if end <= max_end:
            out.append({"updateTextStyle": {
            "objectId": body,
            "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
            "style": {"bold": True, "fontFamily": "Arial", "foregroundColor": BLUE,
                      "weightedFontFamily": {"fontFamily": "Arial", "weight": 700}},
            "fields": "bold,foregroundColor,weightedFontFamily",
            }})
    return out


def emphasis_font_requests() -> list[dict]:
    out: list[dict] = []
    for state, body in enumerate(BODY_IDS, start=1):
        max_end = PARAGRAPHS[state - 1][1]
        for start, end in EMPHASIS + (BLUE_RANGE,):
            if end > max_end:
                continue
            out.append({"updateTextStyle": {
                "objectId": body,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                "style": {"fontFamily": "Arial", "weightedFontFamily": {"fontFamily": "Arial", "weight": 700}},
                "fields": "fontFamily,weightedFontFamily",
            }})
    return out


def final_layout_requests() -> list[dict]:
    """Fine align against exact Fall page 30 after the first WIP render."""
    out: list[dict] = []
    source_space_above = (0, 5.5, 6, 8.5, 8.5, 7, 9)
    for state, body in enumerate(BODY_IDS, start=1):
        max_end = PARAGRAPHS[state - 1][1]
        widened_body = {**BODY_TRANSFORM, "scaleX": 4.05}
        out.append({"updatePageElementTransform": {
            "objectId": body, "applyMode": "ABSOLUTE", "transform": widened_body,
        }})
        out.append({"updateShapeProperties": {
            "objectId": f"r137t{state}",
            "shapeProperties": {"contentAlignment": "MIDDLE"},
            "fields": "contentAlignment",
        }})
        for paragraph_index, (start, end, indent, first, above) in enumerate(PARAGRAPHS[:state]):
            # In the exact Fall export, each bullet sits ~10 pt farther right
            # while the text starts ~15 pt farther left than the pilot-derived
            # estimates. Keep the hierarchy offsets intact while correcting
            # both values independently.
            out.append({"updateParagraphStyle": {
                "objectId": body,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                "style": {"indentStart": {"magnitude": indent - 15, "unit": "PT"},
                          "indentFirstLine": {"magnitude": first + 10, "unit": "PT"},
                          "spaceAbove": {"magnitude": source_space_above[paragraph_index], "unit": "PT"},
                          "spacingMode": "NEVER_COLLAPSE"},
                "fields": "indentStart,indentFirstLine,spaceAbove,spacingMode",
            }})
            if paragraph_index == 2:
                out.append({"updateParagraphStyle": {
                    "objectId": body,
                    "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                    "style": {"lineSpacing": 105}, "fields": "lineSpacing",
                }})
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("full", "emphasis-font", "final-layout"), nargs="?", default="full")
    phase = parser.parse_args().phase
    generated = (requests() if phase == "full" else
                 emphasis_font_requests() if phase == "emphasis-font" else
                 final_layout_requests())
    print(json.dumps({"presentationId": PRESENTATION_ID, "requests": generated}, ensure_ascii=False, separators=(",", ":")))
