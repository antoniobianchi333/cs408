#!/usr/bin/env python3
"""Restore source-green second-level bullets as editable native circles."""
from __future__ import annotations
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p25"
EXPECTED_REVISION = "zR0hk6jjNIWGAw"
EMU_PER_PT = 12700
CIRCLE_PT = 9.2
GREEN = {"red": 77 / 255, "green": 102 / 255, "blue": 0}
SUBLISTS = (
    ("r254_s24_driver_sub1", 269.5),
    ("r254_s24_driver_sub2", 318.5),
    ("r254_s24_stub_sub1", 481.0),
    ("r254_s24_stub_sub2", 568.0),
    ("r254_s24_stub_sub3", 618.5),
)


def bullet_circle(object_id: str, top_pt: float) -> dict:
    return {"createShape": {
        "objectId": object_id,
        "shapeType": "ELLIPSE",
        "elementProperties": {
            "pageObjectId": SLIDE_ID,
            "size": {"width": {"magnitude": CIRCLE_PT * EMU_PER_PT, "unit": "EMU"},
                     "height": {"magnitude": CIRCLE_PT * EMU_PER_PT, "unit": "EMU"}},
            "transform": {"scaleX": 1, "scaleY": 1,
                          "translateX": 96.14 * EMU_PER_PT,
                          "translateY": top_pt * EMU_PER_PT, "unit": "EMU"},
        },
    }}


def build_requests() -> list[dict]:
    requests: list[dict] = []
    for index, (text_id, top_pt) in enumerate(SUBLISTS, 1):
        requests.append({"deleteParagraphBullets": {
            "objectId": text_id, "textRange": {"type": "ALL"},
        }})
        requests.append({"updateParagraphStyle": {
            "objectId": text_id, "textRange": {"type": "ALL"},
            "style": {"indentStart": {"magnitude": 11.6, "unit": "PT"},
                      "indentFirstLine": {"magnitude": 11.6, "unit": "PT"}},
            "fields": "indentStart,indentFirstLine",
        }})
        oid = f"r254_s24_green_bullet{index}"
        requests.append(bullet_circle(oid, top_pt))
        requests.append({"updateShapeProperties": {
            "objectId": oid,
            "shapeProperties": {
                "shapeBackgroundFill": {"solidFill": {"color": {"rgbColor": GREEN}, "alpha": 1}},
                "outline": {"propertyState": "NOT_RENDERED"},
            },
            "fields": "shapeBackgroundFill.solidFill.color,shapeBackgroundFill.solidFill.alpha,outline.propertyState",
        }})
    return requests


if __name__ == "__main__":
    print(json.dumps({"presentationId": PRESENTATION_ID,
                      "slideObjectId": SLIDE_ID,
                      "expectedRevision": EXPECTED_REVISION,
                      "outputSlide": 68, "sourceSlideOrder": 24,
                      "sourcePdfPage": 23, "speakerNotesFontPt": 9,
                      "requests": build_requests()}, ensure_ascii=False))
