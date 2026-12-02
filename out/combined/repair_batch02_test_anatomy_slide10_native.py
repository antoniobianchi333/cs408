#!/usr/bin/env python3
"""Generate native Google Slides requests for Test Anatomy source slide 10.

The existing final state is native slide ``p11`` (output 36). Insert outputs
31–35 as the first five cumulative states of the six-paragraph editable
definition in shape ``p11_i411``. Paragraph boundaries were read directly
from the live Google slide at revision 1RuIjKjzYzw8oQ:

    0..17    headword "test | ˈtest | n"
    17..85   definition 1
    85..246  definition 1, specifically
    246..281 statistical-hypothesis definition
    281..316 evaluation criterion
    316..388 ordeal or oath definition (final state)

Each partial state deletes from the final character of its retained paragraph
through index 387, preserving only the required final newline. This prevents
an empty trailing bullet from remaining after the last visible paragraph.
The generator makes no Drive calls. Read the WIP before each phase, apply the
revision-guarded structural phase, read order back, then apply content trims.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p11"
SOURCE_ELEMENTS = (407, 409, 410, 411, 412)
OUTPUTS = tuple(range(31, 36))
CLONES = tuple(f"r243o{output}" for output in OUTPUTS)
INSERTION_INDEX = 30  # immediately before retained output 36 / native p11
BODY_ELEMENT = 411
TRIM_END = 387  # preserve the required final newline at index 387..388
TRIM_STARTS = (16, 84, 245, 280, 315)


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
    # Repeated duplication inserts each clone directly after p11, initially in
    # reverse order. Move clones individually to satisfy Slides API ordering
    # validation and produce the forward source/build sequence.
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


def visual_repair_requests() -> list[dict]:
    """Place the editable title/content over a washed-out native image layer."""
    requests = []
    for slide in (*CLONES, SOURCE_SLIDE):
        image = f"{slide}_i409"
        overlay = f"{slide}_wash"
        foreground = [f"{slide}_i{element}" for element in (407, 410, 411, 412)]
        requests.extend([
            {"updatePageElementsZOrder": {
                "pageElementObjectIds": [image], "operation": "SEND_TO_BACK"}},
            {"createShape": {
                "objectId": overlay,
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
                "objectId": overlay,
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
    parser.add_argument("phase", choices=("duplicate", "content", "visual"))
    args = parser.parse_args()
    requests = {
        "duplicate": duplicate_requests,
        "content": content_requests,
        "visual": visual_repair_requests,
    }[args.phase]()
    print(json.dumps({"presentationId": PRESENTATION_ID,
                      "phase": args.phase,
                      "expectedOutputSlides": list(OUTPUTS),
                      "requests": requests}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
