#!/usr/bin/env python3
"""Repair Test Anatomy source slide 32 / Batch 2 output 92 in native Slides.

This source state includes the comic panel over the integration-testing
content. Keep it as one static slide. The tracked request generator restores
the faded background, editable source typography, the angled callout wording,
and citation number while preserving the editable comic and text objects.
Read the current Slides revision before applying the generated requests.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p33"
BACKGROUND_ID = "p33_i556"
TITLE_ID = "p33_i554"
BODY_ID = "p33_i557"
RULE_ID = "p33_i559"
COMIC_ID = "p33_i560"
CALLOUT_CARD_ID = "p33_i561"
CALLOUT_TEXT_ID = "p33_i562"
PERCENT_MASK_ID = "p33_i563"
PERCENT_ID = "p33_i564"
CITATION_ID = "p33_i558"
WASH_ID = "r262_p33_visual_wash"
REFERENCE_NUMBER_ID = "r262_p33_reference_number"


def requests() -> list[dict]:
    return [
        {"updatePageElementsZOrder": {
            "pageElementObjectIds": [BACKGROUND_ID], "operation": "SEND_TO_BACK"}},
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
        {"updatePageElementsZOrder": {
            "pageElementObjectIds": [WASH_ID], "operation": "BRING_TO_FRONT"}},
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
        {"deleteParagraphBullets": {
            "objectId": CITATION_ID, "textRange": {"type": "ALL"}}},
        {"updateParagraphStyle": {
            "objectId": CITATION_ID, "textRange": {"type": "ALL"},
            "style": {"indentStart": {"magnitude": 20.5, "unit": "PT"},
                      "indentFirstLine": {"magnitude": 20.5, "unit": "PT"},
                      "alignment": "START", "lineSpacing": 100},
            "fields": "indentStart,indentFirstLine,alignment,lineSpacing",
        }},
        {"deleteText": {
            "objectId": CALLOUT_TEXT_ID, "textRange": {"type": "ALL"}}},
        {"insertText": {
            "objectId": CALLOUT_TEXT_ID, "insertionIndex": 0,
            "text": "of faults are were\nintegration-related³",
        }},
        {"updatePageElementTransform": {
            "objectId": CALLOUT_TEXT_ID, "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 1.40, "scaleY": 0.38,
                          "shearX": 0.040, "shearY": -0.117,
                          "translateX": 2700000, "translateY": 7100000,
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
                          "red": 1, "green": 1, "blue": 1}}},
                      "strikethrough": False},
            "fields": "fontFamily,fontSize,foregroundColor,strikethrough",
        }},
        {"updateTextStyle": {
            "objectId": CALLOUT_TEXT_ID,
            "textRange": {"type": "FIXED_RANGE", "startIndex": 10,
                          "endIndex": 13},
            "style": {"strikethrough": True}, "fields": "strikethrough",
        }},
        {"updateParagraphStyle": {
            "objectId": CALLOUT_TEXT_ID, "textRange": {"type": "ALL"},
            "style": {"lineSpacing": 100, "alignment": "START"},
            "fields": "lineSpacing,alignment",
        }},
        {"updatePageElementTransform": {
            "objectId": PERCENT_ID, "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 0.95, "scaleY": 0.90,
                          "translateX": 543600, "translateY": 6810000,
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
        {"createShape": {
            "objectId": REFERENCE_NUMBER_ID,
            "shapeType": "TEXT_BOX",
            "elementProperties": {
                "pageObjectId": SLIDE_ID,
                "size": {"width": {"magnitude": 3000000, "unit": "EMU"},
                         "height": {"magnitude": 3000000, "unit": "EMU"}},
                "transform": {"scaleX": 0.15, "scaleY": 0.12,
                              "translateX": 355600, "translateY": 8585200,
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
            "pageElementObjectIds": [TITLE_ID, BODY_ID, RULE_ID],
            "operation": "BRING_TO_FRONT",
        }},
        {"updatePageElementsZOrder": {
            "pageElementObjectIds": [COMIC_ID], "operation": "BRING_TO_FRONT"}},
        {"updatePageElementsZOrder": {
            "pageElementObjectIds": [PERCENT_MASK_ID, CALLOUT_CARD_ID,
                                      CALLOUT_TEXT_ID, PERCENT_ID, CITATION_ID,
                                      REFERENCE_NUMBER_ID],
            "operation": "BRING_TO_FRONT",
        }},
    ]


def geometry_correction_requests() -> list[dict]:
    """Adjust the source-matched text positions after the first Google render."""
    return [
        {"updatePageElementTransform": {
            "objectId": CALLOUT_TEXT_ID, "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 1.40, "scaleY": 0.38,
                          "shearX": 0.040, "shearY": -0.117,
                          "translateX": 2700000, "translateY": 7100000,
                          "unit": "EMU"},
        }},
        {"updatePageElementTransform": {
            "objectId": PERCENT_ID, "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 0.95, "scaleY": 0.90,
                          "translateX": 543600, "translateY": 6810000,
                          "unit": "EMU"},
        }},
        {"updatePageElementTransform": {
            "objectId": CITATION_ID, "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 4.20, "scaleY": 0.21,
                          "translateX": 370000, "translateY": 8620000,
                          "unit": "EMU"},
        }},
        # Make the source layering explicit: citation beneath the comic;
        # the callout card/text and percentage over both.
        {"updatePageElementsZOrder": {
            "pageElementObjectIds": [WASH_ID],
            "operation": "BRING_TO_FRONT",
        }},
        {"updatePageElementsZOrder": {
            "pageElementObjectIds": [TITLE_ID, BODY_ID, RULE_ID,
                                      CITATION_ID, REFERENCE_NUMBER_ID],
            "operation": "BRING_TO_FRONT",
        }},
        {"updatePageElementsZOrder": {
            "pageElementObjectIds": [COMIC_ID],
            "operation": "BRING_TO_FRONT",
        }},
        {"updatePageElementsZOrder": {
            "pageElementObjectIds": [CALLOUT_CARD_ID],
            "operation": "BRING_TO_FRONT",
        }},
        {"updatePageElementsZOrder": {
            "pageElementObjectIds": [CALLOUT_TEXT_ID],
            "operation": "BRING_TO_FRONT",
        }},
        {"updatePageElementsZOrder": {
            "pageElementObjectIds": [PERCENT_MASK_ID],
            "operation": "BRING_TO_FRONT",
        }},
        {"updatePageElementsZOrder": {
            "pageElementObjectIds": [PERCENT_ID],
            "operation": "BRING_TO_FRONT",
        }},
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compact", action="store_true",
                        help="emit compact JSON for the connected Slides tool")
    parser.add_argument("--geometry-correction", action="store_true",
                        help="emit a second, non-structural render-guided repair")
    args = parser.parse_args()
    result = {"presentationId": PRESENTATION_ID,
              "slideObjectId": SLIDE_ID,
              "phase": "geometry-correction" if args.geometry_correction else "initial",
              "requests": (geometry_correction_requests() if args.geometry_correction
                           else requests())}
    print(json.dumps(result, ensure_ascii=False,
                     separators=(",", ":") if args.compact else None,
                     indent=None if args.compact else 2))


if __name__ == "__main__":
    main()
