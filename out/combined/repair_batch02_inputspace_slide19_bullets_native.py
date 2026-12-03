#!/usr/bin/env python3
"""Emit the final editable bullet repair for Batch 2 outputs 226–231.

Measured against exact Fall PDF page 19 and the current Google export at
150 dpi. The repair removes native paragraph bullets, restores source-aligned
text indents, and adds editable black ellipse markers at source-measured
positions. Text, table, and other slide objects remain editable. This script
only emits Slides API requests; it makes no Drive calls.

The output is a one-time repair request set. Before applying it, recheck the
presentation revision and slide IDs, then use requiredRevisionId. Read back
all six slides, export a fresh Google PDF, and inspect every state against the
exact source. Do not rerun on already repaired slides because its createShape
IDs already exist.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
PIXELS_PER_POINT = 2134 / 1024
DOT_SIZE_PT = 9.2

# Output 226–230 are retained Round 184 clones; output 231 is source p59.
SLIDES = tuple((output, f"r184o{output}") for output in range(226, 231)) + ((231, "p59"),)

# Marker index, source center (px), first visible state.
MARKERS = (
    (1, (149.5, 457.5), 1),  # first top-level bullet
    (2, (206.5, 656.0), 2),  # nested b1
    (3, (206.5, 731.0), 3),  # nested b2
    (4, (206.5, 806.0), 4),  # nested b3
    (5, (150.5, 913.0), 5),  # second top-level bullet
)


def pt(px: float) -> float:
    return px / PIXELS_PER_POINT


def create_marker_requests(output: int, slide_id: str, marker_index: int,
                           source_center: tuple[float, float]) -> list[dict]:
    dot_id = f"r288b{output}dot{marker_index}"
    cx, cy = (pt(v) for v in source_center)
    return [{"createShape": {
        "objectId": dot_id,
        "shapeType": "ELLIPSE",
        "elementProperties": {
            "pageObjectId": slide_id,
            "size": {"width": {"magnitude": DOT_SIZE_PT, "unit": "PT"},
                     "height": {"magnitude": DOT_SIZE_PT, "unit": "PT"}},
            "transform": {"scaleX": 1, "scaleY": 1,
                          "translateX": cx - DOT_SIZE_PT / 2,
                          "translateY": cy - DOT_SIZE_PT / 2,
                          "unit": "PT"},
        },
    }}, {"updateShapeProperties": {
        "objectId": dot_id,
        "shapeProperties": {
            "shapeBackgroundFill": {"solidFill": {
                "color": {"rgbColor": {"red": 0, "green": 0, "blue": 0}},
                "alpha": 1,
            }},
            "outline": {"propertyState": "NOT_RENDERED"},
        },
        "fields": "shapeBackgroundFill,outline.propertyState",
    }}]


def repair_requests() -> list[dict]:
    """Remove native bullets, align text, then add editable source-sized dots."""
    requests: list[dict] = []
    paragraphs = ((0, 97, 21.26), (97, 121, 50.26), (121, 145, 50.26),
                  (145, 169, 50.26), (169, 224, 21.26))
    available_end = {226: 97, 227: 121, 228: 145, 229: 169, 230: 224, 231: 273}
    for output, slide_id in SLIDES:
        body_id = f"{slide_id}_i659"
        state_end = available_end[output]
        for start, end, first_indent in paragraphs:
            if end > state_end:
                continue
            requests.append({"deleteParagraphBullets": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
            }})
            requests.append({"updateParagraphStyle": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                "style": {"indentFirstLine": {"magnitude": first_indent, "unit": "PT"}},
                "fields": "indentFirstLine",
            }})
            for marker_index, source_center, first_state in MARKERS:
                if output - 225 < first_state:
                    continue
                if paragraphs[marker_index - 1][1] != end:
                    continue
                requests.extend(create_marker_requests(output, slide_id, marker_index, source_center))
        if output == 231:
            # The formula is not a list item; import left an unintended bullet.
            requests.append({"deleteParagraphBullets": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 224, "endIndex": 273},
            }})
    return requests


if __name__ == "__main__":
    requests = repair_requests()
    print(json.dumps({"presentationId": PRESENTATION_ID,
                      "outputs": [output for output, _ in SLIDES],
                      "phase": "final-editable-bullet-repair", "requests": requests}, separators=(",", ":")))
