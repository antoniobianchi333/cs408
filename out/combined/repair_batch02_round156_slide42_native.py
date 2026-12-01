#!/usr/bin/env python3
"""Emit the two-phase native repair for Batch 2 outputs 304–309.

The existing WIP page 113 is the complete final state of Input Space source
slide 47. The tracked expansion manifest maps its seven By Paragraph chunks
to six cumulative states in editable body shape 1544; the last two chunks
share state 6. Phase one duplicates the complete editable slide five times,
trims each duplicate at a paragraph boundary, removes the empty trailing
bullet left by Google's implicit final newline, restores Source Sans Pro, then
explicitly restores the bold "Step 3" range because the font-family update
cleared its imported weight. Other run sizes, colors, subscripts, and the 18
pt spacer remain intact.
Phase two moves the original full state after the five clones. Apply phase two
only after a fresh structural readback confirms the slide IDs and insertion
index. Use each live revision as the batchUpdate requiredRevisionId.

The script emits requests only; it never calls Google APIs.
"""

from __future__ import annotations

import argparse
import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
ORIGINAL_SLIDE_ID = "p82"
TITLE_ID = "p82_i1543"
BODY_ID = "p82_i1544"
CONNECTOR_ID = "p82_i1545"

OUTPUT_SLIDES = {
    304: {"slide": "r156o304", "title": "r156o304title", "body": "r156o304body", "connector": "r156o304line"},
    305: {"slide": "r156o305", "title": "r156o305title", "body": "r156o305body", "connector": "r156o305line"},
    306: {"slide": "r156o306", "title": "r156o306title", "body": "r156o306body", "connector": "r156o306line"},
    307: {"slide": "r156o307", "title": "r156o307title", "body": "r156o307body", "connector": "r156o307line"},
    308: {"slide": "r156o308", "title": "r156o308title", "body": "r156o308body", "connector": "r156o308line"},
}

# Keep the listed non-empty body paragraphs; these indices are the native
# start of the next paragraph. The last implicit newline cannot be deleted.
TRIM_START_BY_OUTPUT = {
    304: 54,   # paragraph 1 only
    305: 156,  # paragraphs 1–2; omit the spacer and later paragraphs
    306: 254,  # paragraphs 1–3, including the source spacer
    307: 265,  # paragraphs 1–4
    308: 279,  # paragraphs 1–5
}
TEXT_END_BEFORE_IMPLICIT_NEWLINE = 289


def _duplicate_request(output: int, source: dict[str, str]) -> dict:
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


def build_insert_requests() -> list[dict]:
    requests: list[dict] = []

    # Duplicate as a chain. Each new full-state copy follows the previous one,
    # so outputs 304–308 appear in order before original full state p82.
    source = {
        "slide": ORIGINAL_SLIDE_ID,
        "title": TITLE_ID,
        "body": BODY_ID,
        "connector": CONNECTOR_ID,
    }
    for output in range(304, 309):
        requests.append(_duplicate_request(output, source))
        source = OUTPUT_SLIDES[output]

    for output, start_index in TRIM_START_BY_OUTPUT.items():
        body_id = OUTPUT_SLIDES[output]["body"]
        requests.append(
            {
                "deleteText": {
                    "objectId": body_id,
                    "textRange": {
                        "type": "FIXED_RANGE",
                        "startIndex": start_index,
                        "endIndex": TEXT_END_BEFORE_IMPLICIT_NEWLINE,
                    },
                }
            }
        )

    # The imported Google objects use Arial. Change only the font family so
    # source sizes, mixed bold, colors, subscripts, bullets, and spacing remain.
    slides = [
        {"slide": ORIGINAL_SLIDE_ID, "title": TITLE_ID, "body": BODY_ID},
        *[
            {"slide": ids["slide"], "title": ids["title"], "body": ids["body"]}
            for ids in OUTPUT_SLIDES.values()
        ],
    ]
    for slide in slides:
        for object_id in (slide["title"], slide["body"]):
            requests.append(
                {
                    "updateTextStyle": {
                        "objectId": object_id,
                        "textRange": {"type": "ALL"},
                        "style": {
                            "weightedFontFamily": {"fontFamily": "Source Sans Pro"}
                        },
                        "fields": "weightedFontFamily",
                    }
                }
            )
        requests.append(
            {
                "updateTextStyle": {
                    "objectId": slide["body"],
                    "textRange": {
                        "type": "FIXED_RANGE",
                        "startIndex": 0,
                        "endIndex": 6,
                    },
                    "style": {"bold": True},
                    "fields": "bold",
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
                # At this checkpoint p82 is offset 112 and the five clones
                # are offsets 113–117. Insertion index 118 places p82 after
                # the clones and immediately before the former p83.
                "insertionIndex": insertion_index,
            }
        }
    ]


def build_bold_restore_requests() -> list[dict]:
    """Restore the bold `Step 3` source run without changing other styling."""
    bodies = [BODY_ID, *[ids["body"] for ids in OUTPUT_SLIDES.values()]]
    return [
        {
            "updateTextStyle": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": 6},
                "style": {"bold": True},
                "fields": "bold",
            }
        }
        for body_id in bodies
    ]


def build_cleanup_bullets_requests() -> list[dict]:
    """Remove the stray list marker from each empty trailing paragraph."""
    return [
        {
            "deleteParagraphBullets": {
                "objectId": OUTPUT_SLIDES[output]["body"],
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": start_index,
                    "endIndex": start_index + 1,
                },
            }
        }
        for output, start_index in TRIM_START_BY_OUTPUT.items()
    ]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("insert", "bold", "cleanup-bullets", "reorder"), default="insert")
    parser.add_argument("--insertion-index", type=int)
    args = parser.parse_args()
    if args.phase == "insert":
        payload = build_insert_requests()
    elif args.phase == "bold":
        payload = build_bold_restore_requests()
    elif args.phase == "cleanup-bullets":
        payload = build_cleanup_bullets_requests()
    else:
        if args.insertion_index is None:
            parser.error("--insertion-index is required for --phase reorder")
        payload = build_reorder_request(args.insertion_index)
    print(json.dumps(payload, ensure_ascii=False, separators=(",", ":")))
