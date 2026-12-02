#!/usr/bin/env python3
"""Emit revision-guarded Google Slides requests for Input Space slide 23.

This repairs output 250 / native slide p63 in the existing Batch 2 root WIP.
The one-slide R128 pilot established the source-matched text sizes, 16.2 pt
bullet glyphs, and 72 pt editable b1–b4 boxes. It also emits native white-mask
and ellipse requests to correct the full-WIP bullet-size import mismatch.
"""
from __future__ import annotations
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE = "p63"
TITLE = "p63_i813"
BODY = "p63_i814"
TITLE_RANGE = (0, 19)
BODY_TEXT_END = 262  # keep the reserved final newline (indices 262–263)
PARAGRAPH_RANGES = ((0, 84), (84, 191), (191, 263))
BODY_TEXT_RANGES = ((0, 83, 36), (84, 190, 34), (191, 262, 34))
BOLD_RANGES = ((22, 39), (107, 117), (130, 140), (256, 261))
BLUE = {"red": 0.1882353, "green": 0.56078434, "blue": 0.8156863}
BLACK = {"red": 0, "green": 0, "blue": 0}
PURPLE = {"red": 0.48235294, "green": 0.21568628, "blue": 0.5019608}
LABELS = {
    "p63_i920": (2235960, 5885280),
    "p63_i921": (2423880, 7298639),
    "p63_i922": (2064240, 8049600),
    "p63_i923": (1582560, 8845560),
}
OLD_LABEL_WIDTH = 0.14772
NEW_LABEL_WIDTH = 0.2286  # 72 pt / 315 pt base element width
LABEL_SCALE_Y = 0.3054
PIXELS_PER_POINT = 2134 / 1024
# Centers are measured directly from the R189 Google render and exact Fall PDF.
WIP_BULLET_CENTERS = ((136.5, 396.5), (178.5, 577.5), (178.5, 751.5))
SOURCE_BULLET_CENTERS = ((150.0, 401.5), (192.0, 593.5), (192.0, 789.5))
MASK_SIZE_PX = 40
DOT_SIZE_PT = 9.0


def text_style(object_id: str, start: int, end: int, style: dict,
               fields: str) -> dict:
    return {"updateTextStyle": {
        "objectId": object_id,
        "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                      "endIndex": end},
        "style": style,
        "fields": fields,
    }}


def build_requests() -> list[dict]:
    req: list[dict] = []
    req.append({"updateTextStyle": {
        "objectId": TITLE, "textRange": {"type": "ALL"},
        "style": {"fontFamily": "Source Sans Pro",
                  "fontSize": {"magnitude": 59, "unit": "PT"}},
        "fields": "fontFamily,fontSize",
    }})
    req.append({"updateTextStyle": {
        "objectId": BODY, "textRange": {"type": "ALL"},
        "style": {"fontFamily": "Source Sans Pro"},
        "fields": "fontFamily",
    }})
    # First set each complete paragraph to 45% size so Google preserves the
    # original small bullet glyph. Restore only text-run ranges, excluding the
    # final paragraph newline, to avoid enlarging the bullet again.
    for start, end in PARAGRAPH_RANGES:
        req.append(text_style(BODY, start, end,
            {"fontSize": {"magnitude": 16.2, "unit": "PT"}}, "fontSize"))
    for start, end, size in BODY_TEXT_RANGES:
        req.append(text_style(BODY, start, end,
            {"fontFamily": "Source Sans Pro",
             "fontSize": {"magnitude": size, "unit": "PT"}},
            "fontFamily,fontSize"))
    # Restore source emphasis after the font-family updates.
    for start, end in BOLD_RANGES:
        req.append(text_style(BODY, start, end, {"bold": True}, "bold"))
    req.append(text_style(BODY, 22, 39,
        {"foregroundColor": {"opaqueColor": {"rgbColor": BLUE}}},
        "foregroundColor"))
    req.append(text_style(BODY, 256, 261,
        {"foregroundColor": {"opaqueColor": {"rgbColor": PURPLE}}},
        "foregroundColor"))
    req.append(text_style(BODY, 241, 244,
        {"foregroundColor": {"opaqueColor": {"rgbColor": BLACK}}},
        "foregroundColor"))

    for object_id, (x, y) in LABELS.items():
        req.append({"updateTextStyle": {
            "objectId": object_id, "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "fontSize": {"magnitude": 28, "unit": "PT"},
                      "bold": True},
            "fields": "fontFamily,fontSize,bold",
        }})
        req.append(text_style(object_id, 1, 2,
            {"baselineOffset": "SUBSCRIPT"}, "baselineOffset"))
        req.append({"updatePageElementTransform": {
            "objectId": object_id,
            "applyMode": "ABSOLUTE",
            "transform": {
                "scaleX": NEW_LABEL_WIDTH,
                "scaleY": LABEL_SCALE_Y,
                "translateX": x - 121320,
                "translateY": y,
                "unit": "EMU",
            },
        }})
    return req


def bullet_marker_requests() -> list[dict]:
    """Cover imported oversized glyphs and add source-sized editable circles."""
    requests: list[dict] = []
    # Google's import drops the white source outline around this word, leaving
    # it invisible on the white background; keep the editable word readable.
    requests.append(text_style(BODY, 241, 244,
        {"foregroundColor": {"opaqueColor": {"rgbColor": BLACK}}},
        "foregroundColor"))
    mask_size = MASK_SIZE_PX / PIXELS_PER_POINT
    for i, ((old_x, old_y), (src_x, src_y)) in enumerate(
            zip(WIP_BULLET_CENTERS, SOURCE_BULLET_CENTERS), start=1):
        mask_id = f"r189b250mask{i}"
        dot_id = f"r189b250dot{i}"
        requests.append({"createShape": {
            "objectId": mask_id,
            "shapeType": "RECTANGLE",
            "elementProperties": {
                "pageObjectId": SLIDE,
                "size": {"width": {"magnitude": mask_size, "unit": "PT"},
                         "height": {"magnitude": mask_size, "unit": "PT"}},
                "transform": {"scaleX": 1, "scaleY": 1,
                              "translateX": old_x / PIXELS_PER_POINT - mask_size / 2,
                              "translateY": old_y / PIXELS_PER_POINT - mask_size / 2,
                              "unit": "PT"},
            },
        }})
        requests.append({"updateShapeProperties": {
            "objectId": mask_id,
            "shapeProperties": {
                "shapeBackgroundFill": {"solidFill": {
                    "color": {"rgbColor": {"red": 1, "green": 1, "blue": 1}},
                    "alpha": 1}},
                "outline": {"propertyState": "NOT_RENDERED"},
            },
            "fields": "shapeBackgroundFill,outline.propertyState",
        }})
        requests.append({"createShape": {
            "objectId": dot_id,
            "shapeType": "ELLIPSE",
            "elementProperties": {
                "pageObjectId": SLIDE,
                "size": {"width": {"magnitude": DOT_SIZE_PT, "unit": "PT"},
                         "height": {"magnitude": DOT_SIZE_PT, "unit": "PT"}},
                "transform": {"scaleX": 1, "scaleY": 1,
                              "translateX": src_x / PIXELS_PER_POINT - DOT_SIZE_PT / 2,
                              "translateY": src_y / PIXELS_PER_POINT - DOT_SIZE_PT / 2,
                              "unit": "PT"},
            },
        }})
        requests.append({"updateShapeProperties": {
            "objectId": dot_id,
            "shapeProperties": {
                "shapeBackgroundFill": {"solidFill": {
                    "color": {"rgbColor": BLACK}, "alpha": 1}},
                "outline": {"propertyState": "NOT_RENDERED"},
            },
            "fields": "shapeBackgroundFill,outline.propertyState",
        }})
    return requests


if __name__ == "__main__":
    parser = __import__("argparse").ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("content", "bullet-markers"))
    phase = parser.parse_args().phase
    requests = build_requests() if phase == "content" else bullet_marker_requests()
    print(json.dumps({"presentationId": PRESENTATION_ID, "slideObjectId": SLIDE,
                      "phase": phase, "requests": requests}, indent=2))
