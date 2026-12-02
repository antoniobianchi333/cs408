#!/usr/bin/env python3
"""Generate native requests for the five Test Anatomy slide-18 build states.

The complete source slide is native ``p19`` at WIP page 52. Outputs 52–55 are
the first four cumulative body states; retained ``p19`` becomes output 56 / 5/5.
The text sequence is setup granularity, test double, Pros, control behavior,
and testing missing implementations. Preserve the editable title, code, list,
rules, background image, and source poster image.

Run phases separately and revision-guard each write: duplicate and position,
trim at native paragraph boundaries, remove empty inherited bullets, then
repair background/title layering. The script only emits JSON and makes no
Drive calls.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p19"
SOURCE_ELEMENTS = (463, 465, 466, 467, 468, 469, 470)
OUTPUTS = tuple(range(52, 56))
CLONES = tuple(f"r248o{output}" for output in OUTPUTS)
INSERTION_INDEX = 51  # before retained p19, the complete 5/5 state at output 56
BODY_ELEMENT = 467
TRIM_END = 196  # preserve the original terminal newline at index 196
TRIM_STARTS = (51, 99, 106, 154)  # exact paragraph starts from native p19 readback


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
        wash = f"{slide}_wash"
        requests.extend([
            {"updatePageElementsZOrder": {
                "pageElementObjectIds": [f"{slide}_i465"], "operation": "SEND_TO_BACK"}},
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
                "pageElementObjectIds": [f"{slide}_i{element}" for element in (463, 466, 467, 468, 469, 470)],
                "operation": "BRING_TO_FRONT"}},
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
                      "retainedFinalOutput": 56, "requests": requests},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
