#!/usr/bin/env python3
"""Rebuild Batch 2 output 68 / Test Anatomy slide 24 as editable native objects.

The imported background picture on WIP slide p25 contains nearly the whole
static source slide. This revision removes that picture and recreates its
headline, Driver/Stub lists, component diagram, and arrows as native text and
shapes. Existing editable title suffix, superscript page reference, blue rule,
citation, and 9 pt speaker note remain in place. All positions use the exact
1024 x 768 source-PDF coordinate system (1 source point = 1 Slides point).

Apply the emitted request list only after fresh readback confirms the canonical
presentation, slide p25, background image p25_i499, and expected revision.
"""
from __future__ import annotations
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p25"
EXPECTED_IMAGE_ID = "p25_i499"
EXPECTED_REVISION = "lCLL2S5MClSgyw"
EMU_PER_PT = 12700
BLACK = {"red": 0, "green": 0, "blue": 0}
OLIVE = {"red": 77/255, "green": 102/255, "blue": 0}


def props(x, y, w, h):
    return {
        "pageObjectId": SLIDE_ID,
        "size": {"width": {"magnitude": w, "unit": "PT"},
                 "height": {"magnitude": h, "unit": "PT"}},
        "transform": {"scaleX": 1, "scaleY": 1,
                      "translateX": x, "translateY": y, "unit": "PT"},
    }


def text_box(requests, oid, text, x, y, w, h, size, *, family="Source Sans Pro",
             color=BLACK, bold=False, align="START"):
    requests.append({"createShape": {"objectId": oid, "shapeType": "TEXT_BOX",
                                     "elementProperties": props(x, y, w, h)}})
    requests.append({"insertText": {"objectId": oid, "insertionIndex": 0, "text": text}})
    weight = 700 if bold else 400
    requests.append({"updateTextStyle": {
        "objectId": oid, "textRange": {"type": "ALL"},
        "style": {"fontFamily": family,
                  "weightedFontFamily": {"fontFamily": family, "weight": weight},
                  "fontSize": {"magnitude": size, "unit": "PT"},
                  "bold": bold,
                  "foregroundColor": {"opaqueColor": {"rgbColor": color}}},
        "fields": "fontFamily,weightedFontFamily,fontSize,bold,foregroundColor",
    }})
    requests.append({"updateParagraphStyle": {
        "objectId": oid, "textRange": {"type": "ALL"},
        "style": {"alignment": align, "lineSpacing": 100,
                  "spaceAbove": {"magnitude": 0, "unit": "PT"},
                  "spaceBelow": {"magnitude": 0, "unit": "PT"},
                  "indentStart": {"magnitude": 0, "unit": "PT"},
                  "indentFirstLine": {"magnitude": 0, "unit": "PT"}},
        "fields": "alignment,lineSpacing,spaceAbove,spaceBelow,indentStart,indentFirstLine",
    }})
    requests.append({"updateShapeProperties": {
        "objectId": oid,
        "shapeProperties": {"shapeBackgroundFill": {"propertyState": "NOT_RENDERED"},
                            "outline": {"propertyState": "NOT_RENDERED"},
                            "contentAlignment": "TOP"},
        "fields": "shapeBackgroundFill,outline,contentAlignment",
    }})


def box_shape(requests, oid, shape_type, x, y, w, h):
    requests.append({"createShape": {"objectId": oid, "shapeType": shape_type,
                                     "elementProperties": props(x, y, w, h)}})
    requests.append({"updateShapeProperties": {
        "objectId": oid,
        "shapeProperties": {
            "shapeBackgroundFill": {"solidFill": {
                "color": {"rgbColor": {"red": 1, "green": 1, "blue": 1}}, "alpha": 1}},
            "outline": {"outlineFill": {"solidFill": {"color": {"rgbColor": BLACK}, "alpha": 1}},
                        "weight": {"magnitude": 1.8, "unit": "PT"}, "dashStyle": "SOLID"},
        },
        "fields": "shapeBackgroundFill.solidFill,outline",
    }})


def line(requests, oid, x1, y1, x2, y2):
    dx, dy = x2-x1, y2-y1
    unit_size = EMU_PER_PT
    requests.append({"createLine": {
        "objectId": oid, "category": "STRAIGHT",
        "elementProperties": {
            "pageObjectId": SLIDE_ID,
            "size": {"width": {"magnitude": unit_size, "unit": "EMU"},
                     "height": {"magnitude": unit_size, "unit": "EMU"}},
            "transform": {"scaleX": dx, "scaleY": dy,
                          "translateX": x1*EMU_PER_PT, "translateY": y1*EMU_PER_PT,
                          "unit": "EMU"},
        },
    }})
    requests.append({"updateLineProperties": {
        "objectId": oid,
        "lineProperties": {"lineFill": {"solidFill": {"color": {"rgbColor": BLACK}}},
                           "weight": {"magnitude": 2, "unit": "PT"},
                           "dashStyle": "DASH", "startArrow": "NONE", "endArrow": "FILL_ARROW"},
        "fields": "lineFill,weight,dashStyle,startArrow,endArrow",
    }})


def native_bullet(requests, oid, indent, nested=False):
    if nested:
        # A leading tab selects the next level; createParagraphBullets removes it.
        requests.append({"insertText": {"objectId": oid, "insertionIndex": 0, "text": "\t"}})
    requests.append({"createParagraphBullets": {
        "objectId": oid, "textRange": {"type": "ALL"},
        "bulletPreset": "BULLET_DISC_CIRCLE_SQUARE",
    }})
    requests.append({"updateParagraphStyle": {
        "objectId": oid, "textRange": {"type": "ALL"},
        "style": {"indentStart": {"magnitude": indent, "unit": "PT"},
                  "indentFirstLine": {"magnitude": 0, "unit": "PT"}},
        "fields": "indentStart,indentFirstLine",
    }})


def build_requests():
    r = []
    # Preserve existing source-aligned text, including the blue title run.
    for oid in ("p25_i501", "p25_i502", "p25_i503"):
        r.append({"updateTextStyle": {
            "objectId": oid, "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400}},
            "fields": "fontFamily,weightedFontFamily",
        }})
    # Remove the imported picture that rasterized the main title, body, and diagram.
    r.append({"deleteObject": {"objectId": EXPECTED_IMAGE_ID}})
    text_box(r, "r254_s24_head", "Stubs and drivers", 25.8, 31, 405, 59, 45.3, bold=True)
    text_box(r, "r254_s24_driver_label", "Driver:", 40, 194, 215, 62, 48.7)
    text_box(r, "r254_s24_driver_sub1", "A component, that calls the TestedUnit",
             95, 250, 700, 51, 37.5)
    text_box(r, "r254_s24_driver_sub2", "Controls the test cases",
             95, 300, 480, 51, 42)
    text_box(r, "r254_s24_stub_label", "Stub:", 40, 406, 195, 62, 48.7)
    text_box(r, "r254_s24_stub_sub1", "A component, the TestedUnit depends on",
             95, 462, 600, 93, 37.5)
    text_box(r, "r254_s24_stub_sub2", "Partial implementation",
             95, 549, 498, 51, 42)
    text_box(r, "r254_s24_stub_sub3", "Returns fake values.",
             95, 598, 458, 51, 42)
    native_bullet(r, "r254_s24_driver_label", 34.4)
    native_bullet(r, "r254_s24_driver_sub1", 27.6, nested=True)
    native_bullet(r, "r254_s24_driver_sub2", 27.6, nested=True)
    native_bullet(r, "r254_s24_stub_label", 34.4)
    native_bullet(r, "r254_s24_stub_sub1", 27.6, nested=True)
    native_bullet(r, "r254_s24_stub_sub2", 27.6, nested=True)
    native_bullet(r, "r254_s24_stub_sub3", 27.6, nested=True)
    x, w = 762.5, 140
    rects = [(193, 83), (347, 84), (505, 84)]
    lids = [(166, 27), (319, 28), (478, 27)]
    for i, ((y, h), (ly, lh)) in enumerate(zip(rects, lids), 1):
        box_shape(r, f"r254_s24_box{i}", "RECTANGLE", x, y, w, h)
        box_shape(r, f"r254_s24_tab{i}", "TRAPEZOID", x, ly, 85, lh)
    text_box(r, "r254_s24_label1", "Driver", 763, 215, 140, 48, 26.7,
             family="Times New Roman", bold=True, align="CENTER")
    text_box(r, "r254_s24_label2", "Tested\nUnit", 763, 355, 140, 76, 26.7,
             family="Times New Roman", bold=True, align="CENTER")
    text_box(r, "r254_s24_label3", "Stub", 763, 524, 140, 48, 26.7,
             family="Times New Roman", bold=True, align="CENTER")
    line(r, "r254_s24_arrow1", 824, 279, 816, 315)
    line(r, "r254_s24_arrow2", 824, 434, 816, 473)
    return r


if __name__ == "__main__":
    print(json.dumps({
        "presentationId": PRESENTATION_ID, "slideObjectId": SLIDE_ID,
        "expectedRevision": EXPECTED_REVISION, "expectedDeleteImageId": EXPECTED_IMAGE_ID,
        "outputSlide": 68, "sourceDeck": "03-408st-Test-Anatomy.key",
        "sourceSlideOrder": 24, "sourcePdf": "slides/f26-pdfs/03-408st-Test-Anatomy.pdf",
        "sourcePdfPage": 23, "speakerNotesFontPt": 9, "requests": build_requests(),
    }, ensure_ascii=False))
