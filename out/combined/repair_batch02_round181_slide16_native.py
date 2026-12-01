#!/usr/bin/env python3
"""Emit native requests for Batch 2 outputs 212–216.

Input Space Keynote slide 16 / exact Fall PDF page 16 has five cumulative
states: reveal the four editable paragraph builds, then reveal the Key Idea
panel and mixed-emphasis text. Duplicate the live WIP slide p56 four times,
move p56 to the fifth/final position, trim unrevealed paragraphs from the
clones, and remove both callout objects from states 1–4. Restore Source Sans
Pro on the final editable callout while preserving its original run weights,
bold, colors, and size. This script only emits JSON; it makes no Drive calls.
"""

from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE = "p56"
CLONES = tuple(f"r181o{output}" for output in range(212, 216))
INSERTION_INDEX = 98  # retain p56 as state 5 at WIP page 98
BODY_ELEMENT = 629
CALLOUT_PANEL = 636
CALLOUT_TEXT = 637

# Ranges are from native readback. Remove complete later paragraphs from right
# to left so each clone keeps the source's preceding paragraph and bullet.
TRIM_RANGES = {
    1: ((71, 237),),
    2: ((104, 237),),
    3: ((157, 237),),
    4: (),
    5: (),
}

# Native readback showed Arial on import, 36 pt throughout, and existing bold
# weights of 700 on emphasized runs. Update only weighted font families.
CALLOUT_RUNS = (
    (0, 8, 700),
    (8, 12, 400),
    (12, 21, 700),
    (21, 27, 400),
    (27, 37, 700),
    (37, 135, 400),
    (135, 144, 700),
    (144, 145, 400),
)


def clone_map(source: str, target: str) -> dict[str, str]:
    return {source: target, **{
        f"{source}_i{i}": f"{target}_i{i}" for i in range(628, 638)
    }}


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


def content_requests() -> list[dict]:
    states = (*CLONES, SOURCE)
    requests: list[dict] = []
    for state, slide_id in enumerate(states, start=1):
        body_id = f"{slide_id}_i{BODY_ELEMENT}"
        requests.extend({"deleteText": {
            "objectId": body_id,
            "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
        }} for start, end in TRIM_RANGES[state])
        if state < 4:
            # Deleting future paragraphs leaves a terminal empty paragraph.
            # Remove its inherited bullet so the state has no blank bullet.
            end_index = {1: 72, 2: 105, 3: 158}[state]
            requests.append({"deleteParagraphBullets": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": end_index - 1,
                              "endIndex": end_index},
            }})
        if state < 5:
            requests.extend({"deleteObject": {"objectId": f"{slide_id}_i{element}"}}
                            for element in (CALLOUT_PANEL, CALLOUT_TEXT))

    final_text_id = f"{SOURCE}_i{CALLOUT_TEXT}"
    requests.extend({"updateTextStyle": {
        "objectId": final_text_id,
        "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
        "style": {"weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": weight}},
        "fields": "weightedFontFamily",
    }} for start, end, weight in CALLOUT_RUNS)
    return requests


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("duplicate", "reorder", "content"))
    parser.add_argument("--insertion-index", type=int, default=INSERTION_INDEX)
    args = parser.parse_args()
    if args.phase == "duplicate":
        requests = duplicate_requests()
    elif args.phase == "reorder":
        requests = reorder_requests(args.insertion_index)
    else:
        requests = content_requests()
    print(json.dumps({"presentationId": PRESENTATION_ID, "phase": args.phase,
                      "requests": requests}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
