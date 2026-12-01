#!/usr/bin/env python3
"""Emit guarded native requests for Batch 2 outputs 310–312.

WIP page 119 is the complete final state of Input Space source slide 48. The
source build map has three cumulative paragraphs in editable body shape 1547.
This generator duplicates the full source slide twice, restores Source Sans Pro
on title/body text, reapplies source bold ranges cleared by the family update,
and trims the two copies to states 1/3 and 2/3. It leaves the source title/body/
connector native and duplicates the existing speaker notes unchanged.

Apply the reorder phase only after a structural readback confirms the new IDs
and insertion position. Inspect paragraph markers after trimming; the cleanup
phase is only for an empty terminal paragraph whose inherited bullet remains.
Use each live Slides revision as `requiredRevisionId`. This script only emits
requests and never calls Google APIs.
"""

from __future__ import annotations

import argparse
import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
ORIGINAL_SLIDE_ID = "p83"
TITLE_ID = "p83_i1546"
BODY_ID = "p83_i1547"
CONNECTOR_ID = "p83_i1548"

OUTPUT_SLIDES = {
    310: {"slide": "r157o310", "title": "r157o310title", "body": "r157o310body", "connector": "r157o310line"},
    311: {"slide": "r157o311", "title": "r157o311title", "body": "r157o311body", "connector": "r157o311line"},
}

# Native body indices at the starts of paragraphs 2 and 3. The final newline
# is retained because Slides requires it, as in the Round 156 build expansion.
TRIM_START_BY_OUTPUT = {310: 120, 311: 188}
TEXT_END_BEFORE_FINAL_NEWLINE = 253

# Source bold runs in the 3-paragraph body. Color and all other mixed runs are
# preserved by changing only weightedFontFamily and bold.
BOLD_RANGES = ((0, 32), (72, 75), (101, 104))


def _duplicate_request(source: dict[str, str], output: int) -> dict:
    dest = OUTPUT_SLIDES[output]
    return {
        "duplicateObject": {
            "objectId": source["slide"],
            "objectIds": {
                source["slide"]: dest["slide"],
                source["title"]: dest["title"],
                source["body"]: dest["body"],
                source["connector"]: dest["connector"],
            },
        }
    }


def _family_request(object_id: str) -> dict:
    return {
        "updateTextStyle": {
            "objectId": object_id,
            "textRange": {"type": "ALL"},
            "style": {"weightedFontFamily": {"fontFamily": "Source Sans Pro"}},
            "fields": "weightedFontFamily",
        }
    }


def _bold_request(object_id: str, start: int, end: int) -> dict:
    return {
        "updateTextStyle": {
            "objectId": object_id,
            "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
            "style": {"bold": True},
            "fields": "bold",
        }
    }


def build_insert_requests() -> list[dict]:
    requests: list[dict] = []
    source = {"slide": ORIGINAL_SLIDE_ID, "title": TITLE_ID, "body": BODY_ID, "connector": CONNECTOR_ID}
    for output in (310, 311):
        requests.append(_duplicate_request(source, output))
        source = OUTPUT_SLIDES[output]

    slides = [
        {"title": TITLE_ID, "body": BODY_ID},
        *[{"title": ids["title"], "body": ids["body"]} for ids in OUTPUT_SLIDES.values()],
    ]
    for slide in slides:
        requests.append(_family_request(slide["title"]))
        requests.append(_family_request(slide["body"]))
        for start, end in BOLD_RANGES:
            requests.append(_bold_request(slide["body"], start, end))

    for output, start in TRIM_START_BY_OUTPUT.items():
        requests.append(
            {
                "deleteText": {
                    "objectId": OUTPUT_SLIDES[output]["body"],
                    "textRange": {
                        "type": "FIXED_RANGE",
                        "startIndex": start,
                        "endIndex": TEXT_END_BEFORE_FINAL_NEWLINE,
                    },
                }
            }
        )
    return requests


def build_reorder_request(insertion_index: int) -> list[dict]:
    if insertion_index < 0:
        raise ValueError("insertion index must be nonnegative")
    return [
        {
            "updateSlidesPosition": {
                "slideObjectIds": [ORIGINAL_SLIDE_ID],
                "insertionIndex": insertion_index,
            }
        }
    ]


def build_cleanup_bullets_requests() -> list[dict]:
    """Remove bullets only from verified empty terminal paragraphs."""
    return [
        {
            "deleteParagraphBullets": {
                "objectId": OUTPUT_SLIDES[output]["body"],
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": start,
                    "endIndex": start + 1,
                },
            }
        }
        for output, start in TRIM_START_BY_OUTPUT.items()
    ]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("insert", "cleanup-bullets", "reorder"), default="insert")
    parser.add_argument("--insertion-index", type=int)
    args = parser.parse_args()
    if args.phase == "insert":
        payload = build_insert_requests()
    elif args.phase == "cleanup-bullets":
        payload = build_cleanup_bullets_requests()
    else:
        if args.insertion_index is None:
            parser.error("--insertion-index is required for --phase reorder")
        payload = build_reorder_request(args.insertion_index)
    print(json.dumps(payload, ensure_ascii=False, separators=(",", ":")))
