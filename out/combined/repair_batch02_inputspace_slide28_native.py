#!/usr/bin/env python3
"""Emit native Slides requests for source slide 28 / outputs 256–259.

Source slide 28 has three ordered body-paragraph builds followed by the final
editable 3x4 table. Keep live p68 as state 4; duplicate it into outputs 256–258,
move the original to the group's fourth position, remove the table from states
1–3, and trim later paragraphs from the first two states. The generator makes
no Drive calls. Always read the current presentation revision and source slide
before applying requests.
"""
from __future__ import annotations
import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE = "p68"
OUTPUTS = (256, 257, 258)
CLONES = tuple(f"r194o{output}" for output in OUTPUTS)
ELEMENTS = (1372, 1373, 1374, 1375)
SOURCE_WIP_PAGE = 138
INSERTION_INDEX = SOURCE_WIP_PAGE - 1 + len(CLONES)
BODY_ELEMENT = 1373
TABLE_ELEMENT = 1375


def clone_map(source: str, target: str) -> dict[str, str]:
    return {source: target, **{f"{source}_i{i}": f"{target}_i{i}" for i in ELEMENTS}}


def duplicate_requests() -> list[dict]:
    requests = []
    previous = SOURCE
    for clone in CLONES:
        requests.append({"duplicateObject": {"objectId": previous, "objectIds": clone_map(previous, clone)}})
        previous = clone
    # Repeated cloning produces [p68, clone256, clone257, clone258]. Move
    # clone258 ahead of the retained final p68 to make the intended order.
    requests.append({"updateSlidesPosition": {"slideObjectIds": [CLONES[-1]], "insertionIndex": SOURCE_WIP_PAGE - 1 + 2}})
    return requests


def content_requests() -> list[dict]:
    requests: list[dict] = []
    # Google Slides retains the final newline. These ranges remove later
    # paragraph content while preserving the source's terminal paragraph.
    for output, slide_id, trim_start in ((256, CLONES[0], 90), (257, CLONES[1], 117), (258, CLONES[2], None)):
        if trim_start is not None:
            requests.append({"deleteText": {
                "objectId": f"{slide_id}_i{BODY_ELEMENT}",
                "textRange": {"type": "FIXED_RANGE", "startIndex": trim_start, "endIndex": 173},
            }})
            # Keep the final text newline, but remove the bullet from the
            # now-empty terminal paragraph left after the trimmed build.
            terminal_bullet_start = 90 if output == 256 else 117
            requests.append({"deleteParagraphBullets": {
                "objectId": f"{slide_id}_i{BODY_ELEMENT}",
                "textRange": {"type": "FIXED_RANGE", "startIndex": terminal_bullet_start,
                              "endIndex": terminal_bullet_start + 1},
            }})
        requests.append({"deleteObject": {"objectId": f"{slide_id}_i{TABLE_ELEMENT}"}})
    return requests


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("duplicate", "content"))
    args = parser.parse_args()
    requests = duplicate_requests() if args.phase == "duplicate" else content_requests()
    print(json.dumps({"presentationId": PRESENTATION_ID, "phase": args.phase, "requests": requests}, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
