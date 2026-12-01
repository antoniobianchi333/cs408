#!/usr/bin/env python3
"""Emit the Round 160 native bullet repair for Batch 2 slide 45.

Outputs 314–319 / Fall PDF page 45 use six cumulative editable states. At 150
dpi, exact-source bullet centers are measured below and each marker is about
20×21 px. In Google Slides, imported text bullets remained too small and too
far right after font-size repair, so this generator removes those list markers
and creates 9 pt editable ellipse markers at the measured source positions.
Paragraph text, emphasis, colors, and notes remain editable.

Use the live presentation revision as requiredRevisionId. Read back all six
slides, export a fresh Google PDF, and compare WIP pages 123–128 with exact
Fall PDF page 45 before closing the focused review.
"""

from __future__ import annotations

import argparse
import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EMU_PER_PIXEL = 6_096  # 150 dpi on the 13004800 × 9753600 EMU slide.
BULLET_DIAMETER = 114_300  # 9 pt; about 19 px at 150 dpi.
BULLET_CENTERS_PX = {
    "pwc": (177.0, 487.5),
    "tuple": (277.0, 769.5),
    "hypothesis": (177.0, 883.5),
    "all_pairs": (177.0, 1185.5),
    "standard": (177.0, 1300.5),
    "os_browser": (219.0, 1394.5),
}
STATE_BULLETS = {
    "r159o314": ("pwc",),
    "r159o315": ("pwc", "tuple"),
    "r159o316": ("pwc", "tuple", "hypothesis"),
    "r159o317": ("pwc", "tuple", "hypothesis", "all_pairs"),
    "r159o318": ("pwc", "tuple", "hypothesis", "all_pairs", "standard"),
    "p85": ("pwc", "tuple", "hypothesis", "all_pairs", "standard", "os_browser"),
}
BODY_IDS = {slide_id: ("p85_i1555" if slide_id == "p85" else f"{slide_id}body") for slide_id in STATE_BULLETS}
PARAGRAPH_RANGES = {
    "pwc": (0, 155, 9.38),
    "tuple": (155, 222, 57.37),
    "hypothesis": (222, 334, 9.38),
    "all_pairs": (334, 369, 9.38),
    "standard": (369, 421, 9.38),
    "os_browser": (421, 461, 25.0),
}


def paragraph_indent_request(body_id: str, start: int, end: int, indent_pt: float) -> dict:
    return {"updateParagraphStyle": {
        "objectId": body_id,
        "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
        "style": {
            "indentStart": {"magnitude": indent_pt, "unit": "PT"},
            "indentFirstLine": {"magnitude": indent_pt, "unit": "PT"},
        },
        "fields": "indentStart,indentFirstLine",
    }}


def build_requests() -> list[dict]:
    requests: list[dict] = []
    for slide_id, bullets in STATE_BULLETS.items():
        body_id = BODY_IDS[slide_id]
        requests.append({"deleteParagraphBullets": {"objectId": body_id, "textRange": {"type": "ALL"}}})
        for bullet_name in bullets:
            start, end, indent_pt = PARAGRAPH_RANGES[bullet_name]
            # Deleting native list markers preserves list nesting by adding
            # indentation. Set the measured source inset explicitly so body
            # text stays aligned while the replacement ellipse uses absolute
            # source coordinates.
            requests.append(paragraph_indent_request(body_id, start, end, indent_pt))
            center_x, center_y = BULLET_CENTERS_PX[bullet_name]
            object_id = f"b2r160_{slide_id}_{bullet_name}"
            requests.append({"createShape": {
                "objectId": object_id,
                "shapeType": "ELLIPSE",
                "elementProperties": {
                    "pageObjectId": slide_id,
                    "size": {"width": {"magnitude": BULLET_DIAMETER, "unit": "EMU"},
                             "height": {"magnitude": BULLET_DIAMETER, "unit": "EMU"}},
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": round(center_x * EMU_PER_PIXEL - BULLET_DIAMETER / 2),
                        "translateY": round(center_y * EMU_PER_PIXEL - BULLET_DIAMETER / 2),
                        "unit": "EMU",
                    },
                },
            }})
            requests.append({"updateShapeProperties": {
                "objectId": object_id,
                "shapeProperties": {
                    "shapeBackgroundFill": {"solidFill": {"color": {"rgbColor": {"red": 0, "green": 0, "blue": 0}}}},
                    "outline": {"propertyState": "NOT_RENDERED"},
                },
                "fields": "shapeBackgroundFill,outline",
            }})
    return requests


def build_alignment_requests() -> list[dict]:
    requests: list[dict] = []
    for slide_id, bullets in STATE_BULLETS.items():
        body_id = BODY_IDS[slide_id]
        for bullet_name in bullets:
            start, end, indent_pt = PARAGRAPH_RANGES[bullet_name]
            requests.append(paragraph_indent_request(body_id, start, end, indent_pt))
    return requests


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("repair", "align-text"), default="repair")
    args = parser.parse_args()
    payload = build_requests() if args.phase == "repair" else build_alignment_requests()
    print(json.dumps(payload, ensure_ascii=False, separators=(",", ":")))
