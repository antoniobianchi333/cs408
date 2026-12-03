#!/usr/bin/env python3
"""Rebuild the flattened narrative on Batch 2 output 94 as native text.

Test Anatomy source slide order 34 is a single static state. Its imported
slide has the title and four bullets baked into a full-slide picture, while
the lower-right integration diagram is a separate picture. The editable
subtitle and blue rule are separate native elements. This generator removes
only the narrative raster, restores an editable title and native paragraph
bullets, and retains both pictures, subtitle, rule, and 9 pt note anchor.

The available Fall PDF page 33 predates the latest Keynote revision. It is a
visual reference; source-node identity and the decoded build audit determine
content and the one-state classification.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p35"
RASTER_ID = "p35_i570"

TITLE_ID = "r264_p35_title"
BULLET_IDS = [f"r264_p35_bullet_{i}" for i in range(1, 5)]


def shape_box(object_id: str, x: float, y: float, width: float, height: float) -> dict:
    emu = 12700
    base = 3000000
    return {"createShape": {
        "objectId": object_id,
        "shapeType": "TEXT_BOX",
        "elementProperties": {
            "pageObjectId": SLIDE_ID,
            "size": {"width": {"magnitude": base, "unit": "EMU"},
                     "height": {"magnitude": base, "unit": "EMU"}},
            "transform": {"scaleX": width * emu / base,
                          "scaleY": height * emu / base,
                          "translateX": x * emu,
                          "translateY": y * emu,
                          "unit": "EMU"},
        },
    }}


def text_style(object_id: str, family: str, size: float, bold: bool) -> dict:
    return {"updateTextStyle": {
        "objectId": object_id,
        "textRange": {"type": "ALL"},
        "style": {"fontFamily": family,
                  "fontSize": {"magnitude": size, "unit": "PT"},
                  "bold": bold,
                  "foregroundColor": {"opaqueColor": {"rgbColor": {
                      "red": 0, "green": 0, "blue": 0}}}},
        "fields": "fontFamily,fontSize,bold,foregroundColor",
    }}


def repair_requests() -> list[dict]:
    reqs: list[dict] = [
        {"deleteObject": {"objectId": RASTER_ID}},
        shape_box(TITLE_ID, 52.3, 19.5, 550.0, 70.0),
        {"insertText": {"objectId": TITLE_ID, "insertionIndex": 0,
                         "text": "Top-down Testing Strategy"}},
        {"updateShapeProperties": {
            "objectId": TITLE_ID,
            "shapeProperties": {"contentAlignment": "TOP",
                                "shapeBackgroundFill": {"propertyState": "NOT_RENDERED"},
                                "outline": {"propertyState": "NOT_RENDERED"}},
            "fields": "contentAlignment,shapeBackgroundFill,outline",
        }},
        text_style(TITLE_ID, "Century Gothic", 41.33, True),
    ]

    bullets = [
        "Test the top layer or the controlling subsystem first.",
        "Then combine all the subsystems that are called by the tested subsystems and test the resulting collection of subsystems.",
        "Do this until all subsystems are incorporated into the test.",
        "Stubs are needed to do the testing.",
    ]
    # Source PDF text starts at x=103 pt. The 31 pt native bullet indent and
    # Google Slides' marker/text gap place each paragraph at that source line.
    positions = [(118.0, 60.0), (169.3, 160.0), (301.3, 110.0), (391.3, 60.0)]
    for object_id, content, (top, height) in zip(BULLET_IDS, bullets, positions):
        reqs.extend([
            shape_box(object_id, 65.6, top, 900.0, height),
            {"insertText": {"objectId": object_id, "insertionIndex": 0,
                             "text": content}},
            {"createParagraphBullets": {
                "objectId": object_id,
                "textRange": {"type": "ALL"},
                "bulletPreset": "BULLET_DISC_CIRCLE_SQUARE",
            }},
            {"updateShapeProperties": {
                "objectId": object_id,
                "shapeProperties": {"contentAlignment": "TOP",
                                    "shapeBackgroundFill": {"propertyState": "NOT_RENDERED"},
                                    "outline": {"propertyState": "NOT_RENDERED"}},
                "fields": "contentAlignment,shapeBackgroundFill,outline",
            }},
            text_style(object_id, "Gill Sans", 38.0, False),
            {"updateParagraphStyle": {
                "objectId": object_id,
                "textRange": {"type": "ALL"},
                "style": {"indentStart": {"magnitude": 31.0, "unit": "PT"},
                          "indentFirstLine": {"magnitude": 0.0, "unit": "PT"},
                          "lineSpacing": 100,
                          "spaceAbove": {"magnitude": 0.0, "unit": "PT"},
                          "spaceBelow": {"magnitude": 0.0, "unit": "PT"}},
                "fields": "indentStart,indentFirstLine,lineSpacing,spaceAbove,spaceBelow",
            }},
        ])
    return reqs


def fit_correction_requests() -> list[dict]:
    """Match the two long paragraph wraps and source line spacing."""
    reqs = []
    positions = [(118.0, 60.0), (169.3, 160.0), (301.3, 110.0), (391.3, 60.0)]
    for object_id, (top, height) in zip(BULLET_IDS, positions):
        reqs.extend([
            {"updatePageElementTransform": {
                "objectId": object_id,
                "applyMode": "ABSOLUTE",
                "transform": {"scaleX": 865.0 * 12700 / 3000000,
                              "scaleY": height * 12700 / 3000000,
                              "translateX": round(65.6 * 12700),
                              "translateY": round(top * 12700),
                              "unit": "EMU"},
            }},
            {"updateParagraphStyle": {
                "objectId": object_id,
                "textRange": {"type": "ALL"},
                "style": {"lineSpacing": 90},
                "fields": "lineSpacing",
            }},
        ])
    return reqs


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--compact", action="store_true")
    ap.add_argument("--fit-correction", action="store_true")
    args = ap.parse_args()
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "slideObjectId": SLIDE_ID,
        "outputSlide": 94,
        "sourceSlideOrder": 34,
        "sourceReference": "slides/f26-pdfs/03-408st-Test-Anatomy.pdf page 33 (visual reference only)",
        "phase": "fit-correction" if args.fit_correction else "editable-text-reconstruction",
        "requests": fit_correction_requests() if args.fit_correction else repair_requests(),
    }, ensure_ascii=False, separators=(",", ":") if args.compact else None,
       indent=None if args.compact else 2))


if __name__ == "__main__":
    main()
