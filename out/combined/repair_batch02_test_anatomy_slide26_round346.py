#!/usr/bin/env python3
"""Round 346 record of the native repair for Batch 2 output 77.

The repair is complete and has been verified in a fresh Google PDF. Do not
replay it against the live deck. The requests below document the edits made at
each revision; output 77 remains composed of editable text, line, shape, and
image objects.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p27"
REVISIONS = {
    "before": "H8fdHMJk9KX5ww",
    "after_typography_and_body": "DraTLCSgruigsg",
    "after_code_font_and_mask": "LVbssAawjesOqw",
    "final": "_-cJu6FdkLKlYA",
}


def stages() -> list[dict]:
    body_ranges = ((0, 36, 21.28), (36, 56, 37.28), (56, 91, 37.28),
                   (91, 134, 37.28), (134, 178, 37.28), (178, 220, 37.28),
                   (220, 280, 21.28))
    bold_ranges = ((0, 7), (36, 43), (56, 61), (91, 96), (134, 139),
                   (178, 183), (236, 247))
    return [
        {
            "expectedRevision": REVISIONS["before"],
            "resultRevision": REVISIONS["after_typography_and_body"],
            "requests": [
                {"insertText": {"objectId": "p27_i517", "insertionIndex": 117,
                                "text": "\n"}},
                *[{
                    "updateTextStyle": {
                        "objectId": object_id, "textRange": {"type": "ALL"},
                        "style": {"weightedFontFamily": {"fontFamily": family}},
                        "fields": "weightedFontFamily",
                    }
                } for object_id, family in (("p27_i513", "Source Sans Pro"),
                                            ("p27_i516", "Source Sans Pro"))],
                {"updateTextStyle": {
                    "objectId": "p27_i517", "textRange": {"type": "ALL"},
                    "style": {"weightedFontFamily": {"fontFamily": "Menlo"}},
                    "fields": "weightedFontFamily",
                }},
                *[{
                    "updateTextStyle": {
                        "objectId": "p27_i516",
                        "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                                      "endIndex": end},
                        "style": {"bold": True, "weightedFontFamily": {
                            "fontFamily": "Source Sans Pro", "weight": 700}},
                        "fields": "bold,weightedFontFamily",
                    }
                } for start, end in bold_ranges],
                *[{
                    "updateParagraphStyle": {
                        "objectId": "p27_i516",
                        "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                                      "endIndex": end},
                        "style": {"indentStart": {"magnitude": indent, "unit": "PT"},
                                  "lineSpacing": 104.1667},
                        "fields": "indentStart,lineSpacing",
                    }
                } for start, end, indent in body_ranges],
                {"updatePageElementTransform": {
                    "objectId": "p27_i513", "applyMode": "ABSOLUTE",
                    "transform": {"scaleX": 3.69996, "scaleY": 0.71964,
                                  "translateX": 952560, "translateY": 161768,
                                  "unit": "EMU"},
                }},
                {"updatePageElementTransform": {
                    "objectId": "p27_i516", "applyMode": "ABSOLUTE",
                    "transform": {"scaleX": 3.88404, "scaleY": 1.7862,
                                  "translateX": 676440, "translateY": 1744230,
                                  "unit": "EMU"},
                }},
            ],
        },
        {
            "expectedRevision": REVISIONS["after_typography_and_body"],
            "resultRevision": REVISIONS["after_code_font_and_mask"],
            "requests": [
                {"deleteText": {"objectId": "p27_i517",
                                "textRange": {"type": "FIXED_RANGE", "startIndex": 64,
                                              "endIndex": 101}}},
                {"insertText": {"objectId": "p27_i517", "insertionIndex": 64,
                                "text": " " * 68}},
                {"updateTextStyle": {
                    "objectId": "p27_i517", "textRange": {"type": "ALL"},
                    "style": {"weightedFontFamily": {"fontFamily": "Source Code Pro"}},
                    "fields": "weightedFontFamily",
                }},
                {"updateParagraphStyle": {
                    "objectId": "p27_i517", "textRange": {"type": "ALL"},
                    "style": {"indentStart": {"magnitude": 45.5, "unit": "PT"},
                              "lineSpacing": 97.2},
                    "fields": "indentStart,lineSpacing",
                }},
                {"updatePageElementTransform": {
                    "objectId": "p27_i517", "applyMode": "ABSOLUTE",
                    "transform": {"scaleX": 4.23864, "scaleY": 0.64776,
                                  "translateX": 420120, "translateY": 7233840,
                                  "unit": "EMU"},
                }},
                {"updatePageElementsZOrder": {
                    "pageElementObjectIds": ["p27_i518"], "operation": "BRING_TO_FRONT",
                }},
                {"createShape": {
                    "objectId": "p27_r346_empty_line_number_mask",
                    "shapeType": "RECTANGLE",
                    "elementProperties": {
                        "pageObjectId": "p27",
                        "size": {"width": {"magnitude": 3000000, "unit": "EMU"},
                                 "height": {"magnitude": 3000000, "unit": "EMU"}},
                        "transform": {"scaleX": 0.11, "scaleY": 0.075,
                                      "translateX": 419100, "translateY": 8240000,
                                      "unit": "EMU"},
                    },
                }},
                {"updateShapeProperties": {
                    "objectId": "p27_r346_empty_line_number_mask",
                    "shapeProperties": {
                        "shapeBackgroundFill": {"solidFill": {
                            "color": {"rgbColor": {"red": 1, "green": 1, "blue": 1}},
                            "alpha": 1,
                        }},
                        "outline": {"propertyState": "NOT_RENDERED"},
                    },
                    "fields": "shapeBackgroundFill.solidFill,outline",
                }},
            ],
        },
        {
            "expectedRevision": REVISIONS["after_code_font_and_mask"],
            "resultRevision": REVISIONS["final"],
            "requests": [
                {"deleteText": {"objectId": "p27_i517",
                                "textRange": {"type": "FIXED_RANGE", "startIndex": 64,
                                              "endIndex": 132}}},
                {"updateParagraphStyle": {
                    "objectId": "p27_i517",
                    "textRange": {"type": "FIXED_RANGE", "startIndex": 64, "endIndex": 81},
                    "style": {"indentStart": {"magnitude": 580, "unit": "PT"},
                              "indentFirstLine": {"magnitude": 5.4, "unit": "PT"},
                              "lineSpacing": 97.2},
                    "fields": "indentStart,indentFirstLine,lineSpacing",
                }},
                {"updatePageElementTransform": {
                    "objectId": "p27_i517", "applyMode": "ABSOLUTE",
                    "transform": {"scaleX": 4.23864, "scaleY": 0.64776,
                                  "translateX": 420120, "translateY": 7330360,
                                  "unit": "EMU"},
                }},
            ],
        },
    ]


if __name__ == "__main__":
    print(json.dumps({"presentationId": PRESENTATION_ID, "slideObjectId": SLIDE_ID,
                      "doNotReplay": True, "stages": stages()}, indent=2))
