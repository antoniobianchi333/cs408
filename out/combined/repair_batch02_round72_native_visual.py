#!/usr/bin/env python3
"""Emit final geometry refinements for Batch 2 outputs 74 and 84.

This script emits native Google Slides API requests only. Output 74 gets a
small body-width increase so the source-matched second paragraph stays on one
line. Output 84 restores source body indents and keeps the editable numerator
on one line while aligning the formula to the Fall PDF.
"""

from __future__ import annotations

import json


def paragraph(object_id: str, start: int, end: int, indent_start: float,
              indent_first: float = 8.1) -> dict:
    return {
        "updateParagraphStyle": {
            "objectId": object_id,
            "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                          "endIndex": end},
            "style": {
                "indentStart": {"magnitude": indent_start, "unit": "PT"},
                "indentFirstLine": {"magnitude": indent_first, "unit": "PT"},
            },
            "fields": "indentStart,indentFirstLine",
        }
    }


def geometry(object_id: str, *, scale_x: float, scale_y: float,
             x_pt: float, y_pt: float) -> dict:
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
    return [
        # Extend only the editable body text area; source title/body styling
        # and paragraph placement already match after Round 71.
        geometry("p74_i1399", scale_x=3.90, scale_y=2.25972,
                 x_pt=75.0, y_pt=204.0),

        # Source PDF page 44 uses the same paragraph insets as page 34.
        paragraph("p84_i1550", 0, 120, 21.25, 13.1),
        paragraph("p84_i1550", 120, 162, 21.25, 8.1),

        # Keep the numerator complete on one line; it remains regular editable
        # text with the font and point size set by Round 71.
        geometry("p84_formula_upper", scale_x=0.63, scale_y=0.1667,
                 x_pt=243.5, y_pt=392.1),

        # Align product, lower index, and expression to exact PDF page 44.
        geometry("p84_formula_product", scale_x=0.327, scale_y=0.2302,
                 x_pt=281.1, y_pt=415.6),
        geometry("p84_formula_lower", scale_x=0.2646, scale_y=0.1667,
                 x_pt=287.5, y_pt=489.0),
        geometry("p84_formula_expression", scale_x=1.719, scale_y=0.2355,
                 x_pt=380.2, y_pt=422.1),
    ]


if __name__ == "__main__":
    print(json.dumps(build_requests(), ensure_ascii=False, separators=(",", ":")))
