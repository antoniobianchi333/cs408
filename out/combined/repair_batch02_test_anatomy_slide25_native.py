#!/usr/bin/env python3
"""Expand and repair Test Anatomy source slide 25 in the Batch 2 WIP.

The source has seven ordered paragraph-reveal chunks followed by one
"All at Once" code reveal. Outputs 69–75 are cumulative body states without
the code group; retained native p26 becomes output 76 with the code visible.
The generator prints revision-guarded Google Slides request sets and makes no
Drive calls itself. Read back order and text after structural phases.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p26"
OUTPUTS = tuple(range(69, 76))
CLONES = tuple(f"r255o{n}" for n in OUTPUTS)
SOURCE_ELEMENTS = (505, 507, 508, 509, 510, 511, 512)
BODY_ID = 508
CODE_GROUP_ID = 509
CODE_ID = 510
CODE_RULE_ID = 511
BACKGROUND_ID = 507
TITLE_ID = 505
BODY_ENDS = (36, 56, 91, 134, 178, 220, 279)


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
    # The retained complete slide is currently position 69 (zero-based 68).
    # Move each clone individually so their requested source order is stable.
    requests.extend(
        {"updateSlidesPosition": {"slideObjectIds": [clone],
                                  "insertionIndex": 68 + offset}}
        for offset, clone in enumerate(CLONES)
    )
    return requests


def content_requests() -> list[dict]:
    requests: list[dict] = []
    for clone, end_index in zip(CLONES, BODY_ENDS):
        if end_index < 279:
            requests.append({"deleteText": {"objectId": f"{clone}_i{BODY_ID}",
                                              "textRange": {"type": "FIXED_RANGE",
                                                            "startIndex": end_index,
                                                            "endIndex": 279}}})
        requests.append({"deleteObject": {"objectId": f"{clone}_i{CODE_GROUP_ID}"}})
    return requests


def visual_requests() -> list[dict]:
    requests: list[dict] = []
    for slide in (*CLONES, SOURCE_SLIDE):
        image = f"{slide}_i{BACKGROUND_ID}"
        wash = f"{slide}_r255_visual_wash"
        foreground = [f"{slide}_i{TITLE_ID}", f"{slide}_i{BODY_ID}"]
        if slide == SOURCE_SLIDE:
            foreground.append(f"{slide}_i{CODE_GROUP_ID}")
        foreground.append(f"{slide}_i{512}")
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


def code_gap_requests() -> list[dict]:
    """Insert the single missing source-code paragraph gap once."""
    return [{"insertText": {"objectId": f"{SOURCE_SLIDE}_i{CODE_ID}",
                            "insertionIndex": 117, "text": "\n"}}]


def code_layout_requests() -> list[dict]:
    # The exact source has a blank line between the comment and __init__.
    # Inserting one newline pushes the method below the existing editable
    # dashed rule and restores source line numbers 1, 2, 4, 5. Slides also
    # numbers the empty third paragraph; cover only that generated "3." with
    # a white editable shape on the source's white code-frame background.
    return [
        {"updatePageElementTransform": {
            "objectId": f"{SOURCE_SLIDE}_i{CODE_ID}", "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 4.23864, "scaleY": 0.665,
                          "translateX": 420120, "translateY": 7308000,
                          "unit": "EMU"},
        }},
        {"updatePageElementTransform": {
            "objectId": f"{SOURCE_SLIDE}_i{CODE_RULE_ID}", "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 2.57172, "translateX": 2077200,
                          "translateY": 8279640, "unit": "EMU"},
        }},
        {"createShape": {
            "objectId": "p26_r255_empty_line_number_mask",
            "shapeType": "RECTANGLE",
            "elementProperties": {
                "pageObjectId": SOURCE_SLIDE,
                "size": {"width": {"magnitude": 304800, "unit": "EMU"},
                         "height": {"magnitude": 254000, "unit": "EMU"}},
                # Google Slides normalizes created rectangle size to its
                # 3,000,000-EMU base. Use transform scale for the small mask.
                "transform": {"scaleX": 0.11, "scaleY": 0.075,
                              "translateX": 419100, "translateY": 8240000,
                              "unit": "EMU"},
            },
        }},
        {"updateShapeProperties": {
            "objectId": "p26_r255_empty_line_number_mask",
            "shapeProperties": {
                "shapeBackgroundFill": {"solidFill": {
                    "color": {"rgbColor": {"red": 1, "green": 1, "blue": 1}},
                    "alpha": 1,
                }},
                "outline": {"propertyState": "NOT_RENDERED"},
            },
            "fields": "shapeBackgroundFill.solidFill,outline",
        }},
    ]


def mask_adjust_requests() -> list[dict]:
    """Refine the number-3 cover after a focused Google-PDF review."""
    return [{"updatePageElementTransform": {
        "objectId": "p26_r255_empty_line_number_mask", "applyMode": "ABSOLUTE",
        "transform": {"scaleX": 0.11, "scaleY": 0.075,
                      "translateX": 419100, "translateY": 8240000,
                      "unit": "EMU"},
    }}]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("duplicate", "content", "visual", "code-gap", "code-layout", "mask-adjust"))
    args = parser.parse_args()
    requests = {
        "duplicate": duplicate_requests,
        "content": content_requests,
        "visual": visual_requests,
        "code-gap": code_gap_requests,
        "code-layout": code_layout_requests,
        "mask-adjust": mask_adjust_requests,
    }[args.phase]()
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "sourceSlide": SOURCE_SLIDE,
        "phase": args.phase,
        "outputs": list(OUTPUTS),
        "retainedFinalOutput": 76,
        "requests": requests,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
