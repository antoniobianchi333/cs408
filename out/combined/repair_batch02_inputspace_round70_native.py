#!/usr/bin/env python3
"""Emit the Round 70 native Slides repairs for Batch 2.

This script only builds revision-guarded Google Slides API requests. It does
not access Drive. The request list removes three mistakenly visible PPTX
speaker-note shapes, restores the source font on two editable text regions,
and replaces an imported OLE equation placeholder with editable text objects.
"""

from __future__ import annotations

import json


PRESUMED_SLIDE_WIDTH_EMU = 12_192_000  # 13 1/3 in, 4:3 slide
EMU_PER_PDF_OUTPUT_PIXEL = PRESUMED_SLIDE_WIDTH_EMU / 1536


def style_font(object_id: str, start: int, end: int, weight: int) -> dict:
    return {
        "updateTextStyle": {
            "objectId": object_id,
            "textRange": {
                "type": "FIXED_RANGE",
                "startIndex": start,
                "endIndex": end,
            },
            "style": {
                "weightedFontFamily": {
                    "fontFamily": "Source Sans Pro",
                    "weight": weight,
                }
            },
            "fields": "weightedFontFamily",
        }
    }


def math_box(object_id: str, xpx: int, ypx: int, widthpx: int, heightpx: int,
             text: str, size_pt: float, *, italic: bool = False) -> list[dict]:
    scale = EMU_PER_PDF_OUTPUT_PIXEL
    requests = [
        {
            "createShape": {
                "objectId": object_id,
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": "p84",
                    "size": {
                        "width": {"magnitude": round(widthpx * scale), "unit": "EMU"},
                        "height": {"magnitude": round(heightpx * scale), "unit": "EMU"},
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": round(xpx * scale),
                        "translateY": round(ypx * scale),
                        "unit": "EMU",
                    },
                },
            }
        },
        {
            "updateShapeProperties": {
                "objectId": object_id,
                "shapeProperties": {
                    "shapeBackgroundFill": {"propertyState": "NOT_RENDERED"},
                    "outline": {"propertyState": "NOT_RENDERED"},
                },
                "fields": "shapeBackgroundFill,outline",
            }
        },
        {"insertText": {"objectId": object_id, "insertionIndex": 0, "text": text}},
        {
            "updateTextStyle": {
                "objectId": object_id,
                "textRange": {"type": "ALL"},
                "style": {
                    "weightedFontFamily": {"fontFamily": "Times New Roman", "weight": 400},
                    "fontSize": {"magnitude": size_pt, "unit": "PT"},
                    "italic": italic,
                    "foregroundColor": {
                        "opaqueColor": {"rgbColor": {"red": 0, "green": 0, "blue": 0}}
                    },
                },
                "fields": "weightedFontFamily,fontSize,italic,foregroundColor",
            }
        },
    ]
    return requests


def build_requests() -> list[dict]:
    requests: list[dict] = [
        # These oversized shapes are presenter-note text incorrectly imported
        # as visible slide elements. The separate speaker notes are retained.
        {"deleteObject": {"objectId": "p79_i1443"}},
        {"deleteObject": {"objectId": "p80_i1451"}},
        {"deleteObject": {"objectId": "p81_i1459"}},
    ]

    # Source PDF pages 34 and 41 use Source Sans Pro. Preserve all existing
    # bold, color, and emphasis runs while matching its measured typeface.
    requests.append(style_font("p74_i1399", 0, 334, 400))
    for start, end in ((0, 6), (8, 17), (28, 35), (59, 65), (78, 84),
                       (225, 231), (233, 239), (278, 284), (286, 293)):
        requests.append(style_font("p74_i1399", start, end, 700))
    requests.append(style_font("p81_i1466", 0, 91, 400))
    requests.append(style_font("p81_i1466", 15, 23, 700))

    # Remove only the one-character OLE formula placeholder from the editable
    # body text. The following line break and all surrounding copy stay intact.
    requests.append({
        "deleteText": {
            "objectId": "p84_i1550",
            "textRange": {"type": "FIXED_RANGE", "startIndex": 161, "endIndex": 162},
        }
    })

    # Recreate the exact Fall PDF product expression as editable text boxes.
    # Coordinates are measured from the 1536 x 1152 PDF page rendered at 72 dpi.
    requests += math_box("p84_formula_upper", 375, 610, 196, 63, "#Partitions", 22, italic=True)
    requests += math_box("p84_formula_product", 432, 693, 83, 87, "∏", 45)
    requests += math_box("p84_formula_lower", 441, 755, 65, 63, "i=1", 20, italic=True)
    requests += math_box("p84_formula_expression", 581, 661, 582, 89,
                         "|Blocks in ith Partition|", 25, italic=True)
    requests.append({
        "updateTextStyle": {
            "objectId": "p84_formula_expression",
            "textRange": {"type": "FIXED_RANGE", "startIndex": 12, "endIndex": 14},
            "style": {"baselineOffset": "SUPERSCRIPT", "fontSize": {"magnitude": 13, "unit": "PT"}},
            "fields": "baselineOffset,fontSize",
        }
    })
    return requests


if __name__ == "__main__":
    print(json.dumps(build_requests(), ensure_ascii=False, separators=(",", ":")))
