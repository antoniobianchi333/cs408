#!/usr/bin/env python3
"""Repair Test Anatomy source slide 31 / Batch 2 output 91 in native Slides.

The Keynote source has one static content state and a 2-second Magic Move
transition. Keep one animation-free output. This request generator repairs the
editable title/image layering, faded anatomy image, callout, and citation on
the live WIP slide p32. Read the current Slides revision before applying its
requests, then export and compare WIP page 91 with exact Fall PDF page 30.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p32"
TITLE_ID = "p32_i544"
IMAGES = ("p32_i546", "p32_i553")
BODY_ID = "p32_i547"
CALLOUT_CARD_ID = "p32_i548"
CALLOUT_TEXT_ID = "p32_i549"
PERCENT_ID = "p32_i551"
CITATION_ID = "p32_i552"
REFERENCE_NUMBER_ID = "r261_p32_reference_number"
WASH_ID = "r261_p32_visual_wash"
CALLOUT_TEXT = "of faults are\nintegration-related³"


def visual_requests() -> list[dict]:
    return [
        {"updatePageElementsZOrder": {
            "pageElementObjectIds": list(IMAGES), "operation": "SEND_TO_BACK"}},
        {"createShape": {
            "objectId": WASH_ID,
            "shapeType": "RECTANGLE",
            "elementProperties": {
                "pageObjectId": SLIDE_ID,
                "size": {"width": {"magnitude": 3000000, "unit": "EMU"},
                         "height": {"magnitude": 3000000, "unit": "EMU"}},
                "transform": {"scaleX": 4.3349, "scaleY": 3.2512,
                              "translateX": 0, "translateY": 0, "unit": "EMU"},
            },
        }},
        {"updateShapeProperties": {
            "objectId": WASH_ID,
            "shapeProperties": {
                "shapeBackgroundFill": {"solidFill": {
                    "color": {"rgbColor": {"red": 1, "green": 1, "blue": 1}},
                    "alpha": 0.80,
                }},
                "outline": {"propertyState": "NOT_RENDERED"},
            },
            "fields": "shapeBackgroundFill.solidFill,outline",
        }},
        {"updatePageElementTransform": {
            "objectId": TITLE_ID, "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 3.69996, "scaleY": 0.71964,
                          "translateX": 952560, "translateY": 254160,
                          "unit": "EMU"},
        }},
        {"updateTextStyle": {
            "objectId": TITLE_ID, "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "fontSize": {"magnitude": 60, "unit": "PT"}},
            "fields": "fontFamily,fontSize",
        }},
        {"updateParagraphStyle": {
            "objectId": TITLE_ID, "textRange": {"type": "ALL"},
            "style": {"alignment": "CENTER"}, "fields": "alignment",
        }},
        {"updateTextStyle": {
            "objectId": BODY_ID, "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "fontSize": {"magnitude": 36, "unit": "PT"}},
            "fields": "fontFamily,fontSize",
        }},
        *[{
            "updateTextStyle": {
                "objectId": BODY_ID,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                              "endIndex": end},
                "style": {"bold": True}, "fields": "bold",
            }
        } for start, end in ((75, 93), (131, 146), (205, 214),
                             (245, 276), (277, 296))],
        {"deleteText": {
            "objectId": CALLOUT_TEXT_ID, "textRange": {"type": "ALL"}}},
        {"insertText": {
            "objectId": CALLOUT_TEXT_ID, "insertionIndex": 0,
            "text": CALLOUT_TEXT,
        }},
        {"updatePageElementTransform": {
            "objectId": CALLOUT_CARD_ID, "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 14.4, "scaleY": 14.4,
                          "shearX": 0, "shearY": 0,
                          "translateX": 3696840, "translateY": 6355440,
                          "unit": "EMU"},
        }},
        {"updatePageElementTransform": {
            "objectId": CALLOUT_TEXT_ID, "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 1.35, "scaleY": 0.38,
                          "shearX": 0.040, "shearY": -0.117,
                          "translateX": 6100000, "translateY": 7000000,
                          "unit": "EMU"},
        }},
        {"updateShapeProperties": {
            "objectId": CALLOUT_TEXT_ID,
            "shapeProperties": {"autofit": {"autofitType": "NONE"},
                                "contentAlignment": "MIDDLE"},
            "fields": "autofit.autofitType,contentAlignment",
        }},
        {"updateTextStyle": {
            "objectId": CALLOUT_TEXT_ID, "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "fontSize": {"magnitude": 36, "unit": "PT"},
                      "foregroundColor": {"opaqueColor": {"rgbColor": {
                          "red": 1, "green": 1, "blue": 1}}}},
            "fields": "fontFamily,fontSize,foregroundColor",
        }},
        {"updateParagraphStyle": {
            "objectId": CALLOUT_TEXT_ID, "textRange": {"type": "ALL"},
            "style": {"lineSpacing": 100, "alignment": "START"},
            "fields": "lineSpacing,alignment",
        }},
        {"updatePageElementTransform": {
            "objectId": PERCENT_ID, "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 0.78672, "scaleY": 0.89676,
                          "translateX": 3834000, "translateY": 7490880,
                          "unit": "EMU"},
        }},
        {"updateTextStyle": {
            "objectId": PERCENT_ID, "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "fontSize": {"magnitude": 88, "unit": "PT"},
                      "foregroundColor": {"opaqueColor": {"rgbColor": {
                          "red": 0.9411765, "green": 0.79607844,
                          "blue": 0.3372549}}}},
            "fields": "fontFamily,fontSize,foregroundColor",
        }},
        {"updateParagraphStyle": {
            "objectId": PERCENT_ID, "textRange": {"type": "ALL"},
            "style": {"alignment": "CENTER"}, "fields": "alignment",
        }},
        {"updatePageElementTransform": {
            "objectId": CITATION_ID, "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 3.30, "scaleY": 0.26,
                          "translateX": 370000, "translateY": 8620000,
                          "unit": "EMU"},
        }},
        {"updateTextStyle": {
            "objectId": CITATION_ID, "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "fontSize": {"magnitude": 18, "unit": "PT"}},
            "fields": "fontFamily,fontSize",
        }},
        {"updateTextStyle": {
            "objectId": CITATION_ID,
            "textRange": {"type": "FIXED_RANGE", "startIndex": 106,
                          "endIndex": 200},
            "style": {"italic": True}, "fields": "italic",
        }},
        # The source reference is numbered 3. Keynote's numbered-list marker
        # became 1. on import, and Slides cannot set a list's starting value.
        # Remove that marker and retain the source number as editable text.
        {"deleteParagraphBullets": {
            "objectId": CITATION_ID,
            "textRange": {"type": "ALL"},
        }},
        {"updateParagraphStyle": {
            "objectId": CITATION_ID,
            "textRange": {"type": "ALL"},
            "style": {"indentStart": {"magnitude": 30, "unit": "PT"},
                      "indentFirstLine": {"magnitude": 30, "unit": "PT"}},
            "fields": "indentStart,indentFirstLine",
        }},
        {"createShape": {
            "objectId": REFERENCE_NUMBER_ID,
            "shapeType": "TEXT_BOX",
            "elementProperties": {
                "pageObjectId": SLIDE_ID,
                "size": {"width": {"magnitude": 3000000, "unit": "EMU"},
                         "height": {"magnitude": 3000000, "unit": "EMU"}},
                "transform": {"scaleX": 0.09, "scaleY": 0.12,
                              "translateX": 355600, "translateY": 8915400,
                              "unit": "EMU"},
            },
        }},
        {"insertText": {"objectId": REFERENCE_NUMBER_ID,
                         "insertionIndex": 0, "text": "3."}},
        {"updateTextStyle": {
            "objectId": REFERENCE_NUMBER_ID,
            "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "fontSize": {"magnitude": 18, "unit": "PT"},
                      "foregroundColor": {"opaqueColor": {"rgbColor": {
                          "red": 0, "green": 0, "blue": 0}}}},
            "fields": "fontFamily,fontSize,foregroundColor",
        }},
        {"updatePageElementsZOrder": {
            "pageElementObjectIds": [TITLE_ID, CALLOUT_CARD_ID,
                                     CALLOUT_TEXT_ID, PERCENT_ID, BODY_ID,
                                     CITATION_ID, REFERENCE_NUMBER_ID],
            "operation": "BRING_TO_FRONT",
        }},
    ]


def citation_correction_requests() -> list[dict]:
    """Keep the explicit source citation number on one line at its source x/y."""
    return [
        {"updateParagraphStyle": {
            "objectId": CITATION_ID,
            "textRange": {"type": "ALL"},
            "style": {"indentStart": {"magnitude": 20.5, "unit": "PT"},
                      "indentFirstLine": {"magnitude": 20.5, "unit": "PT"}},
            "fields": "indentStart,indentFirstLine",
        }},
        {"updatePageElementTransform": {
            "objectId": REFERENCE_NUMBER_ID,
            "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 0.15, "scaleY": 0.12,
                          "translateX": 355600, "translateY": 8585200,
                          "unit": "EMU"},
        }},
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "phase", choices=("visual", "citation-correction", "source-wording-correction"))
    args = parser.parse_args()
    if args.phase == "visual":
        requests = visual_requests()
    elif args.phase == "citation-correction":
        requests = citation_correction_requests()
    else:
        # The exact source says “of faults are were integration-related³”,
        # with “are” struck through and “were” retained. Restore that
        # editable wording on the already-created native callout object.
        requests = [
            {"deleteText": {
                "objectId": CALLOUT_TEXT_ID,
                "textRange": {"type": "ALL"},
            }},
            {"insertText": {
                "objectId": CALLOUT_TEXT_ID,
                "insertionIndex": 0,
                "text": "of faults are were\nintegration-related³",
            }},
            {"updateTextStyle": {
                "objectId": CALLOUT_TEXT_ID,
                "textRange": {"type": "ALL"},
                "style": {
                    "fontFamily": "Source Sans Pro",
                    "fontSize": {"magnitude": 36, "unit": "PT"},
                    "foregroundColor": {"opaqueColor": {"rgbColor": {
                        "red": 1, "green": 1, "blue": 1,
                    }}},
                    "strikethrough": False,
                },
                "fields": "fontFamily,fontSize,foregroundColor,strikethrough",
            }},
            {"updateTextStyle": {
                "objectId": CALLOUT_TEXT_ID,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 10,
                              "endIndex": 13},
                "style": {"strikethrough": True},
                "fields": "strikethrough",
            }},
        ]
    print(json.dumps({"presentationId": PRESENTATION_ID,
                      "slideObjectId": SLIDE_ID,
                      "phase": args.phase,
                      "requests": requests}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
