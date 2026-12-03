#!/usr/bin/env python3
"""Emit revision-guarded native requests for Batch 2 outputs 198–202.

Input Space Keynote slide 12 / exact Fall PDF page 12 has five cumulative
states: Test Set 1, OR 1, Test Set 2, OR 2, then Test Set 3. Duplicate the
existing full-WIP slide p52 into four ordered static states and retain p52 as
the complete fifth state. The content phase removes only unrevealed groups,
then applies the tracked Round 114 editable table/group repairs. This script
only emits JSON; it makes no Drive calls.
"""

from __future__ import annotations

import argparse
import json

from repair_batch02_inputspace_slide12_build_groups import build_requests as style_requests


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE = "p52"
CLONES = tuple(f"r177o{output}" for output in range(198, 202))
INSERTION_INDEX = 84  # put retained final state after four copies at WIP page 84
SOURCE_IDS = tuple(f"{SOURCE}_i{i}" for i in range(487, 533))


def clone_map(source: str, target: str) -> dict[str, str]:
    return {source: target, **{f"{source}_i{i}": f"{target}_i{i}" for i in range(487, 533)}}


def duplicate_requests() -> list[dict]:
    requests: list[dict] = []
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
    slides = (*CLONES, SOURCE)
    hidden_by_state = {
        1: (527, 530, 511, 519),
        2: (530, 511, 519),
        3: (530, 519),
        4: (519,),
        5: (),
    }
    requests: list[dict] = []
    for state, slide_id in enumerate(slides, start=1):
        requests.extend({"deleteObject": {"objectId": f"{slide_id}_i{group_id}"}}
                        for group_id in hidden_by_state[state])
    requests.extend(style_requests(list(slides)))
    return requests


def typography_requests() -> list[dict]:
    requests: list[dict] = []
    for slide_id in (*CLONES, SOURCE):
        requests.append({"updateTextStyle": {
            "objectId": f"{slide_id}_i487",
            "textRange": {"type": "ALL"},
            "style": {"weightedFontFamily": {"fontFamily": "Source Sans Pro"}},
            "fields": "weightedFontFamily",
        }})
        body_id = f"{slide_id}_i488"
        requests.extend([
            {"updateTextStyle": {
                "objectId": body_id,
                "textRange": {"type": "ALL"},
                "style": {"weightedFontFamily": {"fontFamily": "Source Sans Pro"},
                          "fontSize": {"magnitude": 34, "unit": "PT"}},
                "fields": "weightedFontFamily,fontSize",
            }},
            {"updateTextStyle": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": 7},
                "style": {"bold": True},
                "fields": "bold",
            }},
            {"updateParagraphStyle": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": 62},
                "style": {
                    "indentStart": {"magnitude": 22.223, "unit": "PT"},
                    "indentFirstLine": {"magnitude": 17.188, "unit": "PT"},
                },
                "fields": "indentStart,indentFirstLine",
            }},
            {"updateParagraphStyle": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 62, "endIndex": 125},
                "style": {
                    "indentStart": {"magnitude": 38.467, "unit": "PT"},
                    "indentFirstLine": {"magnitude": 37.188, "unit": "PT"},
                    "indentEnd": {"magnitude": 42.112, "unit": "PT"},
                },
                "fields": "indentStart,indentFirstLine,indentEnd",
            }},
        ])
    return requests


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("duplicate", "reorder", "content", "typography"))
    parser.add_argument("--insertion-index", type=int, default=INSERTION_INDEX)
    args = parser.parse_args()
    if args.phase == "duplicate":
        requests = duplicate_requests()
    elif args.phase == "reorder":
        requests = reorder_requests(args.insertion_index)
    elif args.phase == "content":
        requests = content_requests()
    else:
        requests = typography_requests()
    print(json.dumps({"presentationId": PRESENTATION_ID, "phase": args.phase,
                      "requests": requests}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
