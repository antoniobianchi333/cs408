#!/usr/bin/env python3
"""Expand and repair Batch 2 Test Anatomy source slide 22 / outputs 60–66.

The Keynote inventory reports three events and seven ordered chunks: first the
editable central double arrow, then three paragraphs in the right list, then
three paragraphs in the left list. Duplicate the complete native final slide
six times before it, trim only future list text in each duplicate, then repair
image/title layering and source fonts on all seven states. Keep the full final
state in its original slide and preserve its speaker notes.

Each phase prints guarded native Google Slides requests. Run duplicate, content,
visual, and typography in order, reading back slide order and text after each
structural phase. Drive calls are made separately by the operator.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p23"
OUTPUTS = tuple(range(60, 66))
CLONES = tuple(f"r252o{output}" for output in OUTPUTS)
SOURCE_ELEMENTS = (489, 491, 492, 493, 494, 495, 496)
INSERTION_INDEX = 59  # before p23, currently output 60
BODY_ID = 492
RIGHT_ID = 494
LEFT_ID = 495


def object_map(source: str, target: str) -> dict[str, str]:
    return {source: target, **{f"{source}_i{n}": f"{target}_i{n}" for n in SOURCE_ELEMENTS}}


def duplicate_requests() -> list[dict]:
    req = [{"duplicateObject": {"objectId": SOURCE_SLIDE,
                                  "objectIds": object_map(SOURCE_SLIDE, clone)}}
           for clone in CLONES]
    req.extend({"updateSlidesPosition": {"slideObjectIds": [clone],
                                         "insertionIndex": INSERTION_INDEX + i}}
               for i, clone in enumerate(CLONES))
    return req


def content_requests() -> list[dict]:
    # The final state remains p23/output 66. In each clone, keep the static
    # title/body and arrow; show only the paragraphs accumulated by its chunk.
    req: list[dict] = []
    for out, slide in zip(OUTPUTS, CLONES):
        right, left = f"{slide}_i{RIGHT_ID}", f"{slide}_i{LEFT_ID}"
        if out == 60:
            req.extend({"deleteObject": {"objectId": obj}} for obj in (right, left))
        elif out == 61:
            req.extend([
                {"deleteText": {"objectId": right, "textRange": {"type": "FIXED_RANGE", "startIndex": 6, "endIndex": 46}}},
                {"deleteObject": {"objectId": left}},
            ])
        elif out == 62:
            req.extend([
                {"deleteText": {"objectId": right, "textRange": {"type": "FIXED_RANGE", "startIndex": 23, "endIndex": 46}}},
                {"deleteObject": {"objectId": left}},
            ])
        elif out == 63:
            req.append({"deleteObject": {"objectId": left}})
        elif out == 64:
            req.append({"deleteText": {"objectId": left, "textRange": {"type": "FIXED_RANGE", "startIndex": 9, "endIndex": 40}}})
        elif out == 65:
            req.append({"deleteText": {"objectId": left, "textRange": {"type": "FIXED_RANGE", "startIndex": 21, "endIndex": 40}}})
    return req


def visual_typography_requests() -> list[dict]:
    req: list[dict] = []
    for slide in (*CLONES, SOURCE_SLIDE):
        image = f"{slide}_i491"
        wash = f"{slide}_r252_visual_wash"
        title = f"{slide}_i489"
        body = f"{slide}_i492"
        arrow = f"{slide}_i493"
        right = f"{slide}_i494"
        left = f"{slide}_i495"
        rule = f"{slide}_i496"
        req.extend([
            {"updatePageElementsZOrder": {"pageElementObjectIds": [image], "operation": "SEND_TO_BACK"}},
            {"createShape": {
                "objectId": wash, "shapeType": "RECTANGLE",
                "elementProperties": {
                    "pageObjectId": slide,
                    "size": {"width": {"magnitude": 13004800, "unit": "EMU"},
                             "height": {"magnitude": 9753600, "unit": "EMU"}},
                    "transform": {"scaleX": 1, "scaleY": 1, "translateX": 0, "translateY": 0, "unit": "EMU"},
                },
            }},
            {"updateShapeProperties": {
                "objectId": wash,
                "shapeProperties": {"shapeBackgroundFill": {"solidFill": {
                    "color": {"rgbColor": {"red": 1, "green": 1, "blue": 1}}, "alpha": 0.80}},
                    "outline": {"propertyState": "NOT_RENDERED"}},
                "fields": "shapeBackgroundFill.solidFill,outline",
            }},
        ])
        active_foreground = [title, body, arrow]
        # A content-phase deleted object is simply omitted from this z-order list.
        if slide == SOURCE_SLIDE or slide in CLONES[1:]: active_foreground.append(right)
        if slide == SOURCE_SLIDE or slide in CLONES[4:]: active_foreground.append(left)
        active_foreground.append(rule)
        req.append({"updatePageElementsZOrder": {"pageElementObjectIds": active_foreground, "operation": "BRING_TO_FRONT"}})
        for obj in (title, body):
            req.append({"updateTextStyle": {
                "objectId": obj, "textRange": {"type": "ALL"},
                "style": {"fontFamily": "Source Sans Pro",
                          "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400}},
                "fields": "fontFamily,weightedFontFamily",
            }})
        for start, end in ((51, 60), (86, 102), (138, 149)):
            req.append({"updateTextStyle": {
                "objectId": body, "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                "style": {"fontFamily": "Source Sans Pro",
                          "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 700}, "bold": True},
                "fields": "fontFamily,weightedFontFamily,bold",
            }})
        # The five-line imported body is compressed by text autofit; restore
        # the source's line spacing while retaining the import's fitted glyph size.
        req.append({"updateParagraphStyle": {
            "objectId": body, "textRange": {"type": "ALL"},
            "style": {"lineSpacing": 120}, "fields": "lineSpacing",
        }})
        for obj in (right, left):
            if slide == SOURCE_SLIDE or (obj.endswith(f"_i{RIGHT_ID}") and slide in CLONES[1:]) or (obj.endswith(f"_i{LEFT_ID}") and slide in CLONES[4:]):
                req.append({"updateTextStyle": {
                    "objectId": obj, "textRange": {"type": "ALL"},
                    "style": {"fontFamily": "Source Sans Pro",
                              "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400}},
                    "fields": "fontFamily,weightedFontFamily",
                }})
    return req


def geometry_requests() -> list[dict]:
    # Keep the final-state list phrases on one line as in Fall PDF p.21.
    # Google import's Source Sans Pro metrics need slightly more width than
    # the original Keynote boxes. Preserve their x/y/height and editable text.
    req: list[dict] = []
    for slide in (*CLONES[1:], SOURCE_SLIDE):  # outputs 61–66 retain right list
        req.append({"updatePageElementTransform": {
            "objectId": f"{slide}_i{RIGHT_ID}", "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 1.545, "scaleY": 0.66852,
                          "translateX": 8268120, "translateY": 5305320,
                          "unit": "EMU"},
        }})
    for slide in (*CLONES[4:], SOURCE_SLIDE):  # outputs 64–66 retain left list
        req.append({"updatePageElementTransform": {
            "objectId": f"{slide}_i{LEFT_ID}", "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 1.545, "scaleY": 0.66852,
                          "translateX": 361080, "translateY": 7839720,
                          "unit": "EMU"},
        }})
    return req


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("duplicate", "content", "visual", "geometry"))
    phase = parser.parse_args().phase
    requests = {"duplicate": duplicate_requests, "content": content_requests,
                "visual": visual_typography_requests, "geometry": geometry_requests}[phase]()
    print(json.dumps({"presentationId": PRESENTATION_ID, "phase": phase,
                      "sourceSlide": SOURCE_SLIDE, "outputs": list(range(60, 67)),
                      "sourceKeynoteOrder": 22, "sourceBuildChunkCount": 7,
                      "requests": requests}, ensure_ascii=False, indent=2))
