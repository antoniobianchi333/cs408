#!/usr/bin/env python3
"""Emit the native Google Slides geometry repair for Batch 2 output 301.

Output 301 is Input Space Partitioning Fall PDF page 39 / Keynote slide 41,
currently at WIP page 110. Native readback confirms the editable `<50` value
in table `p79_i1449`, but the Google PDF wraps/clips its final zero inside the
52 pt b4 column. Widen that editable column to 68 pt while shifting the table
left by 8 pt to keep its center fixed. Preserve all cell text, Source Sans Pro
28 pt styling, row heights, and the rest of the slide. Read the live slide ID,
table ID, and presentation revision before applying the guarded requests.
"""

from __future__ import annotations

import argparse
import json


DEFAULT_SLIDE_ID = "p79"
DEFAULT_TABLE_ID = "p79_i1449"
EXPANDED_B4_WIDTH_EMU = 863_600  # 68 pt
RECENTERED_TRANSLATE_X_EMU = 5_692_600  # 8 pt left from the verified position
TABLE_TRANSLATE_Y_EMU = 8_469_000


def build_requests(
    slide_id: str = DEFAULT_SLIDE_ID,
    table_id: str = DEFAULT_TABLE_ID,
) -> list[dict]:
    del slide_id  # The slide is supplied by the table ID; retained for CLI clarity.
    return [
        {
            "updateTableColumnProperties": {
                "objectId": table_id,
                "columnIndices": [1],
                "tableColumnProperties": {
                    "columnWidth": {
                        "magnitude": EXPANDED_B4_WIDTH_EMU,
                        "unit": "EMU",
                    }
                },
                "fields": "columnWidth",
            }
        },
        {
            "updatePageElementTransform": {
                "objectId": table_id,
                "applyMode": "ABSOLUTE",
                "transform": {
                    "scaleX": 1,
                    "scaleY": 1,
                    "translateX": RECENTERED_TRANSLATE_X_EMU,
                    "translateY": TABLE_TRANSLATE_Y_EMU,
                    "unit": "EMU",
                },
            }
        },
    ]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--slide-id", default=DEFAULT_SLIDE_ID)
    parser.add_argument("--table-id", default=DEFAULT_TABLE_ID)
    args = parser.parse_args()
    print(
        json.dumps(
            {"requests": build_requests(args.slide_id, args.table_id)},
            separators=(",", ":"),
        )
    )


if __name__ == "__main__":
    main()
