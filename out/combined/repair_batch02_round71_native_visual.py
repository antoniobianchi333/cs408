#!/usr/bin/env python3
"""Emit revision-guarded native repairs for Batch 2 visual issues.

The request list corrects the imported paragraph indents and title font on
output 74, and refines the editable product formula objects on output 84.
This script emits Google Slides API requests only; it does not call Drive.
"""

from __future__ import annotations

import json


def update_font(object_id: str, start: int, end: int, family: str,
                size: float | None = None, *, italic: bool | None = None) -> dict:
    style: dict = {
        "weightedFontFamily": {"fontFamily": family, "weight": 400},
    }
    fields = ["weightedFontFamily"]
    if size is not None:
        style["fontSize"] = {"magnitude": size, "unit": "PT"}
        fields.append("fontSize")
    if italic is not None:
        style["italic"] = italic
        fields.append("italic")
    return {
        "updateTextStyle": {
            "objectId": object_id,
            "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                          "endIndex": end},
            "style": style,
            "fields": ",".join(fields),
        }
    }


def paragraph_indent(object_id: str, start: int, end: int,
                     indent_start_pt: float) -> dict:
    return {
        "updateParagraphStyle": {
            "objectId": object_id,
            "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                          "endIndex": end},
            "style": {"indentStart": {"magnitude": indent_start_pt,
                                       "unit": "PT"}},
            "fields": "indentStart",
        }
    }


def place_and_resize(object_id: str, *, scale_x: float, scale_y: float,
                     x_pt: float, y_pt: float) -> dict:
    """Set absolute geometry using measured Google-PDF point coordinates."""
    return {
        "updatePageElementTransform": {
            "objectId": object_id,
            "applyMode": "ABSOLUTE",
            "transform": {
                "scaleX": scale_x,
                "scaleY": scale_y,
                "shearX": 0,
                "shearY": 0,
                "translateX": round(x_pt * 12700),
                "translateY": round(y_pt * 12700),
                "unit": "EMU",
            },
        }
    }


def build_requests() -> list[dict]:
    req: list[dict] = []

    # Source slide 34 is Source Sans Pro. The main paragraphs imported with
    # excessive hanging indents; reducing indentStart preserves bullet-marker
    # positions while restoring the source's line width and paragraph wraps.
    req.append(update_font("p74_i1398", 0, 25, "Source Sans Pro", 67))
    for start, end in ((0, 66), (66, 124), (225, 278), (278, 334)):
        req.append(paragraph_indent("p74_i1399", start, end, 21.25))
    req.append(paragraph_indent("p74_i1399", 124, 225, 37.28))

    # Formula placements are editable text boxes. Font sizes and geometry are
    # adjusted against exact Fall PDF page 44; the superscript stays editable.
    req.append(update_font("p84_i1549", 0, 29, "Source Sans Pro", 67))
    req.append(update_font("p84_i1550", 0, 120, "Source Sans Pro", 36))
    for start, end in ((0, 32), (72, 75), (101, 104)):
        req.append({
            "updateTextStyle": {
                "objectId": "p84_i1550",
                "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                              "endIndex": end},
                "style": {"weightedFontFamily": {
                    "fontFamily": "Source Sans Pro", "weight": 700}},
                "fields": "weightedFontFamily",
            }
        })
    req.extend([
        # Numerator: source-aligned #Partitions text range is x=250, y=407 pt.
        place_and_resize("p84_formula_upper", scale_x=0.5821, scale_y=0.1667,
                         x_pt=243.5, y_pt=393.9),
        update_font("p84_formula_upper", 0, 12, "Times New Roman", 29,
                    italic=True),

        # Product sign: source bbox x=288, y=440 pt.
        place_and_resize("p84_formula_product", scale_x=0.327, scale_y=0.2302,
                         x_pt=281.1, y_pt=412),
        update_font("p84_formula_product", 0, 1, "Times New Roman", 67),

        # Lower index: wider box keeps i=1 on one editable line.
        place_and_resize("p84_formula_lower", scale_x=0.2646, scale_y=0.1667,
                         x_pt=286.8, y_pt=487.5),
        update_font("p84_formula_lower", 0, 3, "Times New Roman", 28,
                    italic=True),

        # Product expression: source starts at about x=387, y=441 pt.
        place_and_resize("p84_formula_expression", scale_x=1.719,
                         scale_y=0.2355, x_pt=380.2, y_pt=417.1),
        update_font("p84_formula_expression", 0, 26, "Times New Roman", 44,
                    italic=True),
        {
            "updateTextStyle": {
                "objectId": "p84_formula_expression",
                "textRange": {"type": "FIXED_RANGE", "startIndex": 12,
                              "endIndex": 14},
                "style": {
                    "baselineOffset": "SUPERSCRIPT",
                    "fontSize": {"magnitude": 22, "unit": "PT"},
                },
                "fields": "baselineOffset,fontSize",
            }
        },
    ])
    return req


if __name__ == "__main__":
    print(json.dumps(build_requests(), ensure_ascii=False, separators=(",", ":")))
