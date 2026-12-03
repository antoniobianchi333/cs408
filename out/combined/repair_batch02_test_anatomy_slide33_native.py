#!/usr/bin/env python3
"""Replace the flattened narrative text on Batch 2 output 93 with native text.

Test Anatomy source slide order 33 is a single static state. The source PPTX
contains a full-slide raster image for the title and four bullets, plus a
separate diagram image and editable subtitle/rule. This request generator
removes only the full-slide raster, recreates the title and bulleted text as
editable Google Slides text, and restores the subtitle's source font. The
diagram picture, rule, white footer mask, and 9 pt blank speaker-note anchor
remain in place. Apply against a freshly read native revision.

Coordinates and line wrapping are measured from the available Fall PDF page
32. That PDF predates the latest Keynote revision, so it is a visual reference;
the newer Keynote slide-node/build audit remains authoritative for content and
static-state classification.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p34"
FULL_SLIDE_RASTER_ID = "p34_i565"
SUBTITLE_ID = "p34_i567"

TITLE_ID = "r263_p34_title"
BULLET_IDS = [f"r263_p34_bullet_{i}" for i in range(1, 5)]


def shape_box(object_id: str, x: float, y: float, width: float, height: float) -> dict:
    emu = 12700
    base = 3000000
    return {
        "createShape": {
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
        }
    }


def textbox_style(object_id: str, family: str, size: float, bold: bool,
                  fields: str = "fontFamily,fontSize,bold") -> list[dict]:
    return [
        {"updateShapeProperties": {
            "objectId": object_id,
            "shapeProperties": {
                "contentAlignment": "TOP",
                "shapeBackgroundFill": {"propertyState": "NOT_RENDERED"},
                "outline": {"propertyState": "NOT_RENDERED"},
            },
            "fields": "contentAlignment,shapeBackgroundFill,outline",
        }},
        {"updateTextStyle": {
            "objectId": object_id,
            "textRange": {"type": "ALL"},
            "style": {"fontFamily": family,
                      "fontSize": {"magnitude": size, "unit": "PT"},
                      "bold": bold,
                      "foregroundColor": {"opaqueColor": {"rgbColor": {
                          "red": 0, "green": 0, "blue": 0}}}},
            "fields": fields + ",foregroundColor",
        }},
    ]


def repair_requests() -> list[dict]:
    reqs: list[dict] = [
        {"deleteObject": {"objectId": FULL_SLIDE_RASTER_ID}},
        shape_box(TITLE_ID, 62.3, 19.5, 550.0, 70.0),
        {"insertText": {"objectId": TITLE_ID, "insertionIndex": 0,
                         "text": "Bottom-up Testing Strategy"}},
    ]
    reqs += textbox_style(TITLE_ID, "Century Gothic", 41.33, True)

    # One paragraph per native bullet lets Google handle true bullet formatting
    # and natural source-matched wrapping at the measured text-column width.
    bullets = [
        "The subsystems in the lowest layer of the call hierarchy are tested individually.",
        "Then the next subsystems are tested that call the previously tested subsystems.",
        "This is repeated until all subsystems are included.",
        "Drivers are needed.",
    ]
    positions = [(111.35, 94.0), (206.35, 94.0), (303.35, 58.0), (358.35, 58.0)]
    for object_id, content, (top, height) in zip(BULLET_IDS, bullets, positions):
        reqs.extend([
            shape_box(object_id, 67.66, top, 900.0, height),
            {"insertText": {"objectId": object_id, "insertionIndex": 0,
                             "text": content}},
            {"createParagraphBullets": {
                "objectId": object_id,
                "textRange": {"type": "ALL"},
                "bulletPreset": "BULLET_DISC_CIRCLE_SQUARE",
            }},
            *textbox_style(object_id, "Gill Sans", 40.0, False),
            {"updateParagraphStyle": {
                "objectId": object_id,
                "textRange": {"type": "ALL"},
                "style": {
                    "indentStart": {"magnitude": 31.0, "unit": "PT"},
                    "indentFirstLine": {"magnitude": 0.0, "unit": "PT"},
                    "lineSpacing": 100,
                    "spaceAbove": {"magnitude": 0.0, "unit": "PT"},
                    "spaceBelow": {"magnitude": 0.0, "unit": "PT"},
                },
                "fields": "indentStart,indentFirstLine,lineSpacing,spaceAbove,spaceBelow",
            }},
        ])

    # The existing subtitle stays editable and retains its black/blue runs.
    reqs.append({"updatePageElementTransform": {
        "objectId": SUBTITLE_ID,
        "applyMode": "ABSOLUTE",
        "transform": {"scaleX": 1.85148, "scaleY": 0.46656,
                      "translateX": 7599600, "translateY": 233920,
                      "unit": "EMU"},
    }})
    reqs.append({"updateTextStyle": {
        "objectId": SUBTITLE_ID,
        "textRange": {"type": "ALL"},
        "style": {"fontFamily": "Source Sans Pro",
                  "fontSize": {"magnitude": 60, "unit": "PT"}},
        "fields": "fontFamily,fontSize",
    }})
    return reqs


def geometry_correction_requests() -> list[dict]:
    """Align editable narrative boxes with source PDF word bounds."""
    reqs = [{"updatePageElementTransform": {
        "objectId": TITLE_ID,
        "applyMode": "ABSOLUTE",
        "transform": {"scaleX": 2.3283, "scaleY": 0.2963,
                      "translateX": 791210, "translateY": 247650,
                      "unit": "EMU"},
    }}]
    positions = [111.35, 206.35, 303.35, 358.35]
    for object_id, top in zip(BULLET_IDS, positions):
        reqs.append({"updatePageElementTransform": {
            "objectId": object_id,
            "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 3.81,
                          "scaleY": 0.3979 if object_id in BULLET_IDS[:2] else 0.2455,
                          "translateX": round(67.66 * 12700),
                          "translateY": round(top * 12700),
                          "unit": "EMU"},
        }})
    reqs.append({"updatePageElementTransform": {
        "objectId": SUBTITLE_ID,
        "applyMode": "ABSOLUTE",
        "transform": {"scaleX": 1.85148, "scaleY": 0.46656,
                      "translateX": 7599600, "translateY": 233920,
                      "unit": "EMU"},
    }})
    return reqs


def subtitle_size_correction_requests() -> list[dict]:
    """Restore the source's 60 pt Source Sans Pro subtitle after visual review."""
    return [{"updateTextStyle": {
        "objectId": SUBTITLE_ID,
        "textRange": {"type": "ALL"},
        "style": {"fontFamily": "Source Sans Pro",
                  "fontSize": {"magnitude": 60, "unit": "PT"}},
        "fields": "fontFamily,fontSize",
    }}]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--compact", action="store_true")
    ap.add_argument("--subtitle-size-correction", action="store_true")
    ap.add_argument("--geometry-correction", action="store_true")
    args = ap.parse_args()
    phase = ("geometry-correction" if args.geometry_correction else
             "subtitle-size-correction" if args.subtitle_size_correction else
             "editable-text-reconstruction")
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "slideObjectId": SLIDE_ID,
        "outputSlide": 93,
        "sourceSlideOrder": 33,
        "sourceReference": "slides/f26-pdfs/03-408st-Test-Anatomy.pdf page 32 (visual reference only)",
        "phase": phase,
        "requests": (geometry_correction_requests() if args.geometry_correction else
                     subtitle_size_correction_requests() if args.subtitle_size_correction else
                     repair_requests()),
    }, ensure_ascii=False, separators=(",", ":") if args.compact else None,
       indent=None if args.compact else 2))


if __name__ == "__main__":
    main()
