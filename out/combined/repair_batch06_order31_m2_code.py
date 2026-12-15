#!/usr/bin/env python3
"""Rebuild Batch 6 order-31 M2 code as editable, syntax-colored text lines."""
from __future__ import annotations

import json
import sys

PRESENTATION_ID = "1h2BhM9_G87rUAfkOZkqWbKtp5qITSzrTVnsfcYiaGpg"
SLIDE_ID = "p27"
OLD_CODE_ID = "p27_m2code"
FRAME_ID = "p27_m2frame"
EMU = 12700
FONT_PT = 17
X_CODE_PT = 634.1  # match the M1 code-column inset
X_NUM_PT = 616.5
Y_FIRST_PT = 550.8  # match M1's first source code row
LINE_GAP_PT = 20.0
COLORS = {
    "plain": {"red": 0.23137255, "green": 0.23137255, "blue": 0.23137255},
    "blue": {"red": 0, "green": 0, "blue": 1},
    "teal": {"red": 0.1372549, "green": 0.52156866, "blue": 0.59607846},
    "brown": {"red": 0.48235294, "green": 0.3764706, "blue": 0.14509805},
    "purple": {"red": 0.7254902, "green": 0, "blue": 0.92156863},
    "green": {"red": 0, "green": 0.5019608, "blue": 0.2509804},
    "red": {"red": 1, "green": 0.2509804, "blue": 0.1882353},
}
CODE = (
    (("public", "blue"), (" static", "blue")),
    (("int ", "teal"), ("min", "brown"), (" (", "plain"), ("int", "teal"), (" x", "blue"), (", ", "plain"), ("int", "teal"), (" y", "blue"), (") {", "plain")),
    (("   int ", "teal"), ("v", "blue"), (" = ", "plain"), ("0", "green"), (";", "plain")),
    (("   if", "purple"), (" (", "plain"), ("x", "blue"), (" < ", "plain"), ("y", "blue"), (") {", "plain")),
    (("     ", "plain"), ("v", "blue"), (" = ", "plain"), ("x", "blue"), (";", "plain")),
    (("   } ", "plain"), ("else", "purple"), (" {", "plain")),
    (("     ", "plain"), ("v", "blue"), (" = -", "plain"), ("y", "blue"), (";", "plain")),
    (("   }", "plain"),),
    (("   ", "plain"), ("return", "purple"), (" ", "plain"), ("v", "blue"), (";", "plain")),
    (("}", "plain"),),
)


def rgb(color: dict) -> dict:
    return {"opaqueColor": {"rgbColor": color}}


def reqs() -> list[dict]:
    requests: list[dict] = [{"deleteObject": {"objectId": OLD_CODE_ID}}]
    for line_no, segments in enumerate(CODE, 1):
        # The working text's translation is in EMU, while its parent transform
        # scales x/y differently. Match the neighboring M1 code rows directly
        # in EMU space; do not derive placement from slide points.
        y_emu = 6_995_160 + (line_no - 1) * 254_000
        code_id = f"b6p27m2_code_{line_no:02d}"
        num_id = f"b6p27m2_num_{line_no:02d}"
        requests += [
            {"createShape": {
                "objectId": num_id,
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": SLIDE_ID,
                    "size": {"width": {"magnitude": 3_000_000, "unit": "EMU"}, "height": {"magnitude": 3_000_000, "unit": "EMU"}},
                    "transform": {"scaleX": 0.0539, "scaleY": 0.0626, "translateX": 7_829_550, "translateY": y_emu + 11_430, "unit": "EMU"},
                },
            }},
            {"insertText": {"objectId": num_id, "insertionIndex": 0, "text": f"{line_no}."}},
            {"updateTextStyle": {"objectId": num_id, "textRange": {"type": "ALL"}, "style": {"fontFamily": "Arial", "fontSize": {"magnitude": 12.8, "unit": "PT"}, "foregroundColor": rgb({"red": 0.5686275, "green": 0.5686275, "blue": 0.5686275})}, "fields": "fontFamily,fontSize,foregroundColor"}},
            {"createShape": {
                "objectId": code_id,
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": SLIDE_ID,
                    "size": {"width": {"magnitude": 3_000_000, "unit": "EMU"}, "height": {"magnitude": 3_000_000, "unit": "EMU"}},
                    "transform": {"scaleX": 0.82, "scaleY": 0.084, "translateX": 8_053_070, "translateY": y_emu, "unit": "EMU"},
                },
            }},
        ]
        content = "".join(value for value, _ in segments)
        requests.append({"insertText": {"objectId": code_id, "insertionIndex": 0, "text": content}})
        start = 0
        for value, color in segments:
            end = start + len(value)
            requests.append({"updateTextStyle": {
                "objectId": code_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                "style": {"fontFamily": "Arial", "fontSize": {"magnitude": FONT_PT, "unit": "PT"}, "foregroundColor": rgb(COLORS[color])},
                "fields": "fontFamily,fontSize,foregroundColor",
            }})
            start = end
    return requests


if __name__ == "__main__":
    revision = sys.argv[1] if len(sys.argv) == 2 else ""
    if not revision:
        raise SystemExit("usage: repair_batch06_order31_m2_code.py EXPECTED_REVISION")
    print(json.dumps({"presentation_id": PRESENTATION_ID, "slide_object_id": SLIDE_ID, "required_revision_id": revision, "requests": reqs()}, separators=(",", ":")))
