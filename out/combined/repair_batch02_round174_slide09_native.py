#!/usr/bin/env python3
"""Emit native Google Slides requests for Batch 2 outputs 170–178.

Input Space Keynote slide 9 / Fall PDF page 9 has nine ordered cumulative
states. The current full WIP contains its final source slide at ``p49``.
Duplicate ``p49`` eight times, retain source paragraph prefixes, and remove
callouts/arrows until their build chunks appear. Replace the two imported
oversized custom arrow paths with editable native line objects using the
source-matched bounds and direction established in Round 112.

This script only emits API request JSON. Read the live revision before each
phase, verify duplicate IDs/order after the structural phase, then apply the
content phase with a fresh revision guard.
"""

from __future__ import annotations

import argparse
import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE = "p49"
ELEMENTS = tuple(f"{SOURCE}_i{i}" for i in range(434, 444))
CLONES = tuple(f"r174o{output}" for output in range(170, 178))
INSERTION_INDEX = 59  # final source state at WIP page 60, before source page 10
TEXT_END_BEFORE_FINAL_NEWLINE = 351
STATE_ENDS = {
    "r174o170": 134,
    "r174o171": 190,
    "r174o172": 243,
    "r174o173": 243,
    "r174o174": 243,
    "r174o175": 243,
    "r174o176": 243,
    "r174o177": 296,
}
HIDDEN_OBJECTS = {
    "r174o170": (438, 439, 442, 443),
    "r174o171": (438, 439, 442, 443),
    "r174o172": (438, 439, 442, 443),
    "r174o173": (438, 442, 443),
    "r174o174": (442, 443),
    "r174o175": (443,),
    "r174o176": (),
    "r174o177": (),
    SOURCE: (),
}
ARROWS = {
    438: {
        "bounds_pt": (325.7193, 416.4567, 300.4159, 222.3480),
        "color": {"red": 0.1882353, "green": 0.56078434, "blue": 0.8156863},
        # From the lower-right callout to the upper-left “Choose” target.
        "scale": (-1, -1),
        "translate_corner": "bottom_right",
    },
    443: {
        "bounds_pt": (349.3282, 419.3286, 516.8269, 191.3851),
        "color": {"red": 0.62352943, "green": 0.28235295, "blue": 0.6509804},
        # From the lower-left Blocks callout to the upper-right “block” target.
        "scale": (1, -1),
        "translate_corner": "bottom_left",
    },
}


def emu(points: float) -> int:
    return round(points * 12_700)


def clone_map(source: str, target: str) -> dict[str, str]:
    return {
        source: target,
        **{f"{source}_i{i}": f"{target}_i{i}" for i in range(434, 444)},
    }


def duplicate_requests() -> list[dict]:
    requests = []
    previous = SOURCE
    for clone in CLONES:
        requests.append({"duplicateObject": {
            "objectId": previous,
            "objectIds": clone_map(previous, clone),
        }})
        previous = clone
    return requests


def reorder_requests(insertion_index: int = INSERTION_INDEX) -> list[dict]:
    if insertion_index < 0:
        raise ValueError("insertion index must be nonnegative")
    return [{"updateSlidesPosition": {
        "slideObjectIds": [SOURCE],
        "insertionIndex": insertion_index,
    }}]


def create_arrow(slide_id: str, shape_number: int) -> list[dict]:
    arrow = ARROWS[shape_number]
    x, y, width, height = arrow["bounds_pt"]
    sx, sy = arrow["scale"]
    if arrow["translate_corner"] == "bottom_right":
        tx, ty = emu(x + width), emu(y + height)
    else:
        tx, ty = emu(x), emu(y + height)
    object_id = f"{slide_id}_arrow{shape_number}"
    return [
        {"createLine": {
            "objectId": object_id,
            "category": "STRAIGHT",
            "elementProperties": {
                "pageObjectId": slide_id,
                "size": {
                    "width": {"magnitude": emu(width), "unit": "EMU"},
                    "height": {"magnitude": emu(height), "unit": "EMU"},
                },
                "transform": {
                    "scaleX": sx,
                    "scaleY": sy,
                    "translateX": tx,
                    "translateY": ty,
                    "unit": "EMU",
                },
            },
        }},
        {"updateLineProperties": {
            "objectId": object_id,
            "lineProperties": {
                "lineFill": {"solidFill": {"color": {"rgbColor": arrow["color"]}}},
                "weight": {"magnitude": 101_500, "unit": "EMU"},
                "startArrow": "NONE",
                "endArrow": "FILL_ARROW",
            },
            "fields": "lineFill,weight,startArrow,endArrow",
        }},
    ]


def z_order_back_requests(slide_id: str, element_id: str, steps: int) -> list[dict]:
    return [{"updatePageElementsZOrder": {
        "pageElementObjectIds": [element_id],
        "operation": "SEND_BACKWARD",
    }} for _ in range(steps)]


def content_requests() -> list[dict]:
    requests: list[dict] = []
    slide_ids = [*CLONES, SOURCE]
    for slide_id in slide_ids:
        if slide_id in STATE_ENDS:
            end = STATE_ENDS[slide_id]
            requests.append({"deleteText": {
                "objectId": f"{slide_id}_i435",
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": end,
                    "endIndex": TEXT_END_BEFORE_FINAL_NEWLINE,
                },
            }})
            # Trimming leaves a final empty paragraph so the text shape keeps
            # its required newline. Remove that empty paragraph's inherited
            # nested-list bullet; otherwise Google renders a stray bullet dot.
            requests.append({"deleteParagraphBullets": {
                "objectId": f"{slide_id}_i435",
                "textRange": {"type": "FIXED_RANGE", "startIndex": end, "endIndex": end + 1},
            }})
        for shape_number in HIDDEN_OBJECTS[slide_id]:
            requests.append({"deleteObject": {"objectId": f"{slide_id}_i{shape_number}"}})

        visible_arrows = [
            number for number in ARROWS
            if number not in HIDDEN_OBJECTS[slide_id]
        ]
        for number in visible_arrows:
            requests.append({"deleteObject": {"objectId": f"{slide_id}_i{number}"}})
            requests.extend(create_arrow(slide_id, number))

        if 438 in visible_arrows:
            # Keep arrow 438 above the body text but below the Partition callout.
            # The slide's current order identifies the exact backward steps.
            current_ids = [f"{slide_id}_i{i}" for i in (434, 435, 436, 437)]
            current_ids += [f"{slide_id}_i{i}" for i in (439, 440, 441, 442)
                            if i not in HIDDEN_OBJECTS[slide_id]]
            if 443 in visible_arrows:
                current_ids.append(f"{slide_id}_arrow443")
            current_ids.append(f"{slide_id}_arrow438")
            desired_index = 4
            steps = len(current_ids) - 1 - desired_index
            requests.extend(z_order_back_requests(slide_id, f"{slide_id}_arrow438", steps))
    return requests


def bullet_cleanup_requests() -> list[dict]:
    """Remove only the bullets from the now-empty final paragraphs.

    Kept as a separate idempotent repair phase because the text trims and
    object edits in ``content`` have already been applied to the live WIP.
    """
    return [{"deleteParagraphBullets": {
        "objectId": f"{slide_id}_i435",
        "textRange": {"type": "FIXED_RANGE", "startIndex": end, "endIndex": end + 1},
    }} for slide_id, end in STATE_ENDS.items()]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("duplicate", "reorder", "content", "bullets"))
    parser.add_argument("--insertion-index", type=int, default=INSERTION_INDEX)
    args = parser.parse_args()
    if args.phase == "duplicate":
        requests = duplicate_requests()
    elif args.phase == "reorder":
        requests = reorder_requests(args.insertion_index)
    elif args.phase == "content":
        requests = content_requests()
    else:
        requests = bullet_cleanup_requests()
    print(json.dumps({"presentationId": PRESENTATION_ID, "phase": args.phase,
                      "requests": requests}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
