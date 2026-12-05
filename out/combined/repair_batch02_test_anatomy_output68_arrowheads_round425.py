#!/usr/bin/env python3
"""Add editable native arrowhead triangles matching source page 23 geometry."""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "kUiuAbJZYlRyUg"
SLIDE_ID = "p25"
EMU_PER_PT = 12700

# Vertices measured from the exact Fall PDF page 23 SVG. Each tuple is
# (objectId, tip, left base corner, right base corner), in PDF points.
ARROWS = [
    (
        "r425_o68_head1",
        (812.148438, 320.050781),
        (807.680000, 303.050000),
        (824.875000, 308.011719),
    ),
    (
        "r425_o68_head2",
        (811.910156, 480.125000),
        (807.450000, 463.190000),
        (824.453125, 467.894531),
    ),
]
SHAPE_WIDTH_PT = 18.0
SHAPE_HEIGHT_PT = 17.5


def make_shape_requests(object_id: str, tip: tuple[float, float], left: tuple[float, float], right: tuple[float, float]) -> list[dict]:
    width = SHAPE_WIDTH_PT
    height = SHAPE_HEIGHT_PT
    sx = (right[0] - left[0]) / width
    shy = (right[1] - left[1]) / width
    tx = tip[0] - sx * width / 2
    ty = tip[1] - shy * width / 2
    shx = (left[0] - tx) / height
    sy = (left[1] - ty) / height
    return [
        {
            "createShape": {
                "objectId": object_id,
                "shapeType": "TRIANGLE",
                "elementProperties": {
                    "pageObjectId": SLIDE_ID,
                    "size": {
                        "width": {"magnitude": width * EMU_PER_PT, "unit": "EMU"},
                        "height": {"magnitude": height * EMU_PER_PT, "unit": "EMU"},
                    },
                    "transform": {
                        "scaleX": sx,
                        "scaleY": sy,
                        "shearX": shx,
                        "shearY": shy,
                        "translateX": tx * EMU_PER_PT,
                        "translateY": ty * EMU_PER_PT,
                        "unit": "EMU",
                    },
                },
            }
        },
        {
            "updateShapeProperties": {
                "objectId": object_id,
                "shapeProperties": {
                    "shapeBackgroundFill": {
                        "solidFill": {"color": {"rgbColor": {"red": 0, "green": 0, "blue": 0}}, "alpha": 1}
                    },
                    "outline": {"propertyState": "NOT_RENDERED"},
                },
                "fields": "shapeBackgroundFill.solidFill.color,shapeBackgroundFill.solidFill.alpha,outline.propertyState",
            }
        },
    ]


def build_requests() -> list[dict]:
    requests: list[dict] = []
    for object_id, tip, left, right in ARROWS:
        requests.extend(make_shape_requests(object_id, tip, left, right))
    return requests


if __name__ == "__main__":
    print(
        json.dumps(
            {
                "presentationId": PRESENTATION_ID,
                "expectedRevision": EXPECTED_REVISION,
                "outputSlide": 68,
                "sourceSlide": 24,
                "sourcePdf": "slides/f26-pdfs/03-408st-Test-Anatomy.pdf",
                "sourcePdfPage": 23,
                "slideObjectId": SLIDE_ID,
                "createdArrowheadIds": [arrow[0] for arrow in ARROWS],
                "requests": build_requests(),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
