#!/usr/bin/env python3
"""Generate native Google Slides requests for Test Anatomy source slide 7.

The existing final state is native slide ``p8`` (output 28). Insert six
cumulative paragraph states before it. The source text is one editable shape;
its seven nonempty paragraphs begin/end at these Google Slides UTF-16 indices:

    Last Time:                         0..12
    Programs = Sets of Evaluation Traces 16..53
    Faults versus Failures versus Errors 53..90
    Today:                             90..98
    Dissecting Tests                   102..119
    Unit vs. integration tests         119..146
    Doubles                            146..154

For each partial state, delete from the first character after the retained
paragraph through index 153, preserving the required terminal newline at
153..154. Blank spacing before each newly visible paragraph remains exactly as
in the source. The generator makes no Drive calls; read the live deck before
each phase and apply the content phase only after slide order is verified.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p8"
SOURCE_ELEMENTS = (396, 397, 398)
OUTPUTS = tuple(range(22, 28))
CLONES = tuple(f"r242o{output}" for output in OUTPUTS)
INSERTION_INDEX = 21  # immediately before retained output 28 / native p8
BODY_ELEMENT = 397
TRIM_END = 153  # retain the terminal newline at index 153..154
TRIM_STARTS = (12, 52, 89, 97, 118, 145)


def object_map(source: str, target: str) -> dict[str, str]:
    return {
        source: target,
        **{f"{source}_i{element}": f"{target}_i{element}" for element in SOURCE_ELEMENTS},
    }


def duplicate_requests() -> list[dict]:
    requests = []
    for clone in CLONES:
        requests.append({
            "duplicateObject": {
                "objectId": SOURCE_SLIDE,
                "objectIds": object_map(SOURCE_SLIDE, clone),
            }
        })
    # Each duplicate is initially inserted immediately after p8, so the
    # duplicates appear in reverse creation order. Slides API requires every
    # move list to follow their current presentation order; move each clone
    # individually before p8 to construct the requested forward build order.
    for offset, clone in enumerate(CLONES):
        requests.append({
            "updateSlidesPosition": {
                "slideObjectIds": [clone],
                "insertionIndex": INSERTION_INDEX + offset,
            }
        })
    return requests


def content_requests() -> list[dict]:
    requests = []
    for state, (slide, trim_start) in enumerate(zip(CLONES, TRIM_STARTS), start=1):
        requests.append({
            "deleteText": {
                "objectId": f"{slide}_i{BODY_ELEMENT}",
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": trim_start,
                    "endIndex": TRIM_END,
                },
            }
        })
        if state == 1:
            # Google retains the final empty paragraph with the source bullet
            # style after the terminal newline is preserved. Remove that
            # empty bullet while leaving the required terminal newline intact.
            requests.append({
                "deleteParagraphBullets": {
                    "objectId": f"{slide}_i{BODY_ELEMENT}",
                    "textRange": {"type": "FIXED_RANGE", "startIndex": 12, "endIndex": 13},
                }
            })
    return requests


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("duplicate", "content"))
    args = parser.parse_args()
    requests = duplicate_requests() if args.phase == "duplicate" else content_requests()
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "phase": args.phase,
        "expectedOutputSlides": list(OUTPUTS),
        "requests": requests,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
