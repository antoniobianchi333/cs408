#!/usr/bin/env python3
"""Emit native Google Slides requests for Test Anatomy slide 2, outputs 3–7.

Keep the existing final native slide p3 as build state 5/5. Duplicate it
four times, move the clones before p3, and trim each clone at paragraph
boundaries to represent cumulative announcement states 1/5 through 4/5.
This generator makes no Drive calls. Read the live deck before each phase and
apply content requests only after the structure/order has been read back.
"""
from __future__ import annotations
import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p3"
SOURCE_ELEMENTS = (239, 240, 241)
CLONE_OUTPUTS = (3, 4, 5, 6)
CLONES = tuple(f"r232o{output}" for output in CLONE_OUTPUTS)
INSERTION_INDEX = 2  # after divider/output 1 and source slide/output 2
BODY_ELEMENT = 240
TRIM_STARTS = (15, 66, 117, 155)
TEXT_END = 166  # retain the terminal newline (body text length is 167)


def object_map(source: str, target: str) -> dict[str, str]:
    return {source: target, **{f"{source}_i{i}": f"{target}_i{i}" for i in SOURCE_ELEMENTS}}


def duplicate_requests() -> list[dict]:
    requests = []
    previous = SOURCE_SLIDE
    for clone in CLONES:
        requests.append({"duplicateObject": {"objectId": previous,
                                               "objectIds": object_map(previous, clone)}})
        previous = clone
    requests.append({"updateSlidesPosition": {"slideObjectIds": list(CLONES),
                                                "insertionIndex": INSERTION_INDEX}})
    return requests


def content_requests() -> list[dict]:
    requests = []
    for slide, trim_start in zip(CLONES, TRIM_STARTS):
        body = f"{slide}_i{BODY_ELEMENT}"
        requests.append({"deleteText": {"objectId": body,
            "textRange": {"type": "FIXED_RANGE", "startIndex": trim_start,
                          "endIndex": TEXT_END}}})
        requests.append({"deleteParagraphBullets": {"objectId": body,
            "textRange": {"type": "FIXED_RANGE", "startIndex": trim_start,
                          "endIndex": trim_start + 1}}})
    return requests


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("duplicate", "content"))
    phase = parser.parse_args().phase
    requests = duplicate_requests() if phase == "duplicate" else content_requests()
    print(json.dumps({"presentationId": PRESENTATION_ID, "phase": phase,
                      "requests": requests}, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
