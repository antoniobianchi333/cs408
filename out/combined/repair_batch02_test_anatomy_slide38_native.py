#!/usr/bin/env python3
"""Expand Test Anatomy Keynote source slide 38 into six static states.

The complete imported slide is native ``p39`` at WIP page 102. Outputs
102–106 are the five cumulative reveals before retained ``p39`` becomes
output107. The six source chunks reveal Today, Dissecting Tests, Unit vs.
integration tests, Doubles, Next Time, and the final question. The two paired
blank paragraph runs in the import are redundant spacers: remove one from each
pair so only one source-like line gap remains. Preserve editable text and the
blue rule, use Source Sans Pro, restore heading emphasis and measured bullet
indents, and keep the question on one line.

This script emits Google Slides API request JSON only. Apply phases with fresh
revision guards and verify output order and native text before visual review.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p39"
SOURCE_ELEMENTS = (592, 593, 594)
BODY_ID = 593
CLONES = tuple(f"r268o{n}" for n in range(102, 107))
INSERTION_INDEX = 101  # after output101 / before retained p39
TRIM_END = 125  # retain the final newline after blank-paragraph compaction
TRIM_STARTS = (10, 27, 54, 62, 76)


def object_map(target: str) -> dict[str, str]:
    return {SOURCE_SLIDE: target,
            **{f"{SOURCE_SLIDE}_i{n}": f"{target}_i{n}" for n in SOURCE_ELEMENTS}}


def duplicate_requests() -> list[dict]:
    requests = [
        {"duplicateObject": {"objectId": SOURCE_SLIDE, "objectIds": object_map(clone)}}
        for clone in CLONES
    ]
    requests.extend(
        {"updateSlidesPosition": {"slideObjectIds": [clone],
                                  "insertionIndex": INSERTION_INDEX + offset}}
        for offset, clone in enumerate(CLONES)
    )
    return requests


def compact_spacers_requests() -> list[dict]:
    requests: list[dict] = []
    for slide in (*CLONES, SOURCE_SLIDE):
        body = f"{slide}_i{BODY_ID}"
        # Delete the second paragraph in each two-paragraph spacing group,
        # working from the end so the earlier indices remain stable.
        for start, end in ((78, 80), (10, 12)):
            requests.append({"deleteText": {
                "objectId": body,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                              "endIndex": end},
            }})
    return requests


def trim_requests() -> list[dict]:
    requests: list[dict] = []
    for clone, start in zip(CLONES, TRIM_STARTS):
        body = f"{clone}_i{BODY_ID}"
        requests.extend([
            {"deleteText": {"objectId": body,
                            "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                                          "endIndex": TRIM_END}}},
            {"deleteParagraphBullets": {"objectId": body,
                                        "textRange": {"type": "FIXED_RANGE",
                                                      "startIndex": start,
                                                      "endIndex": start + 1}}},
        ])
    return requests


def format_requests() -> list[dict]:
    requests: list[dict] = []
    body_lengths = {"r268o102": 11, "r268o103": 28, "r268o104": 55,
                    "r268o105": 63, "r268o106": 77, SOURCE_SLIDE: 126}
    paragraph_ranges = {
        "r268o102": ((0, 8, 19.5, 9.225),),
        "r268o103": ((0, 8, 19.5, 9.225), (10, 27, 57.5, 48.322)),
        "r268o104": ((0, 8, 19.5, 9.225), (10, 27, 57.5, 48.322),
                     (27, 54, 57.5, 48.322)),
        "r268o105": ((0, 8, 19.5, 9.225), (10, 27, 57.5, 48.322),
                     (27, 54, 57.5, 48.322), (54, 62, 57.5, 48.322)),
        "r268o106": ((0, 8, 19.5, 9.225), (10, 27, 57.5, 48.322),
                     (27, 54, 57.5, 48.322), (54, 62, 57.5, 48.322),
                     (62, 74, 19.5, 9.225)),
        SOURCE_SLIDE: ((0, 8, 19.5, 9.225), (10, 27, 57.5, 48.322),
                       (27, 54, 57.5, 48.322), (54, 62, 57.5, 48.322),
                       (62, 74, 19.5, 9.225), (76, 126, 57.5, 48.322)),
    }
    for slide, length in body_lengths.items():
        title = f"{slide}_i592"
        body = f"{slide}_i{BODY_ID}"
        for element in (title, body):
            requests.append({"updateTextStyle": {
                "objectId": element, "textRange": {"type": "ALL"},
                "style": {"fontFamily": "Source Sans Pro"}, "fields": "fontFamily",
            }})
        # Restore the source's bold and underline ranges, which can reset when
        # Google Slides changes the font family.
        requests.append({"updateTextStyle": {
            "objectId": body,
            "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": 7},
            "style": {"bold": True, "underline": True},
            "fields": "bold,underline",
        }})
        if length >= 73:
            requests.append({"updateTextStyle": {
                "objectId": body,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 62, "endIndex": 73},
                "style": {"bold": True, "underline": True},
                "fields": "bold,underline",
            }})
        if slide == SOURCE_SLIDE:
            requests.append({"updateTextStyle": {
                "objectId": body,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 98, "endIndex": 105},
                "style": {"foregroundColor": {"opaqueColor": {"rgbColor": {
                    "red": 0.1882353, "green": 0.56078434, "blue": 0.8156863}}}},
                "fields": "foregroundColor",
            }})
        for start, end, indent, first_line in paragraph_ranges[slide]:
            requests.append({"updateParagraphStyle": {
                "objectId": body,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                              "endIndex": end},
                "style": {"indentStart": {"magnitude": indent, "unit": "PT"},
                          "indentFirstLine": {"magnitude": first_line, "unit": "PT"}},
                "fields": "indentStart,indentFirstLine",
            }})
    return requests


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("duplicate", "compact", "trim", "format"))
    args = parser.parse_args()
    requests = {"duplicate": duplicate_requests(),
                "compact": compact_spacers_requests(),
                "trim": trim_requests(),
                "format": format_requests()}[args.phase]
    print(json.dumps({"presentationId": PRESENTATION_ID,
                      "sourceSlideObjectId": SOURCE_SLIDE,
                      "phase": args.phase,
                      "expectedOutputSlides": list(range(102, 108)),
                      "requests": requests}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
