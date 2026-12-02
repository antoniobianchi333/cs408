#!/usr/bin/env python3
"""Generate native layering repairs for Test Anatomy outputs 42–45.

The source pages are static complete states. Their imported full-page anatomy
images cover the editable titles and are too dark compared with Fall PDF pages
11–14. Send each image behind a 0.80-alpha white wash and bring the mapped
editable source objects back to the foreground. The final p16 also includes an
editable blue callout shape/text and a copied code block, both kept in the
foreground. This generator makes no Drive calls.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDES = {
    "p13": {"image": "p13_i421", "foreground": ["p13_i419", "p13_i422", "p13_i423", "p13_i424", "p13_i425"]},
    "p14": {"image": "p14_i428", "foreground": ["p14_i426", "p14_i429", "p14_i430", "p14_i431", "p14_i432"]},
    "p15": {"image": "p15_i435", "foreground": ["p15_i433", "p15_i436", "p15_i437", "p15_i438", "p15_i439"]},
    "p16": {"image": "p16_i442", "foreground": ["p16_i440", "p16_i443", "p16_i444", "p16_i445", "p16_i446", "p16_i447", "p16_i448", "p16_i449"]},
}


def requests() -> list[dict]:
    result=[]
    for slide, data in SLIDES.items():
        wash=f"{slide}_wash"
        result.extend([
            {"updatePageElementsZOrder": {
                "pageElementObjectIds": [data["image"]], "operation": "SEND_TO_BACK"}},
            {"createShape": {
                "objectId": wash,
                "shapeType": "RECTANGLE",
                "elementProperties": {
                    "pageObjectId": slide,
                    "size": {"width": {"magnitude": 13004800, "unit": "EMU"},
                             "height": {"magnitude": 9753600, "unit": "EMU"}},
                    "transform": {"scaleX": 1, "scaleY": 1,
                                  "translateX": 0, "translateY": 0, "unit": "EMU"},
                },
            }},
            {"updateShapeProperties": {
                "objectId": wash,
                "shapeProperties": {
                    "shapeBackgroundFill": {"solidFill": {
                        "color": {"rgbColor": {"red": 1, "green": 1, "blue": 1}},
                        "alpha": 0.80,
                    }},
                    "outline": {"propertyState": "NOT_RENDERED"},
                },
                "fields": "shapeBackgroundFill.solidFill,outline",
            }},
            {"updatePageElementsZOrder": {
                "pageElementObjectIds": data["foreground"], "operation": "BRING_TO_FRONT"}},
        ])
    return result


if __name__ == "__main__":
    print(json.dumps({"presentationId": PRESENTATION_ID,
                      "outputs": [42, 43, 44, 45],
                      "requests": requests()}, ensure_ascii=False, indent=2))
