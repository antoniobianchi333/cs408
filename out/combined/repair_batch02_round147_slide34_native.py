#!/usr/bin/env python3
"""Emit native Google Slides requests for Input Space source slide 34.

The existing root WIP contains the fully styled editable final slide at p74.
This request generator duplicates that source slide into ten ordered build
states, keeps only the mapped paragraphs in each state, and reveals one more
editable table row in states 8–10. It does not call Drive or Slides.

Run only against a fresh read of the live WIP before the integration. The
source slide, body object, and table object IDs are deliberately explicit so
the generated requests are auditable. The completed integration is already
in the WIP; this script records how Round 147 generated its request batch.
"""

from __future__ import annotations

import json


SOURCE_SLIDE = "p74"
SOURCE_BODY = "p74_i1399"
SOURCE_TABLE = "p74_i1403"
PARAGRAPH_ENDS = (66, 124, 158, 192, 225, 278, 334)
FULL_TEXT_END = 334


def ids_for_state(state: int) -> dict[str, str]:
    prefix = f"b2r147s{state:02d}"
    return {
        SOURCE_SLIDE: f"{prefix}slide",
        "p74_i1398": f"{prefix}_title",
        SOURCE_BODY: f"{prefix}_body",
        "p74_i1400": f"{prefix}_1400",
        "p74_i1401": f"{prefix}_1401",
        "p74_i1402": f"{prefix}_1402",
        SOURCE_TABLE: f"{prefix}_table",
    }


def build_requests() -> list[dict]:
    requests: list[dict] = []

    # Duplicate the completed native slide in reverse order. Since each copy
    # is inserted immediately after p74, states 2–10 end up in forward order.
    for state in range(10, 1, -1):
        requests.append({
            "duplicateObject": {
                "objectId": SOURCE_SLIDE,
                "objectIds": ids_for_state(state),
            }
        })

    # State 1 is the original slide. Every later state is its named duplicate.
    for state in range(1, 11):
        mapping = ids_for_state(state) if state > 1 else {
            SOURCE_SLIDE: SOURCE_SLIDE,
            SOURCE_BODY: SOURCE_BODY,
            SOURCE_TABLE: SOURCE_TABLE,
        }
        body_id = mapping[SOURCE_BODY]
        table_id = mapping[SOURCE_TABLE]
        keep_paragraphs = min(state, 7)
        if keep_paragraphs < 7:
            cut = PARAGRAPH_ENDS[keep_paragraphs]
            end = FULL_TEXT_END - 1  # preserve the Slides-required final newline
            if cut < end:
                requests.append({
                    "deleteText": {
                        "objectId": body_id,
                        "textRange": {
                            "type": "FIXED_RANGE",
                            "startIndex": cut,
                            "endIndex": end,
                        },
                    }
                })

        if state <= 7:
            requests.append({"deleteObject": {"objectId": table_id}})
        elif state == 8:
            requests.extend([
                {"deleteTableRow": {
                    "tableObjectId": table_id,
                    "cellLocation": {"rowIndex": 2, "columnIndex": 0},
                }},
                {"deleteTableRow": {
                    "tableObjectId": table_id,
                    "cellLocation": {"rowIndex": 1, "columnIndex": 0},
                }},
            ])
        elif state == 9:
            requests.append({"deleteTableRow": {
                "tableObjectId": table_id,
                "cellLocation": {"rowIndex": 2, "columnIndex": 0},
            }})

    # Removing future paragraphs leaves a blank terminal list paragraph.
    # Remove only its bullet; the text shape must retain its final newline.
    blank_ranges = {
        1: (66, 67),
        2: (124, 125),
        3: (158, 159),
        4: (192, 193),
        5: (225, 226),
        6: (278, 279),
    }
    for state, (start, end) in blank_ranges.items():
        body_id = ids_for_state(state)[SOURCE_BODY] if state > 1 else SOURCE_BODY
        requests.append({"deleteParagraphBullets": {
            "objectId": body_id,
            "textRange": {
                "type": "FIXED_RANGE",
                "startIndex": start,
                "endIndex": end,
            },
        }})

    return requests


if __name__ == "__main__":
    print(json.dumps(build_requests(), ensure_ascii=False, separators=(",", ":")))
