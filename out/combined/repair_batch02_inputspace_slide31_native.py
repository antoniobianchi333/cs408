#!/usr/bin/env python3
"""Emit native Google Slides repairs for Input Space slide 31 (outputs 268–274).

The seven cumulative states already exist as r140s1–r140s7. This repairs the
existing slides in place: source-aligned title geometry, the editable blue title
rule, Source Sans Pro 36 pt body, source nesting/spacing, an expanded wrap width
for the longest nested line, and exact emphasis. Run the full phase once, then
layout-adjust on the same WIP revision. Read the live WIP revision before each
write; inspect all seven pages from one fresh Google PDF export.
"""
from __future__ import annotations
import json
import argparse

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_IDS = tuple(f"r140s{i}" for i in range(1, 8))
TITLE_IDS = tuple(f"r140t{i}" for i in range(1, 8))
BODY_IDS = tuple(f"r140b{i}" for i in range(1, 8))
OUTS = tuple(range(268, 275))
PARAGRAPHS = (
    (0, 44, 34.57, 3.25),
    (44, 85, 54.57, 19.25),
    (85, 130, 82.57, 51.25),
    (130, 166, 82.57, 51.25),
    (166, 198, 82.57, 51.25),
    (198, 288, 54.57, 19.25),
    (288, 341, 54.57, 19.25),
)

# Text spans are offsets within the native editable body object.
EMPHASIS = (
    (85, 93, (0.48234558, 0.21960449, 0.50588989)),  # Boundary, purple
    (105, 118, None),                                 # non-boundary, black
    (130, 137, (0.86666870, 0.37646484, 0.21568298)), # Special, orange
    (166, 171, (0.19215393, 0.56471252, 0.81568909)), # Valid, blue
    (183, 190, None),                                 # invalid, black
)
BLUE = {"rgbColor": {"red": 0.19215393, "green": 0.56471252, "blue": 0.81568909}}
EMU_PER_POINT = 12700
# The Google Slides 1280x960 pt canvas exports to this 1024x768 pt source-PDF page.
PDF_PER_SLIDES_POINT = 0.8
TITLE_DELTA_X_PDF_PT = 123.668 - 104.256153
TITLE_DELTA_Y_PDF_PT = 62.7813 - 40.832598
BODY_DELTA_Y_PDF_PT = 207.7482 - 217.479456


def emu(pdf_pt: float) -> int:
    return round(pdf_pt / PDF_PER_SLIDES_POINT * EMU_PER_POINT)


def requests() -> list[dict]:
    result: list[dict] = []
    for index, (slide_id, title_id, body_id, output) in enumerate(
            zip(SLIDE_IDS, TITLE_IDS, BODY_IDS, OUTS)):
        title_transform = {
            "scaleX": 3.6833, "scaleY": 0.2833,
            "translateX": 1238328 + emu(TITLE_DELTA_X_PDF_PT),
            "translateY": 254160 + emu(TITLE_DELTA_Y_PDF_PT), "unit": "EMU",
        }
        body_transform = {
            "scaleX": 3.2, "scaleY": 1.9,
            "translateX": 952560,
            "translateY": 2590920 + emu(BODY_DELTA_Y_PDF_PT), "unit": "EMU",
        }
        result.extend((
            {"updatePageElementTransform": {"objectId": title_id, "applyMode": "ABSOLUTE", "transform": title_transform}},
            {"updatePageElementTransform": {"objectId": body_id, "applyMode": "ABSOLUTE", "transform": body_transform}},
            {"updateTextStyle": {
                "objectId": body_id, "textRange": {"type": "ALL"},
                "style": {"fontFamily": "Source Sans Pro", "fontSize": {"magnitude": 36, "unit": "PT"}},
                "fields": "fontFamily,fontSize",
            }},
            {"createShape": {
                "objectId": f"r204rule{output}", "shapeType": "RECTANGLE",
                "elementProperties": {
                    "pageObjectId": slide_id,
                    "size": {"width": {"magnitude": emu(777.970375), "unit": "EMU"},
                            "height": {"magnitude": emu(5), "unit": "EMU"}},
                    "transform": {"scaleX": 3.293312, "scaleY": 0.0169333,
                                  "translateX": 1562278,
                                  "translateY": 1732980, "unit": "EMU"},
                },
            }},
            {"updateShapeProperties": {
                "objectId": f"r204rule{output}",
                "shapeProperties": {
                    "shapeBackgroundFill": {"solidFill": {"color": BLUE}},
                    "outline": {"propertyState": "NOT_RENDERED"},
                },
                "fields": "shapeBackgroundFill.solidFill.color,outline.propertyState",
            }},
        ))
        visible_end = PARAGRAPHS[index][1]
        for paragraph_index, (start, end, indent_start, indent_first) in enumerate(PARAGRAPHS[:index + 1]):
            result.append({"updateParagraphStyle": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                "style": {
                    "indentStart": {"magnitude": indent_start, "unit": "PT"},
                    "indentFirstLine": {"magnitude": indent_first, "unit": "PT"},
                    "lineSpacing": 105,
                    "spaceAbove": {"magnitude": 0 if paragraph_index == 0 else 4.85, "unit": "PT"},
                    "spacingMode": "NEVER_COLLAPSE",
                },
                "fields": "indentStart,indentFirstLine,lineSpacing,spaceAbove,spacingMode",
            }})
            if start == 85 and end == 130:
                result[-1]["updateParagraphStyle"]["style"]["indentEnd"] = {"magnitude": -85, "unit": "PT"}
                result[-1]["updateParagraphStyle"]["fields"] += ",indentEnd"
        for start, end, rgb in EMPHASIS:
            if end > visible_end:
                continue
            style = {"bold": True}
            fields = "bold"
            if rgb is not None:
                style["foregroundColor"] = {"opaqueColor": {"rgbColor": {
                    "red": rgb[0], "green": rgb[1], "blue": rgb[2]}}}
                fields += ",foregroundColor"
            result.append({"updateTextStyle": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                "style": style, "fields": fields,
            }})
    return result


def layout_adjust_requests() -> list[dict]:
    """Correct Google import metrics using the first fresh PDF comparison."""
    result: list[dict] = []
    # Google Slides reports the native title translation in EMUs; point = 12,700 EMU.
    title_transform = {
        "scaleX": 3.6833, "scaleY": 0.2833,
        "translateX": 1484857, "translateY": 532909, "unit": "EMU",
    }
    body_transform = {
        "scaleX": 3.44, "scaleY": 1.9,
        "translateX": 952560, "translateY": 2456665, "unit": "EMU",
    }
    layout = (
        (0, 44, 21.25, 16.77),
        (44, 85, 37.25, 36.21),
        (85, 130, 69.25, 64.77),
        (130, 166, 69.25, 64.77),
        (166, 198, 69.25, 64.77),
        (198, 288, 37.25, 36.21),
        (288, 341, 37.25, 36.21),
    )
    for index, (slide_id, title_id, body_id, output) in enumerate(
            zip(SLIDE_IDS, TITLE_IDS, BODY_IDS, OUTS)):
        result.extend((
            {"updatePageElementTransform": {"objectId": title_id, "applyMode": "ABSOLUTE", "transform": title_transform}},
            {"updatePageElementTransform": {"objectId": body_id, "applyMode": "ABSOLUTE", "transform": body_transform}},
            {"updatePageElementTransform": {
                "objectId": f"r204rule{output}", "applyMode": "ABSOLUTE",
                "transform": {"scaleX": 3.293312, "scaleY": 0.0169333,
                              "translateX": 1562278, "translateY": 1732980, "unit": "EMU"},
            }},
        ))
        for start, end, indent_start, indent_first in layout[:index + 1]:
            style = {"indentStart": {"magnitude": indent_start, "unit": "PT"},
                     "indentFirstLine": {"magnitude": indent_first, "unit": "PT"}}
            fields = "indentStart,indentFirstLine"
            if start == 85 and end == 130:
                style["indentEnd"] = {"magnitude": -85, "unit": "PT"}
                fields += ",indentEnd"
            result.append({"updateParagraphStyle": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                "style": style,
                "fields": fields,
            }})
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("full", "layout-adjust"), nargs="?", default="full")
    phase = parser.parse_args().phase
    generated = requests() if phase == "full" else layout_adjust_requests()
    print(json.dumps({"presentationId": PRESENTATION_ID, "requests": generated}, separators=(",", ":")))
