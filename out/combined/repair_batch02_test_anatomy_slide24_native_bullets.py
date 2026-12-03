#!/usr/bin/env python3
"""Replace Round 254 typed bullet glyphs with native paragraph bullets.

Google Slides authoring keeps list markers in paragraph formatting. This
revision removes the seven glyph-only text boxes, applies native bullet
paragraphs to the editable Driver/Stub text shapes, and uses tab depth to
create the nested list level. Geometry shifts the hanging indents back onto
the source PDF's measured glyph and text columns.
"""
from __future__ import annotations
import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p25"
EXPECTED_REVISION = "ZtAyxh2P2LAKuw"
EMU_PER_PT = 12700

MAIN = [
    ("r254_s24_driver_label", 40, 194, 215, 62, 34.4),
    ("r254_s24_stub_label", 40, 406, 195, 62, 34.4),
]
SUB = [
    ("r254_s24_driver_sub1", 95, 250, 700, 51),
    ("r254_s24_driver_sub2", 95, 300, 480, 51),
    ("r254_s24_stub_sub1", 95, 462, 600, 93),
    ("r254_s24_stub_sub2", 95, 549, 498, 51),
    ("r254_s24_stub_sub3", 95, 598, 458, 51),
]


def move_text(object_id, x, y, width, height):
    return {"updatePageElementTransform": {
        "objectId": object_id, "applyMode": "ABSOLUTE",
        # Text boxes from createShape are normalized by Slides to a 3,000,000
        # EMU base size. Transform scales must encode desired dimensions, not
        # ratios to the originally requested width and height.
        "transform": {"scaleX": width * EMU_PER_PT / 3000000,
                      "scaleY": height * EMU_PER_PT / 3000000,
                      "translateX": x * EMU_PER_PT, "translateY": y * EMU_PER_PT,
                      "unit": "EMU"},
    }}


def set_indent(object_id, indent):
    return {"updateParagraphStyle": {
        "objectId": object_id, "textRange": {"type": "ALL"},
        "style": {"indentStart": {"magnitude": indent, "unit": "PT"},
                  "indentFirstLine": {"magnitude": 0, "unit": "PT"}},
        "fields": "indentStart,indentFirstLine",
    }}


def repair_requests():
    r = []
    for oid in (
        "r254_s24_driver_bullet",
        "r254_s24_driver_sub1_bullet",
        "r254_s24_driver_sub2_bullet",
        "r254_s24_stub_bullet",
        "r254_s24_stub_sub1_bullet",
        "r254_s24_stub_sub2_bullet",
        "r254_s24_stub_sub3_bullet",
    ):
        r.append({"deleteObject": {"objectId": oid}})

    for oid, x, y, width, height, indent in MAIN:
        r.append(move_text(oid, x, y, width, height))
        r.append({"createParagraphBullets": {
            "objectId": oid, "textRange": {"type": "ALL"},
            "bulletPreset": "BULLET_DISC_CIRCLE_SQUARE",
        }})
        r.append(set_indent(oid, indent))

    for oid, x, y, width, height in SUB:
        if oid == "r254_s24_stub_sub1":
            # The source wraps this one bullet to a second visual line. Keep it
            # one paragraph so the continuation does not receive another bullet.
            r.append({"deleteText": {
                "objectId": oid,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 27, "endIndex": 28},
            }})
            r.append({"insertText": {"objectId": oid, "insertionIndex": 27, "text": " "}})
        # A leading tab selects the second level of the disc/circle/square list.
        r.append({"insertText": {"objectId": oid, "insertionIndex": 0, "text": "\t"}})
        r.append(move_text(oid, x, y, width, height))
        r.append({"createParagraphBullets": {
            "objectId": oid, "textRange": {"type": "ALL"},
            "bulletPreset": "BULLET_DISC_CIRCLE_SQUARE",
        }})
        r.append(set_indent(oid, 27.6))
    return r


def geometry_requests():
    r = []
    for oid, x, y, width, height, _ in MAIN:
        r.append(move_text(oid, x, y, width, height))
    for oid, x, y, width, height in SUB:
        r.append(move_text(oid, x, y, width, height))
    return r


def fit_requests():
    return [
        move_text("r254_s24_driver_sub1", 95, 250, 700, 51),
        move_text("r254_s24_driver_sub2", 95, 300, 480, 51),
        move_text("r254_s24_stub_sub1", 95, 462, 600, 93),
    ]


def font_fit_requests():
    requests = []
    for oid in ("r254_s24_driver_sub1", "r254_s24_stub_sub1"):
        requests.append({"updateTextStyle": {
            "objectId": oid, "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400},
                      "fontSize": {"magnitude": 37.5, "unit": "PT"}},
            "fields": "fontFamily,weightedFontFamily,fontSize",
        }})
    return requests


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("bullets", "geometry", "fit", "font_fit"), nargs="?", default="bullets")
    phase = parser.parse_args().phase
    revision = {"bullets": EXPECTED_REVISION,
                "geometry": "Vu6SsI8JEPs3vA",
                "fit": "1BuLV1IM0nvbtw",
                "font_fit": "UeMuF_auXs70Nw"}[phase]
    print(json.dumps({"presentationId": PRESENTATION_ID, "slideObjectId": SLIDE_ID,
                      "expectedRevision": revision,
                      "outputSlide": 68, "sourcePdfPage": 23, "phase": phase,
                      "requests": (repair_requests() if phase == "bullets"
                                   else geometry_requests() if phase == "geometry"
                                   else fit_requests() if phase == "fit"
                                   else font_fit_requests())},
                     ensure_ascii=False))
