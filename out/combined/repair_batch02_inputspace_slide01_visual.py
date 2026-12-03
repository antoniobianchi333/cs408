#!/usr/bin/env python3
"""Restore the source title panel and z-order on Batch 2 output 109.

The native title text is editable in p41_i158 but imported as transparent text
behind the photo. The source title is a translucent brown block with pale
Bebas Neue small caps. This generator restores that panel and brings its native
text forward over the photo. Apply with a fresh revision guard and compare the
result to Fall Input Space PDF page 1.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p41"
TITLE_ID = "p41_i158"


def repair_requests() -> list[dict]:
    return [
        {
            "updateShapeProperties": {
                "objectId": TITLE_ID,
                "shapeProperties": {
                    "shapeBackgroundFill": {
                        "solidFill": {
                            "color": {"rgbColor": {
                                "red": 0.5019608,
                                "green": 0.33333334,
                                "blue": 0.2509804,
                            }},
                            "alpha": 0.7607843,
                        }
                    },
                    "contentAlignment": "TOP",
                },
                "fields": "shapeBackgroundFill,contentAlignment",
            }
        },
        {
            "updatePageElementsZOrder": {
                "pageElementObjectIds": [TITLE_ID],
                "operation": "BRING_TO_FRONT",
            }
        },
    ]


def title_layout_requests() -> list[dict]:
    return [
        {"insertText": {
            "objectId": TITLE_ID,
            "insertionIndex": 12,
            "text": "\n",
        }},
        {"updateParagraphStyle": {
            "objectId": TITLE_ID,
            "textRange": {"type": "ALL"},
            "style": {
                "alignment": "START",
                "indentStart": {"magnitude": 50, "unit": "PT"},
                "indentFirstLine": {"magnitude": 50, "unit": "PT"},
                "lineSpacing": 80,
            },
            "fields": "alignment,indentStart,indentFirstLine,lineSpacing",
        }},
        *[{
            "updateTextStyle": {
                "objectId": TITLE_ID,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                              "endIndex": end},
                "style": {
                    "fontFamily": "Bebas Neue",
                    "fontSize": {"magnitude": 97, "unit": "PT"},
                    "smallCaps": True,
                    "foregroundColor": {"opaqueColor": {"rgbColor": {
                        "red": 0.95686275,
                        "green": 0.9411765,
                        "blue": 0.8980392,
                    }}},
                },
                "fields": "fontFamily,fontSize,smallCaps,foregroundColor",
            }
        } for start, end in ((0, 12), (13, 25))],
    ]


def body_layout_requests() -> list[dict]:
    panel_id = "p41_r269_body_panel"
    return [
        {"createShape": {
            "objectId": panel_id,
            "shapeType": "RECTANGLE",
            "elementProperties": {
                "pageObjectId": SLIDE_ID,
                "size": {
                    "width": {"magnitude": 7_680_960, "unit": "EMU"},
                    "height": {"magnitude": 2_316_480, "unit": "EMU"},
                },
                "transform": {
                    "scaleX": 1,
                    "scaleY": 1,
                    "translateX": 1_478_280,
                    "translateY": 6_637_020,
                    "unit": "EMU",
                },
            },
        }},
        {"updateShapeProperties": {
            "objectId": panel_id,
            "shapeProperties": {
                "shapeBackgroundFill": {"solidFill": {
                    "color": {"rgbColor": {
                        "red": 0.5019608,
                        "green": 0.33333334,
                        "blue": 0.2509804,
                    }},
                    "alpha": 0.7607843,
                }},
                "outline": {"propertyState": "NOT_RENDERED"},
            },
            "fields": "shapeBackgroundFill,outline",
        }},
        {"updatePageElementsZOrder": {
            "pageElementObjectIds": [panel_id],
            "operation": "BRING_TO_FRONT",
        }},
        {"updateShapeProperties": {
            "objectId": "p41_i161",
            "shapeProperties": {"shapeBackgroundFill": {
                "propertyState": "NOT_RENDERED",
            }},
            "fields": "shapeBackgroundFill",
        }},
        {"updatePageElementTransform": {
            "objectId": "p41_i161",
            "applyMode": "ABSOLUTE",
            "transform": {
                "scaleX": 2.5608,
                "scaleY": 1.48332,
                "translateX": 1_474_560,
                "translateY": 6_508_310,
                "unit": "EMU",
            },
        }},
        {"updateParagraphStyle": {
            "objectId": "p41_i161",
            "textRange": {"type": "ALL"},
            "style": {"lineSpacing": 97},
            "fields": "lineSpacing",
        }},
        {"updatePageElementsZOrder": {
            "pageElementObjectIds": ["p41_i161"],
            "operation": "BRING_TO_FRONT",
        }},
    ]


def title_position_requests() -> list[dict]:
    return [
        {"deleteText": {
            "objectId": TITLE_ID,
            "textRange": {"type": "FIXED_RANGE", "startIndex": 11,
                          "endIndex": 12},
        }},
        {"updateParagraphStyle": {
            "objectId": TITLE_ID,
            "textRange": {"type": "FIXED_RANGE", "startIndex": 0,
                          "endIndex": 12},
            "style": {
                "indentStart": {"magnitude": 64.4, "unit": "PT"},
                "indentFirstLine": {"magnitude": 64.4, "unit": "PT"},
                "spaceAbove": {"magnitude": 26, "unit": "PT"},
                "lineSpacing": 77,
            },
            "fields": "indentStart,indentFirstLine,spaceAbove,lineSpacing",
        }},
        {"updateParagraphStyle": {
            "objectId": TITLE_ID,
            "textRange": {"type": "FIXED_RANGE", "startIndex": 12,
                          "endIndex": 25},
            "style": {
                "indentStart": {"magnitude": 55.9, "unit": "PT"},
                "indentFirstLine": {"magnitude": 55.9, "unit": "PT"},
                "spaceAbove": {"magnitude": 0, "unit": "PT"},
                "lineSpacing": 77,
            },
            "fields": "indentStart,indentFirstLine,spaceAbove,lineSpacing",
        }},
    ]


def title_final_requests() -> list[dict]:
    panel_id = "p41_r269_title_panel"
    return [
        {"createShape": {
            "objectId": panel_id,
            "shapeType": "RECTANGLE",
            "elementProperties": {
                "pageObjectId": SLIDE_ID,
                "size": {
                    "width": {"magnitude": 5_732_280, "unit": "EMU"},
                    "height": {"magnitude": 2_865_960, "unit": "EMU"},
                },
                "transform": {
                    "scaleX": 1,
                    "scaleY": 1,
                    "translateX": 466_920,
                    "translateY": 277_920,
                    "unit": "EMU",
                },
            },
        }},
        {"updateShapeProperties": {
            "objectId": panel_id,
            "shapeProperties": {
                "shapeBackgroundFill": {"solidFill": {
                    "color": {"rgbColor": {
                        "red": 0.5019608,
                        "green": 0.33333334,
                        "blue": 0.2509804,
                    }},
                    "alpha": 0.7607843,
                }},
                "outline": {"propertyState": "NOT_RENDERED"},
            },
            "fields": "shapeBackgroundFill,outline",
        }},
        {"updateShapeProperties": {
            "objectId": TITLE_ID,
            "shapeProperties": {"shapeBackgroundFill": {
                "propertyState": "NOT_RENDERED",
            }},
            "fields": "shapeBackgroundFill",
        }},
        {"updatePageElementTransform": {
            "objectId": TITLE_ID,
            "applyMode": "ABSOLUTE",
            "transform": {
                "scaleX": 1.91076,
                "scaleY": 0.95532,
                "translateX": 466_920,
                "translateY": 646_220,
                "unit": "EMU",
            },
        }},
        *[{
            "updateParagraphStyle": {
                "objectId": TITLE_ID,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                              "endIndex": end},
                "style": {"spaceAbove": {"magnitude": 0, "unit": "PT"}},
                "fields": "spaceAbove",
            }
        } for start, end in ((0, 12), (12, 25))],
        {"updatePageElementsZOrder": {
            "pageElementObjectIds": [panel_id],
            "operation": "BRING_TO_FRONT",
        }},
        {"updatePageElementsZOrder": {
            "pageElementObjectIds": [TITLE_ID],
            "operation": "BRING_TO_FRONT",
        }},
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("repair", "title-layout", "body-layout",
                                         "title-position", "title-final"))
    args = parser.parse_args()
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "slideObjectId": SLIDE_ID,
        "phase": args.phase,
        "expectedOutputSlide": 109,
        "requests": (repair_requests() if args.phase == "repair" else
                     title_layout_requests() if args.phase == "title-layout" else
                     body_layout_requests() if args.phase == "body-layout" else
                     title_position_requests() if args.phase == "title-position" else
                     title_final_requests()),
    }, indent=2))


if __name__ == "__main__":
    main()
