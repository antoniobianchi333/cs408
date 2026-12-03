#!/usr/bin/env python3
"""Separate the editable source-colored panel from its editable headline.

The native headline box includes a small renderer-specific inset that remained
after line-spacing repair. This request set retains the brown panel as a native
rectangle, makes the headline box transparent, and shifts only the editable text
box upward so its three Roboto Condensed lines align with exact Fall PDF page 1.
Export and inspect Google WIP output 2 after applying this revision-guarded set.
"""

import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "ctrrBs_A1-ZPjQ"
SLIDE_ID = "p2"
TEXT_BOX_ID = "p2_i238"
PANEL_ID = "p2_i238_panel_r310"
PANEL_SIZE = {
    "width": {"magnitude": 3_000_000, "unit": "EMU"},
    "height": {"magnitude": 3_000_000, "unit": "EMU"},
}
PANEL_TRANSFORM = {
    "scaleX": 2.1674,
    "scaleY": 0.7705,
    "translateX": 5_951_520,
    "translateY": 909_720,
    "unit": "EMU",
}
SOURCE_BROWN = {"red": 0.5019608, "green": 0.33333334, "blue": 0.2509804}


def build_requests() -> list[dict[str, object]]:
    return [
        {
            "updateShapeProperties": {
                "objectId": TEXT_BOX_ID,
                "shapeProperties": {
                    "shapeBackgroundFill": {"solidFill": {"alpha": 0}}
                },
                "fields": "shapeBackgroundFill.solidFill.alpha",
            }
        },
        {
            "createShape": {
                "objectId": PANEL_ID,
                "shapeType": "RECTANGLE",
                "elementProperties": {
                    "pageObjectId": SLIDE_ID,
                    "size": PANEL_SIZE,
                    "transform": PANEL_TRANSFORM,
                },
            }
        },
        {
            "updateShapeProperties": {
                "objectId": PANEL_ID,
                "shapeProperties": {
                    "shapeBackgroundFill": {
                        "solidFill": {"color": {"rgbColor": SOURCE_BROWN}, "alpha": 0.7607843}
                    },
                    "outline": {"propertyState": "NOT_RENDERED"},
                },
                "fields": "shapeBackgroundFill.solidFill.color,shapeBackgroundFill.solidFill.alpha,outline.propertyState",
            }
        },
        {
            "updatePageElementTransform": {
                "objectId": TEXT_BOX_ID,
                "applyMode": "ABSOLUTE",
                "transform": {
                    **PANEL_TRANSFORM,
                    "translateY": 839_870,
                },
            }
        },
        {"updatePageElementsZOrder": {"pageElementObjectIds": [TEXT_BOX_ID], "operation": "BRING_TO_FRONT"}},
    ]


if __name__ == "__main__":
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "expectedRevisionId": EXPECTED_REVISION,
        "slideId": SLIDE_ID,
        "textBoxId": TEXT_BOX_ID,
        "panelId": PANEL_ID,
        "panelGeometryPt": {"x": 468.625, "y": 71.633, "width": 511.992, "height": 182.0079},
        "textBoxShiftUpPt": 5.5,
        "requests": build_requests(),
    }, indent=2))
