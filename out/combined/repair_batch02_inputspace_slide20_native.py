#!/usr/bin/env python3
"""Emit revision-guarded native Slides requests for Batch 2 output 232.

Input Space Partitioning Keynote slide 20 / exact Fall PDF page 20 is a single
static slide. The existing full-WIP slide remains editable. Restore the
Source Sans Pro title, prose, and decision-tree labels without changing mixed
formula runs, emphasis, color, size, or paragraph formatting. Widen the four
tree labels using dimensions verified in the R122 pilot and preserve each
box's center. This script only emits JSON and makes no Drive calls.

Before applying, read the live presentation revision and target slide. The
default target is p60 at WIP page 114; pass another slide ID only after native
readback confirms it represents output 232.

Examples:
  python3 out/combined/repair_batch02_inputspace_slide20_native.py style
  python3 out/combined/repair_batch02_inputspace_slide20_native.py geometry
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
ELEMENT_SIZE_WIDTH = 3_000_000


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
    parser.add_argument("phase", choices=("style", "geometry", "all"))
    parser.add_argument("--slide-id", default=DEFAULT_SLIDE_ID)
    args = parser.parse_args()
    requests: list[dict] = []
    if args.phase in ("style", "all"):
        requests.extend(style_requests(args.slide_id))
    if args.phase in ("geometry", "all"):
        requests.extend(geometry_requests(args.slide_id))
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "slideId": args.slide_id,
        "phase": args.phase,
        "requests": requests,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
