#!/usr/bin/env python3
"""Emit native Google Slides repairs for Batch 2 output 253.

The R130 pilot established editable Source Sans Pro text styling, 72 pt
equivalence-class labels, and a source-matched affine transform for the
question callout. This generator applies those repairs to existing WIP slide
``p66`` and creates the missing editable ``b4`` label. It does not change
slide order or use image fallbacks.
"""
from __future__ import annotations

import json
import math
import argparse

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE = "p66"
TITLE = "p66_i1152"
BODY = "p66_i1153"
BLACK_BOX = "p66_i1155"
QUESTION = "p66_i1262"
LABELS = {
    "p66_i1258": (2235960, 5885280),
    "p66_i1259": (2423880, 7298640),
    "p66_i1260": (2064240, 8049600),
}
PURPLE = {"red": 0.48235294, "green": 0.21568628, "blue": 0.5019608}
DARK_GRAY = {"red": 0.18, "green": 0.18, "blue": 0.18}
BLUE = {"red": 0.1882353, "green": 0.56078434, "blue": 0.8156863}
ARROWHEAD_TRIANGLES = (
    ((401.6875, 504.464844), (412.152344, 502.082031), (403.96875, 495.136719)),
    ((370.441406, 591.746094), (380.949219, 589.574219), (372.90625, 582.46875)),
    ((393.609375, 686.039062), (396.464844, 675.691406), (386.476562, 679.613281)),
    ((336.105469, 648.953125), (340.039062, 638.96875), (329.691406, 641.808594)),
    ((661.1875, 505.40625), (671.53125, 502.535156), (663.027344, 495.984375)),
    ((511.640625, 535.796875), (522.117188, 533.46875), (513.964844, 526.484375)),
    ((586.039062, 569.320312), (596.296875, 566.15625), (587.613281, 559.851562)),
    ((694.238281, 572.789062), (703.835938, 567.988281), (694.238281, 563.191406)),
    ((650.132812, 637.566406), (659.777344, 632.859375), (650.226562, 627.96875)),
    ((657.015625, 647.972656), (661.886719, 638.410156), (651.3125, 640.253906)),
    ((619.164062, 692.957031), (627.460938, 686.148438), (617.035156, 683.597656)),
    ((502.589844, 655.433594), (510.886719, 648.628906), (500.460938, 646.074219)),
    ((837.449219, 524.625), (846.785156, 519.332031), (836.945312, 515.039062)),
    ((836.695312, 516.988281), (847.363281, 515.789062), (840.003906, 507.976562)),
    ((812.226562, 579.085938), (819.554688, 571.242188), (808.882812, 570.085938)),
    ((729.558594, 626.917969), (740.078125, 624.792969), (732.066406, 617.652344)),
    ((822.75, 586.183594), (823.453125, 575.472656), (814.464844, 581.335938)),
    ((852.738281, 641.359375), (861.09375, 634.621094), (850.691406, 631.976562)),
    ((458.839844, 683.515625), (464.863281, 674.632812), (454.144531, 675.144531)),
)
BODY_PARAGRAPHS = ((0, 84), (84, 191), (191, 263))
BODY_RUNS = ((0, 83, 36), (84, 190, 34), (191, 262, 34))
BODY_BOLD = ((22, 39), (107, 117), (130, 140), (256, 261))


def text_style(object_id: str, start: int, end: int, style: dict,
               fields: str) -> dict:
    return {"updateTextStyle": {
        "objectId": object_id,
        "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                      "endIndex": end},
        "style": style,
        "fields": fields,
    }}


def label_requests(object_id: str, x: int, y: int) -> list[dict]:
    return [
        {"updateTextStyle": {
            "objectId": object_id,
            "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "fontSize": {"magnitude": 28, "unit": "PT"},
                      "bold": True,
                      "foregroundColor": {"opaqueColor": {"rgbColor": PURPLE}}},
            "fields": "fontFamily,fontSize,bold,foregroundColor",
        }},
        text_style(object_id, 1, 2, {"baselineOffset": "SUBSCRIPT"},
                   "baselineOffset"),
        {"updateParagraphStyle": {
            "objectId": object_id,
            "textRange": {"type": "ALL"},
            "style": {"alignment": "CENTER"},
            "fields": "alignment",
        }},
        {"updatePageElementTransform": {
            "objectId": object_id,
            "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 0.3048, "scaleY": 0.3054,
                          "translateX": x - 457200,
                          "translateY": y, "unit": "EMU"},
        }},
    ]


def arrowhead_request(index: int, points: tuple[tuple[float, float], ...],
                      *, object_prefix: str = "arrow") -> list[dict]:
    """Create an editable black triangle from the source PDF triangle vertices."""
    (base1_x, base1_y), (tip_x, tip_y), (base2_x, base2_y) = points
    base_x, base_y = (base1_x + base2_x) / 2, (base1_y + base2_y) / 2
    dx, dy = tip_x - base_x, tip_y - base_y
    altitude = (dx * dx + dy * dy) ** 0.5
    width = ((base1_x - base2_x) ** 2 + (base1_y - base2_y) ** 2) ** 0.5
    # A preset triangle points up. Rotate it so its tip lands on the measured
    # source vertex and its base runs through the measured source base center.
    theta = math.atan2(dy, dx) + math.pi / 2
    cos_t, sin_t = math.cos(theta), math.sin(theta)
    object_id = f"r191o253_{object_prefix}{index:02d}"
    return [
        {"createShape": {
            "objectId": object_id, "shapeType": "TRIANGLE",
            "elementProperties": {
                "pageObjectId": SLIDE,
                "size": {"width": {"magnitude": width, "unit": "PT"},
                         "height": {"magnitude": altitude, "unit": "PT"}},
                "transform": {
                    "scaleX": cos_t, "scaleY": cos_t,
                    "shearX": -sin_t, "shearY": sin_t,
                    "translateX": tip_x - cos_t * width / 2,
                    "translateY": tip_y - sin_t * width / 2,
                    "unit": "PT",
                },
            },
        }},
        {"updateShapeProperties": {
            "objectId": object_id,
            "shapeProperties": {
                "shapeBackgroundFill": {"solidFill": {
                    "color": {"rgbColor": {"red": 0, "green": 0, "blue": 0}},
                    "alpha": 1}},
                "outline": {"propertyState": "NOT_RENDERED"},
            },
            "fields": "shapeBackgroundFill,outline.propertyState",
        }},
    ]


def build_arrowhead_requests(*, create_shapes: bool = True,
                             replace_shapes: bool = False) -> list[dict]:
    requests: list[dict] = []
    if replace_shapes:
        requests.extend({"deleteObject": {"objectId": f"r191o253_arrow{i:02d}"}}
                        for i in range(1, len(ARROWHEAD_TRIANGLES) + 1))
    for index, triangle in enumerate(ARROWHEAD_TRIANGLES, start=1):
        shaped = arrowhead_request(index, triangle,
                                   object_prefix="arrowfix" if replace_shapes else "arrow")
        if create_shapes:
            requests.extend(shaped)
        else:
            transform = shaped[0]["createShape"]["elementProperties"]["transform"]
            requests.append({"updatePageElementTransform": {
                "objectId": f"r191o253_arrow{index:02d}",
                "applyMode": "ABSOLUTE", "transform": transform,
            }})
    return requests


def build_requests(*, skip_b4: bool = False, arrowheads_only: bool = False) -> list[dict]:
    if arrowheads_only:
        return build_arrowhead_requests(create_shapes=False)
    req: list[dict] = [
        {"updateTextStyle": {
            "objectId": TITLE, "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "fontSize": {"magnitude": 59, "unit": "PT"}},
            "fields": "fontFamily,fontSize",
        }},
        {"updateTextStyle": {
            "objectId": BODY, "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro"},
            "fields": "fontFamily",
        }},
    ]
    # Google imports the list glyph too large unless paragraph styling is set
    # first. Restore narrative run sizes after that, leaving glyphs at 16.2 pt.
    for start, end in BODY_PARAGRAPHS:
        req.append(text_style(BODY, start, end,
            {"fontSize": {"magnitude": 16.2, "unit": "PT"}}, "fontSize"))
    for start, end, size in BODY_RUNS:
        req.append(text_style(BODY, start, end,
            {"fontFamily": "Source Sans Pro",
             "fontSize": {"magnitude": size, "unit": "PT"}},
            "fontFamily,fontSize"))
    for start, end in BODY_BOLD:
        req.append(text_style(BODY, start, end, {"bold": True}, "bold"))
    req.extend([
        text_style(BODY, 22, 39,
            {"foregroundColor": {"opaqueColor": {"rgbColor": BLUE}}},
            "foregroundColor"),
        text_style(BODY, 256, 261,
            {"foregroundColor": {"opaqueColor": {"rgbColor": PURPLE}}},
            "foregroundColor"),
        text_style(BODY, 241, 244,
            {"foregroundColor": {"opaqueColor": {"rgbColor": {"red": 0,
                                                                  "green": 0,
                                                                  "blue": 0}}}},
            "foregroundColor"),
    ])
    for object_id, (x, y) in LABELS.items():
        req.extend(label_requests(object_id, x, y))

    # The R130 pilot had four labels; the full WIP import omitted b4 entirely.
    # Match the pilot's editable text box dimensions and placement.
    if not skip_b4:
        req.extend([
        {"createShape": {
            "objectId": "r191o253_b4",
            "shapeType": "TEXT_BOX",
            "elementProperties": {
                "pageObjectId": SLIDE,
                "size": {"width": {"magnitude": 3000000, "unit": "EMU"},
                         "height": {"magnitude": 3000000, "unit": "EMU"}},
                "transform": {"scaleX": 0.3048, "scaleY": 0.3054,
                              "translateX": 1352550, "translateY": 8845560,
                              "unit": "EMU"},
            },
        }},
        {"insertText": {"objectId": "r191o253_b4", "insertionIndex": 0,
                         "text": "b4"}},
        {"updateTextStyle": {
            "objectId": "r191o253_b4", "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "fontSize": {"magnitude": 28, "unit": "PT"},
                      "bold": True,
                      "foregroundColor": {"opaqueColor": {"rgbColor": PURPLE}}},
            "fields": "fontFamily,fontSize,bold,foregroundColor",
        }},
        text_style("r191o253_b4", 1, 2, {"baselineOffset": "SUBSCRIPT"},
                   "baselineOffset"),
        {"updateParagraphStyle": {
            "objectId": "r191o253_b4", "textRange": {"type": "ALL"},
            "style": {"alignment": "CENTER"}, "fields": "alignment",
        }},
        ])
    req.extend([
        {"updateTextStyle": {
            "objectId": BLACK_BOX, "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "fontSize": {"magnitude": 106, "unit": "PT"},
                      "foregroundColor": {"opaqueColor": {"rgbColor": DARK_GRAY}}},
            "fields": "fontFamily,fontSize,foregroundColor",
        }},
        {"updateParagraphStyle": {
            "objectId": BLACK_BOX, "textRange": {"type": "ALL"},
            "style": {"alignment": "CENTER"}, "fields": "alignment",
        }},
        {"updateTextStyle": {
            "objectId": QUESTION, "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "fontSize": {"magnitude": 32, "unit": "PT"}},
            "fields": "fontFamily,fontSize",
        }},
        text_style(QUESTION, 37, 40, {"bold": True}, "bold"),
        {"updateParagraphStyle": {
            "objectId": QUESTION, "textRange": {"type": "ALL"},
            "style": {"alignment": "CENTER"}, "fields": "alignment",
        }},
        {"updatePageElementTransform": {
            "objectId": QUESTION, "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 1.562, "scaleY": 0.445,
                          "shearX": 0.1027, "shearY": -0.3606,
                          "translateX": 7835400, "translateY": 3230280,
                          "unit": "EMU"},
        }},
    ])
    req.extend(build_arrowhead_requests())
    return req


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--skip-b4", action="store_true",
                        help="do not create b4 when it is already present")
    parser.add_argument("--arrowheads-only", action="store_true",
                        help="emit only the source-matched native arrowheads")
    parser.add_argument("--replace-arrowheads", action="store_true",
                        help="delete the first-pass arrowheads and recreate corrected shapes")
    args = parser.parse_args()
    requests = (build_arrowhead_requests(create_shapes=True, replace_shapes=True)
                if args.replace_arrowheads else
                build_requests(skip_b4=args.skip_b4,
                               arrowheads_only=args.arrowheads_only))
    print(json.dumps(requests,
                      ensure_ascii=False, separators=(",", ":")))
