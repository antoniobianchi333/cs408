#!/usr/bin/env python3
"""Restore editable title and bullet text on Batch 2 output 95.

Test Anatomy Keynote source order 35 is a single static state with no decoded
builds. Google import flattened the title and six narrative bullet lines into
one large picture. This request generator removes only that narrative raster,
recreates the source text as editable native shapes, and retains the separate
integration diagram picture, the editable `(Old and Broke)` title label, the
blue rule, and the existing 9 pt speaker-note anchor.

The available Fall PDF page 34 predates the latest Keynote revision, so use it
as the best available visual reference and record the revision gap.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p36"
NARRATIVE_RASTER_ID = "p36_i574"

EMU_PER_PT = 12700
BASE_EMU = 3000000


def shape_box(object_id: str, x: float, y: float, width: float, height: float) -> dict:
    return {"createShape": {
        "objectId": object_id,
        "shapeType": "TEXT_BOX",
        "elementProperties": {
            "pageObjectId": SLIDE_ID,
            "size": {"width": {"magnitude": BASE_EMU, "unit": "EMU"},
                     "height": {"magnitude": BASE_EMU, "unit": "EMU"}},
            "transform": {"scaleX": width * EMU_PER_PT / BASE_EMU,
                          "scaleY": height * EMU_PER_PT / BASE_EMU,
                          "translateX": round(x * EMU_PER_PT),
                          "translateY": round(y * EMU_PER_PT),
                          "unit": "EMU"},
        },
    }}


def add_text(object_id: str, text: str, x: float, y: float,
             width: float, height: float, family: str, size: float,
             *, bold: bool = False, color: tuple[float, float, float] = (0, 0, 0),
             bullet_indent: float | None = None) -> list[dict]:
    reqs = [
        shape_box(object_id, x, y, width, height),
        {"insertText": {"objectId": object_id, "insertionIndex": 0, "text": text}},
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
                          "red": color[0], "green": color[1], "blue": color[2]}}}},
            "fields": "fontFamily,fontSize,bold,foregroundColor",
        }},
    ]
    if bullet_indent is not None:
        reqs.extend([
            {"createParagraphBullets": {
                "objectId": object_id,
                "textRange": {"type": "ALL"},
                "bulletPreset": "BULLET_DISC_CIRCLE_SQUARE",
            }},
            {"updateParagraphStyle": {
                "objectId": object_id,
                "textRange": {"type": "ALL"},
                "style": {"indentStart": {"magnitude": bullet_indent, "unit": "PT"},
                          "indentFirstLine": {"magnitude": 0.0, "unit": "PT"},
                          "lineSpacing": 100,
                          "spaceAbove": {"magnitude": 0.0, "unit": "PT"},
                          "spaceBelow": {"magnitude": 0.0, "unit": "PT"}},
                "fields": "indentStart,indentFirstLine,lineSpacing,spaceAbove,spaceBelow",
            }},
        ])
    return reqs


def repair_requests() -> list[dict]:
    # PDF2HTML positions are at 1.5x render scale; the 1024x768 reference page
    # maps to the 960x720 pt Google slide with a 0.9375 conversion ratio.
    # Thus screen coordinates in the PDF2HTML extract are multiplied by 0.625.
    reqs: list[dict] = [{"deleteObject": {"objectId": NARRATIVE_RASTER_ID}}]
    # Restore the imported editable subtitle family while preserving its
    # existing black/blue color runs.
    reqs.append({"updateTextStyle": {
        "objectId": "p36_i576",
        "textRange": {"type": "ALL"},
        "style": {"fontFamily": "Source Sans Pro"},
        "fields": "fontFamily",
    }})

    # The source bitmap's title is Century Gothic Bold, 71/1.5 pt. The existing
    # editable source subtitle `(Old and Broke)` and underline remain in place.
    reqs += add_text("r265_p36_title", "Sandwich Testing Strategy",
                     19.4, 20.0, 560.0, 62.0,
                     "Century Gothic", 47.33, bold=True)

    # Text frames and native paragraph bullets match source line baselines and
    # indent geometry. Do not type bullet characters into text.
    rows = [
        ("primary_1", "Combines top-down and bottom-up strategies.", 32.5, 137.0, 854.0, 58.0, "Gill Sans", 45.33, 33.8),
        ("primary_2", "The system is viewed as having three layers", 32.5, 194.0, 854.0, 58.0, "Gill Sans", 45.33, 33.8),
        ("secondary_1", "A target layer in the middle", 86.3, 249.0, 717.0, 50.0, "Gill Sans", 39.33, 26.8),
        ("secondary_2", "A layer above the target", 86.3, 298.0, 717.0, 50.0, "Gill Sans", 39.33, 26.8),
        ("secondary_3", "A layer below the target", 86.3, 347.0, 717.0, 50.0, "Gill Sans", 39.33, 26.8),
        ("primary_3", "Testing converges at the target layer.", 32.5, 400.0, 854.0, 58.0, "Gill Sans", 45.33, 33.8),
    ]
    for name, text, x, y, w, h, family, size, indent in rows:
        reqs += add_text(f"r265_p36_{name}_text", text, x, y, w, h,
                         family, size, color=(0.0, 0.0, 0.0),
                         bullet_indent=indent)
    return reqs


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compact", action="store_true")
    parser.add_argument("--correct-existing", action="store_true",
                        help="replace the current typed glyph objects with native paragraph bullets")
    parser.add_argument("--fit-correction", action="store_true",
                        help="correct title fit, list marker positions, wraps, and vertical spacing")
    args = parser.parse_args()
    if args.fit_correction:
        requests = [{"updateShapeProperties": {
            "objectId": "p36_i576",
            "shapeProperties": {"autofit": {"autofitType": "NONE"}},
            "fields": "autofit.autofitType",
        }}, {"updateTextStyle": {
            "objectId": "p36_i576", "textRange": {"type": "ALL"},
            "style": {"fontSize": {"magnitude": 60.0, "unit": "PT"}},
            "fields": "fontSize",
        }}]
        positions = [
            ("title", 14.4, 15.6, 700.0, 62.0),
            ("primary_1_text", 53.5, 130.1, 900.0, 58.0),
            ("primary_2_text", 53.5, 191.5, 900.0, 58.0),
            ("secondary_1_text", 107.5, 251.5, 780.0, 50.0),
            ("secondary_2_text", 107.5, 304.25, 780.0, 50.0),
            ("secondary_3_text", 107.5, 355.75, 780.0, 50.0),
            ("primary_3_text", 53.5, 410.6, 900.0, 58.0),
        ]
        for suffix, x, y, width, height in positions:
            object_id = "r265_p36_title" if suffix == "title" else f"r265_p36_{suffix}"
            requests.append({"updatePageElementTransform": {
                "objectId": object_id, "applyMode": "ABSOLUTE",
                "transform": {"scaleX": width * EMU_PER_PT / BASE_EMU,
                              "scaleY": height * EMU_PER_PT / BASE_EMU,
                              "translateX": round(x * EMU_PER_PT),
                              "translateY": round(y * EMU_PER_PT),
                              "unit": "EMU"},
            }})
            if suffix.endswith("_text"):
                primary = suffix.startswith("primary")
                indent = 12.8 if primary else 5.6
                requests.append({"updateParagraphStyle": {
                    "objectId": object_id, "textRange": {"type": "ALL"},
                    "style": {"indentStart": {"magnitude": indent, "unit": "PT"},
                              "indentFirstLine": {"magnitude": 0.0, "unit": "PT"}},
                    "fields": "indentStart,indentFirstLine",
                }})
        payload = {"presentationId": PRESENTATION_ID, "slideObjectId": SLIDE_ID,
                   "outputSlide": 95, "sourceSlideOrder": 35,
                   "phase": "fit-and-position-correction", "requests": requests}
        print(json.dumps(payload, ensure_ascii=False,
                         separators=(",", ":") if args.compact else None,
                         indent=None if args.compact else 2))
        return
    if args.correct_existing:
        requests = [{"deleteObject": {"objectId": f"r265_p36_{name}_bullet"}}
                    for name in ("primary_1", "primary_2", "secondary_1",
                                 "secondary_2", "secondary_3", "primary_3")]
        rows = [
            ("primary_1", 32.5, 137.0, 854.0, 58.0, 33.8),
            ("primary_2", 32.5, 194.0, 854.0, 58.0, 33.8),
            ("secondary_1", 86.3, 249.0, 717.0, 50.0, 26.8),
            ("secondary_2", 86.3, 298.0, 717.0, 50.0, 26.8),
            ("secondary_3", 86.3, 347.0, 717.0, 50.0, 26.8),
            ("primary_3", 32.5, 400.0, 854.0, 58.0, 33.8),
        ]
        requests.insert(0, {"updateTextStyle": {
            "objectId": "p36_i576", "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro"}, "fields": "fontFamily",
        }})
        for name, x, y, width, height, indent in rows:
            object_id = f"r265_p36_{name}_text"
            requests.extend([
                {"updatePageElementTransform": {
                    "objectId": object_id, "applyMode": "ABSOLUTE",
                    "transform": {"scaleX": width * EMU_PER_PT / BASE_EMU,
                                  "scaleY": height * EMU_PER_PT / BASE_EMU,
                                  "translateX": round(x * EMU_PER_PT),
                                  "translateY": round(y * EMU_PER_PT),
                                  "unit": "EMU"},
                }},
                {"createParagraphBullets": {
                    "objectId": object_id, "textRange": {"type": "ALL"},
                    "bulletPreset": "BULLET_DISC_CIRCLE_SQUARE",
                }},
                {"updateParagraphStyle": {
                    "objectId": object_id, "textRange": {"type": "ALL"},
                    "style": {"indentStart": {"magnitude": indent, "unit": "PT"},
                              "indentFirstLine": {"magnitude": 0.0, "unit": "PT"},
                              "lineSpacing": 100,
                              "spaceAbove": {"magnitude": 0.0, "unit": "PT"},
                              "spaceBelow": {"magnitude": 0.0, "unit": "PT"}},
                    "fields": "indentStart,indentFirstLine,lineSpacing,spaceAbove,spaceBelow",
                }},
            ])
        payload = {"presentationId": PRESENTATION_ID, "slideObjectId": SLIDE_ID,
                   "outputSlide": 95, "sourceSlideOrder": 35,
                   "phase": "native-bullet-correction", "requests": requests}
        print(json.dumps(payload, ensure_ascii=False,
                         separators=(",", ":") if args.compact else None,
                         indent=None if args.compact else 2))
        return
    payload = {
        "presentationId": PRESENTATION_ID,
        "slideObjectId": SLIDE_ID,
        "outputSlide": 95,
        "sourceSlideOrder": 35,
        "sourcePdfPage": "slides/f26-pdfs/03-408st-Test-Anatomy.pdf page 34 (available revision; newer Keynote content may differ)",
        "phase": "editable-narrative-reconstruction",
        "requests": repair_requests(),
    }
    print(json.dumps(payload, ensure_ascii=False,
                     separators=(",", ":") if args.compact else None,
                     indent=None if args.compact else 2))


if __name__ == "__main__":
    main()
