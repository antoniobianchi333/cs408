#!/usr/bin/env python3
"""Emit revision-guarded native Slides requests for Batch 2 output 232.

Input Space Partitioning Keynote slide 20 / exact Fall PDF page 20 is a single
static slide. The existing full-WIP slide remains editable. Restore the
Source Sans Pro title, prose, and decision-tree labels while preserving mixed
formula runs, color, size, underline, and paragraph formatting. Restore bold
on "predicate" and "One solution" after the font-family update, which resets
bold in Google Slides. Widen the four tree labels using dimensions verified
in the R122 pilot and preserve each box's center. This script only emits JSON
and makes no Drive calls.

Before applying, read the live presentation revision and target slide. The
default target is p60 at WIP page 114; pass another slide ID only after native
readback confirms it represents output 232.

Examples:
  python3 out/combined/repair_batch02_inputspace_slide20_native.py style
  python3 out/combined/repair_batch02_inputspace_slide20_native.py geometry
  python3 out/combined/repair_batch02_inputspace_slide20_native.py curve
  python3 out/combined/repair_batch02_inputspace_slide20_native.py diagram
"""

from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
DEFAULT_SLIDE_ID = "p60"
SOURCE_SANS_PRO_ELEMENTS = (669, 672, 673, 675, 678, 680, 684, 685, 686)
BODY_PROSE_RANGES = ((0, 152), (201, 272))

# The R122 pilot's four widths, applied to the matching p60 tree labels. All
# boxes stay centered; height and vertical placement are unchanged.
LABEL_GEOMETRY = {
    672: {"width": 1_450_000, "center_x": 5_407_740, "translate_y": 6_791_040},
    673: {"width": 1_450_000, "center_x": 7_380_540, "translate_y": 6_791_040},
    678: {"width": 2_100_000, "center_x": 5_729_220, "translate_y": 7_991_640},
    680: {"width": 2_100_000, "center_x": 8_280_540, "translate_y": 7_991_640},
}
# Exact visible branch endpoints transcribed from the Fall page-20 vector PDF
# at 72 pt per inch. Each source path places its arrow at the child endpoint.
# The nearly straight cubic branches are replaced with editable straight
# Slides lines. Google's native CURVED preset does not preserve the last
# branch's shallow Bézier: it bends through the descending-order label. Keep
# that branch editable as a 24-segment native line chain sampled from the
# exact PDF Bézier, with an arrowhead only on the first segment.
DIAGRAM_BRANCHES = {
    670: {"start": (469.082031, 585.765625), "end": (495.660156, 547.148438), "category": "STRAIGHT"},
    671: {"start": (543.062500, 593.406250), "end": (511.292969, 547.156250), "category": "STRAIGHT"},
    677: {"start": (600.906250, 685.816406), "end": (562.932900, 623.638200), "category": "STRAIGHT"},
    679: {"start": (518.996094, 677.304688), "end": (548.988281, 623.894531), "category": "STRAIGHT"},
    682: {"start": (564.148438, 763.199219), "end": (603.761719, 715.538690), "category": "STRAIGHT"},
    683: {"start": (616.894531, 761.386719), "end": (613.629000, 718.683420), "category": "STRAIGHT"},
}
DIAGRAM_CURVE = {
    # The PDF path is M 373.22525,48.598431 L 372.709625,47.739056
    # C 345.932281,19.551556 221.694,3.637494 -0.0013125,0.000775,
    # translated by (626.3685,705.13985) points.
    "start": (999.593750, 753.738281),
    "bezier_start": (999.078125, 752.878906),
    "control1": (972.300781, 724.691406),
    "control2": (848.062500, 708.777344),
    "end": (626.3671875, 705.140625),
    "segments": 24,
}
EMU_PER_POINT = 12_700
ELEMENT_SIZE_WIDTH = 3_000_000


def create_line_requests(object_id: str, slide_id: str,
                         start: tuple[float, float], end: tuple[float, float],
                         *, arrow: bool) -> list[dict]:
    start_x, start_y = start
    end_x, end_y = end
    dx, dy = end_x - start_x, end_y - start_y
    return [
        {"createLine": {
            "objectId": object_id,
            "category": "STRAIGHT",
            "elementProperties": {
                "pageObjectId": slide_id,
                "size": {
                    "width": {"magnitude": ELEMENT_SIZE_WIDTH, "unit": "EMU"},
                    "height": {"magnitude": ELEMENT_SIZE_WIDTH, "unit": "EMU"},
                },
                "transform": {
                    "scaleX": dx * EMU_PER_POINT / ELEMENT_SIZE_WIDTH,
                    "scaleY": dy * EMU_PER_POINT / ELEMENT_SIZE_WIDTH,
                    "translateX": start_x * EMU_PER_POINT,
                    "translateY": start_y * EMU_PER_POINT,
                    "unit": "EMU",
                },
            },
        }},
        {"updateLineProperties": {
            "objectId": object_id,
            "lineProperties": {
                "lineFill": {"solidFill": {"color": {"rgbColor": {"red": 0, "green": 0, "blue": 0}}}},
                "weight": {"magnitude": 2, "unit": "PT"},
                "startArrow": "FILL_ARROW" if arrow else "NONE",
            },
            "fields": "lineFill,weight,startArrow",
        }},
    ]


def bezier_point(t: float) -> tuple[float, float]:
    u = 1 - t
    p0 = DIAGRAM_CURVE["bezier_start"]
    p1 = DIAGRAM_CURVE["control1"]
    p2 = DIAGRAM_CURVE["control2"]
    p3 = DIAGRAM_CURVE["end"]
    return tuple(
        u**3 * p0[axis] + 3 * u**2 * t * p1[axis]
        + 3 * u * t**2 * p2[axis] + t**3 * p3[axis]
        for axis in (0, 1)
    )


def diagram_requests(slide_id: str) -> list[dict]:
    requests: list[dict] = []
    created_ids = []
    for source_element, branch in DIAGRAM_BRANCHES.items():
        object_id = f"r185tree{source_element}"
        created_ids.append(object_id)
        requests.extend(create_line_requests(object_id, slide_id,
                                             branch["start"], branch["end"],
                                             arrow=True))
    requests.extend(curve_requests(slide_id, replace_existing=False))
    requests.extend({"updateShapeProperties": {
        "objectId": f"{slide_id}_i{source_element}",
        "shapeProperties": {"outline": {"propertyState": "NOT_RENDERED"}},
        "fields": "outline.propertyState",
    }} for source_element in (670, 671, 677, 679, 682, 683))
    requests.append({"updatePageElementsZOrder": {
        "pageElementObjectIds": created_ids,
        "operation": "SEND_TO_BACK",
    }})
    return requests


def curve_requests(slide_id: str, *, replace_existing: bool) -> list[dict]:
    requests: list[dict] = []
    created_ids = []
    # The Slides CURVED preset has incompatible control points. Replace it
    # with straight, editable chords following the exact source Bézier.
    if replace_existing:
        requests.append({"deleteObject": {"objectId": "r185tree681"}})
    previous = DIAGRAM_CURVE["start"]
    for segment in range(1, DIAGRAM_CURVE["segments"] + 1):
        point = bezier_point(segment / DIAGRAM_CURVE["segments"])
        object_id = f"r185tree681s{segment:02d}"
        created_ids.append(object_id)
        requests.extend(create_line_requests(object_id, slide_id, previous, point,
                                             arrow=(segment == 1)))
        previous = point
    requests.append({"updateShapeProperties": {
        "objectId": f"{slide_id}_i681",
        "shapeProperties": {"outline": {"propertyState": "NOT_RENDERED"}},
        "fields": "outline.propertyState",
    }})
    requests.append({"updatePageElementsZOrder": {
        "pageElementObjectIds": created_ids,
        "operation": "SEND_TO_BACK",
    }})
    return requests


def style_request(object_id: str, start: int | None = None,
                  end: int | None = None) -> dict:
    text_range = {"type": "ALL"} if start is None else {
        "type": "FIXED_RANGE", "startIndex": start, "endIndex": end,
    }
    return {"updateTextStyle": {
        "objectId": object_id,
        "textRange": text_range,
        "style": {"fontFamily": "Source Sans Pro"},
        "fields": "fontFamily",
    }}


def style_requests(slide_id: str) -> list[dict]:
    title = f"{slide_id}_i663"
    body = f"{slide_id}_i664"
    requests = [style_request(title)]
    requests.extend(style_request(body, start, end)
                    for start, end in BODY_PROSE_RANGES)
    requests.extend(style_request(f"{slide_id}_i{element}")
                    for element in SOURCE_SANS_PRO_ELEMENTS)
    requests.extend({"updateTextStyle": {
        "objectId": body,
        "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
        "style": {"bold": True},
        "fields": "bold",
    }} for start, end in ((27, 36), (201, 213)))
    return requests


def geometry_requests(slide_id: str) -> list[dict]:
    requests = []
    for element, spec in LABEL_GEOMETRY.items():
        width = spec["width"]
        requests.append({"updatePageElementTransform": {
            "objectId": f"{slide_id}_i{element}",
            "applyMode": "ABSOLUTE",
            "transform": {
                "scaleX": width / ELEMENT_SIZE_WIDTH,
                "scaleY": 0.3054,
                "translateX": spec["center_x"] - width / 2,
                "translateY": spec["translate_y"],
                "unit": "EMU",
            },
        }})
    return requests


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("style", "geometry", "curve", "diagram", "all"))
    parser.add_argument("--slide-id", default=DEFAULT_SLIDE_ID)
    args = parser.parse_args()
    requests: list[dict] = []
    if args.phase in ("style", "all"):
        requests.extend(style_requests(args.slide_id))
    if args.phase in ("geometry", "all"):
        requests.extend(geometry_requests(args.slide_id))
    if args.phase == "curve":
        requests.extend(curve_requests(args.slide_id, replace_existing=True))
    if args.phase in ("diagram", "all"):
        requests.extend(diagram_requests(args.slide_id))
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "slideId": args.slide_id,
        "phase": args.phase,
        "requests": requests,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
