#!/usr/bin/env python3
"""Emit native Slides requests for Batch 2 outputs 226–231.

Input Space Keynote slide 19 / exact Fall PDF page 19 has six cumulative
paragraph states. Duplicate the existing full-WIP slide p59 five times, move
the original behind those copies as the final state, and trim only paragraphs
that have not yet appeared. Keep the static editable 3×4 table and bullet
structure in every state. Restore Source Sans Pro only on the title and prose;
preserve Source Code Pro and mixed formula runs. The notes are inherited at
9 pt and must be read back on all six slides. The native repair also restores
the bold predicate emphasis and source-weighted table separators. This script
only emits JSON; it makes no Drive calls.

Example:
  python3 out/combined/repair_batch02_inputspace_slide19_native.py duplicate
  python3 out/combined/repair_batch02_inputspace_slide19_native.py reorder
  python3 out/combined/repair_batch02_inputspace_slide19_native.py content
  python3 out/combined/repair_batch02_inputspace_slide19_native.py empty-bullets
  python3 out/combined/repair_batch02_inputspace_slide19_native.py bold-predicate
  python3 out/combined/repair_batch02_inputspace_slide19_native.py table-borders
"""

from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE = "p59"
OUTPUTS = tuple(range(226, 231))
CLONES = tuple(f"r184o{output}" for output in OUTPUTS)
INSERTION_INDEX = 113  # move p59 after five copies at WIP pages 108–112
ELEMENT_IDS = (658, 659, 660, 661, 662)
TITLE = 658
BODY = 659

# Native get_slide readback of p59 provided these exact Google Slides text
# indexes. Each range deletes only later cumulative chunks. Slides reserves
# the final paragraph terminator, so API text length is 272 and ranges end at
# 272 even though the readback end marker is 273.
TRIM_RANGES = {
    1: (97, 272),
    2: (121, 272),
    3: (145, 272),
    4: (169, 272),
    5: (224, 272),
    6: None,
}

BODY_PROSE_RANGES = {
    1: ((0, 97),),
    2: ((0, 97),),
    3: ((0, 97),),
    4: ((0, 97),),
    5: ((0, 97), (169, 224)),
    6: ((0, 97), (169, 224)),
}

TERMINAL_PARAGRAPH_INDEX = {
    1: 97,
    2: 121,
    3: 145,
    4: 169,
    5: 224,
}


def clone_map(source: str, target: str) -> dict[str, str]:
    return {
        source: target,
        **{f"{source}_i{element}": f"{target}_i{element}" for element in ELEMENT_IDS},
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


def style_request(object_id: str, start: int | None = None, end: int | None = None,
                  *, size: float) -> dict:
    text_range = {"type": "ALL"} if start is None else {
        "type": "FIXED_RANGE", "startIndex": start, "endIndex": end,
    }
    return {"updateTextStyle": {
        "objectId": object_id,
        "textRange": text_range,
        "style": {"fontFamily": "Source Sans Pro", "fontSize": {
            "magnitude": size, "unit": "PT",
        }},
        "fields": "fontFamily,fontSize",
    }}


def content_requests() -> list[dict]:
    requests: list[dict] = []
    states = (*CLONES, SOURCE)
    for state, slide_id in enumerate(states, start=1):
        title_id = f"{slide_id}_i{TITLE}"
        body_id = f"{slide_id}_i{BODY}"

        requests.append(style_request(title_id, size=59))
        for start, end in BODY_PROSE_RANGES[state]:
            requests.append(style_request(body_id, start, end, size=36))

        trim = TRIM_RANGES[state]
        if trim is not None:
            requests.append({"deleteText": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": trim[0],
                              "endIndex": trim[1]},
            }})
    return requests


def empty_bullet_cleanup_requests() -> list[dict]:
    """Remove inherited bullets from the required empty terminal paragraph."""
    requests = []
    for state, slide_id in enumerate((*CLONES,), start=1):
        index = TERMINAL_PARAGRAPH_INDEX[state]
        requests.append({"deleteParagraphBullets": {
            "objectId": f"{slide_id}_i{BODY}",
            "textRange": {"type": "FIXED_RANGE", "startIndex": index,
                          "endIndex": index + 1},
        }})
    return requests


def bold_predicate_requests() -> list[dict]:
    """Restore the source's purple bold emphasis in every build state."""
    return [{"updateTextStyle": {
        "objectId": f"{slide_id}_i{BODY}",
        "textRange": {"type": "FIXED_RANGE", "startIndex": 27, "endIndex": 36},
        "style": {"bold": True},
        "fields": "bold",
    }} for slide_id in (*CLONES, SOURCE)]


def table_border_requests() -> list[dict]:
    """Match the 3 pt header/first-column rules and 2 pt inner rules."""
    requests = []
    for slide_id in (*CLONES, SOURCE):
        table_id = f"{slide_id}_i{ELEMENT_IDS[-1]}"
        rules = (
            ({"rowIndex": 0, "columnIndex": 0}, 1, 4, "BOTTOM", 3),
            ({"rowIndex": 0, "columnIndex": 0}, 3, 1, "RIGHT", 3),
            ({"rowIndex": 0, "columnIndex": 1}, 3, 1, "RIGHT", 2),
            ({"rowIndex": 0, "columnIndex": 2}, 3, 1, "RIGHT", 2),
        )
        for location, row_span, column_span, edge, points in rules:
            requests.append({"updateTableBorderProperties": {
                "objectId": table_id,
                "tableRange": {"location": location, "rowSpan": row_span,
                               "columnSpan": column_span},
                "borderPosition": edge,
                "tableBorderProperties": {"weight": {
                    "magnitude": points, "unit": "PT",
                }},
                "fields": "weight",
            }})
    return requests


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("duplicate", "reorder", "content",
        "empty-bullets", "bold-predicate", "table-borders"))
    parser.add_argument("--insertion-index", type=int, default=INSERTION_INDEX)
    args = parser.parse_args()
    requests = (duplicate_requests() if args.phase == "duplicate" else
                reorder_requests(args.insertion_index) if args.phase == "reorder" else
                empty_bullet_cleanup_requests() if args.phase == "empty-bullets" else
                bold_predicate_requests() if args.phase == "bold-predicate" else
                table_border_requests() if args.phase == "table-borders" else
                content_requests())
    print(json.dumps({"presentationId": PRESENTATION_ID, "phase": args.phase,
                      "requests": requests}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
