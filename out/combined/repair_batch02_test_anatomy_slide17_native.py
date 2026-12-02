#!/usr/bin/env python3
"""Generate native requests for the five Test Anatomy slide-17 build states.

The complete source slide is native ``p18`` at WIP page 47. Outputs 47–50 are
the first four cumulative states; the retained ``p18`` is state 5/5 at output
51. The five states reveal the testing phases in order: overview, setup, run,
check, cleanup. Preserve the editable title, code, body, source image, and
rule. Repair image/title layering with the same translucent wash used on the
preceding anatomy slides.

Run phases separately and revision-guard each write: duplicate and position,
trim the paragraph body, remove empty inherited bullets, then repair visual
layering. The script only emits JSON and makes no Drive calls.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p18"
SOURCE_ELEMENTS = (457, 459, 460, 461, 462)
OUTPUTS = tuple(range(47, 51))
CLONES = tuple(f"r247o{output}" for output in OUTPUTS)
INSERTION_INDEX = 46  # before retained p18, the complete 5/5 state at output 51
BODY_ELEMENT = 460
TRIM_END = 263  # preserve the original terminal newline at index 263
TRIM_STARTS = (59, 108, 157, 219)  # exact paragraph starts from native p18 readback


def object_map(source: str, target: str) -> dict[str, str]:
    return {
        source: target,
        **{f"{source}_i{element}": f"{target}_i{element}" for element in SOURCE_ELEMENTS},
    }


def duplicate_requests() -> list[dict]:
    requests = [
        {"duplicateObject": {"objectId": SOURCE_SLIDE,
                              "objectIds": object_map(SOURCE_SLIDE, clone)}}
        for clone in CLONES
    ]
    # Slides validates each move against the evolving slide order.
    requests.extend(
        {"updateSlidesPosition": {"slideObjectIds": [clone],
                                  "insertionIndex": INSERTION_INDEX + offset}}
        for offset, clone in enumerate(CLONES)
    )
    return requests


def content_requests() -> list[dict]:
    return [
        {"deleteText": {"objectId": f"{slide}_i{BODY_ELEMENT}",
                         "textRange": {"type": "FIXED_RANGE",
                                       "startIndex": trim_start,
                                       "endIndex": TRIM_END}}}
        for slide, trim_start in zip(CLONES, TRIM_STARTS)
    ]


def bullet_cleanup_requests() -> list[dict]:
    return [
        {"deleteParagraphBullets": {
            "objectId": f"{slide}_i{BODY_ELEMENT}",
            "textRange": {"type": "FIXED_RANGE",
                          "startIndex": trim_start,
                          "endIndex": trim_start + 1},
        }}
        for slide, trim_start in zip(CLONES, TRIM_STARTS)
    ]


def visual_repair_requests() -> list[dict]:
    requests = []
    for slide in (*CLONES, SOURCE_SLIDE):
        image = f"{slide}_i459"
        wash = f"{slide}_wash"
        foreground = [f"{slide}_i{element}" for element in (457, 460, 461, 462)]
        requests.extend([
            {"updatePageElementsZOrder": {
                "pageElementObjectIds": [image], "operation": "SEND_TO_BACK"}},
            {"createShape": {
                "objectId": wash,
                "shapeType": "RECTANGLE",
                "elementProperties": {
                    "pageObjectId": slide,
                    "size": {"width": {"magnitude": 13004800, "unit": "EMU"},
                             "height": {"magnitude": 9753600, "unit": "EMU"}},
                    "transform": {"scaleX": 1, "scaleY": 1,
                                  "translateX": 0, "translateY": 0, "unit": "EMU"},
                },
            }},
            {"updateShapeProperties": {
                "objectId": wash,
                "shapeProperties": {
                    "shapeBackgroundFill": {"solidFill": {
                        "color": {"rgbColor": {"red": 1, "green": 1, "blue": 1}},
                        "alpha": 0.80,
                    }},
                    "outline": {"propertyState": "NOT_RENDERED"},
                },
                "fields": "shapeBackgroundFill.solidFill,outline",
            }},
            {"updatePageElementsZOrder": {
                "pageElementObjectIds": foreground, "operation": "BRING_TO_FRONT"}},
        ])
    return requests


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("duplicate", "content", "bullets", "visual"))
    args = parser.parse_args()
    requests = {
        "duplicate": duplicate_requests,
        "content": content_requests,
        "bullets": bullet_cleanup_requests,
        "visual": visual_repair_requests,
    }[args.phase]()
    print(json.dumps({"presentationId": PRESENTATION_ID, "phase": args.phase,
                      "expectedOutputSlides": list(OUTPUTS),
                      "retainedFinalOutput": 51, "requests": requests},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
