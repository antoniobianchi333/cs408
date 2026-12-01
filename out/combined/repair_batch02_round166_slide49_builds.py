#!/usr/bin/env python3
"""Emit native Google Slides requests for Batch 2 outputs 335–339.

Keynote slide 54 / exact Fall PDF page 49 has five ordered ``By Paragraph``
chunks targeting editable text shape 1571. The imported Google source slide
``p89`` has six text paragraphs because the first two source lines are split
and it contains one blank spacer paragraph. Four copies retain cumulative
paragraph endpoints 1, 2, 3, and 4; the original is state 5. Each copy keeps
the source title, editable underline, and note structure.

This script emits request JSON only; it makes no Drive calls. Read the current
presentation revision before every write, use it as ``requiredRevisionId``,
and keep all five states together before the next source slide. Verify order,
text, editability, 9 pt notes, and a fresh Google PDF against exact Fall page
49 and decoded Keynote chunk order.
"""

from __future__ import annotations

import argparse
import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p89"
SOURCE_TITLE = "p89_i1570"
SOURCE_BODY = "p89_i1571"
SOURCE_LINE = "p89_i1572"
OUTPUT_SLIDES = {
    output: {
        "slide": f"r166o{output}",
        "title": f"r166o{output}title",
        "body": f"r166o{output}body",
        "line": f"r166o{output}line",
    }
    for output in range(335, 339)
}

# Google Slides text ranges from the live readback of p89_i1571. The first
# two source paragraphs are separate reveal chunks; paragraph 3 is a blank
# spacer; paragraphs 4–6 are the three later reveal chunks. Keep the final
# newline (index 246–247) when trimming each duplicate. Clear the paragraph
# bullet on that new empty terminal paragraph; the copied final paragraph's
# bullet otherwise appears as a stray dot after the visible state.
STATE_ENDS = {335: 52, 336: 88, 337: 124, 338: 158}
TEXT_DELETE_END = 246
INSERTION_INDEX = 143  # zero-based current position of p89, before p90


def build_duplicate_requests() -> list[dict]:
    requests = []
    for output, ids in OUTPUT_SLIDES.items():
        requests.append(
            {
                "duplicateObject": {
                    "objectId": SOURCE_SLIDE,
                    "objectIds": {
                        SOURCE_SLIDE: ids["slide"],
                        SOURCE_TITLE: ids["title"],
                        SOURCE_BODY: ids["body"],
                        SOURCE_LINE: ids["line"],
                    },
                }
            }
        )
    return requests


def build_state_content_requests() -> list[dict]:
    requests = []
    for output, end in STATE_ENDS.items():
        body_id = OUTPUT_SLIDES[output]["body"]
        requests.extend(
            [
                {
                    "deleteText": {
                        "objectId": body_id,
                        "textRange": {
                            "type": "FIXED_RANGE",
                            "startIndex": end,
                            "endIndex": TEXT_DELETE_END,
                        },
                    }
                },
                {
                    "deleteParagraphBullets": {
                        "objectId": body_id,
                        "textRange": {
                            "type": "FIXED_RANGE",
                            "startIndex": end,
                            "endIndex": end + 1,
                        },
                    }
                },
            ]
        )
    return requests


def build_typography_requests() -> list[dict]:
    requests = []
    slide_elements = [
        (SOURCE_SLIDE, SOURCE_TITLE, SOURCE_BODY),
        *(
            (ids["slide"], ids["title"], ids["body"])
            for ids in OUTPUT_SLIDES.values()
        ),
    ]
    for _slide_id, title_id, body_id in slide_elements:
        for object_id in (title_id, body_id):
            requests.append(
                {
                    "updateTextStyle": {
                        "objectId": object_id,
                        "textRange": {"type": "ALL"},
                        "style": {
                            "weightedFontFamily": {
                                "fontFamily": "Source Sans Pro",
                                "weight": 400,
                            }
                        },
                        "fields": "weightedFontFamily",
                    }
                }
            )
        requests.append(
            {
                "updateTextStyle": {
                    "objectId": body_id,
                    "textRange": {"type": "ALL"},
                    "style": {"bold": False},
                    "fields": "bold",
                }
            }
        )
        for start, end in ((0, 26), (42, 51), (72, 76)):
            requests.append(
                {
                    "updateTextStyle": {
                        "objectId": body_id,
                        "textRange": {
                            "type": "FIXED_RANGE",
                            "startIndex": start,
                            "endIndex": end,
                        },
                        "style": {"bold": True},
                        "fields": "bold",
                    }
                }
            )
    return requests


def build_terminal_bullet_requests() -> list[dict]:
    return [
        {
            "deleteParagraphBullets": {
                "objectId": OUTPUT_SLIDES[output]["body"],
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": end,
                    "endIndex": end + 1,
                },
            }
        }
        for output, end in STATE_ENDS.items()
    ]


def build_reorder_requests(insertion_index: int = INSERTION_INDEX) -> list[dict]:
    if insertion_index < 0:
        raise ValueError("insertion index must be nonnegative")
    # Repeated duplicateObject calls on the original source insert clones in
    # reverse order immediately after it. Google requires each moved ID list
    # to follow current presentation order, so move each state individually
    # into its final slot. The original full state p89 then follows state 4.
    return [
        {
            "updateSlidesPosition": {
                "slideObjectIds": [ids["slide"]],
                "insertionIndex": insertion_index + offset,
            }
        }
        for offset, ids in enumerate(OUTPUT_SLIDES.values())
    ]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--phase",
        choices=("duplicate", "typography", "states", "terminal-bullets", "reorder"),
        required=True,
    )
    parser.add_argument("--insertion-index", type=int, default=INSERTION_INDEX)
    args = parser.parse_args()
    payload = {
        "presentationId": PRESENTATION_ID,
        "phase": args.phase,
        "requests": {
            "duplicate": build_duplicate_requests,
            "typography": build_typography_requests,
            "states": build_state_content_requests,
            "terminal-bullets": build_terminal_bullet_requests,
            "reorder": lambda: build_reorder_requests(args.insertion_index),
        }[args.phase](),
    }
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
