#!/usr/bin/env python3
"""Emit the native Google Slides repair for Batch 2 output 302.

Output 302 is Input Space Partitioning Fall PDF page 40 / Keynote slide 42,
currently WIP page 111 / native slide ``p80``. The lower editable table
``p80_i1456`` has narrow value columns. Google's PDF wraps ``>0, <50``, ``=50``,
``>50, <99``, and ``=100`` from their 28 pt Source Sans Pro cells onto a second
line, then clips the lower row at the slide edge. Widen columns b6, b7, b8,
and b11 to 110, 60, 120, and 75 pt. The total width grows by 49.14 pt; shift
the table left by the same amount so its right edge stays fixed. Preserve the
editable text, existing row heights, fonts, and surrounding objects. Read the
live object IDs and presentation revision before applying the guarded requests.
"""

from __future__ import annotations

import argparse
import json


DEFAULT_SLIDE_ID = "p80"
DEFAULT_TABLE_ID = "p80_i1456"
B4_COLUMN_INDEX = 1
EXPANDED_B4_WIDTH_EMU = 635_000  # 50 pt
EXPANDED_VALUE_COLUMNS_EMU = {
    3: 1_397_000,  # b6: 110 pt, was 93.86 pt
    4: 762_000,  # b7: 60 pt, was 51 pt
    5: 1_524_000,  # b8: 120 pt, was 106 pt
    7: 952_500,  # b11: 75 pt, was 65 pt
}
RECENTERED_TRANSLATE_X_EMU = 2_518_460  # 49.14 pt left; preserve right edge
TABLE_TRANSLATE_Y_EMU = 8_448_840


def build_requests(
    slide_id: str = DEFAULT_SLIDE_ID,
    table_id: str = DEFAULT_TABLE_ID,
) -> list[dict]:
    del slide_id  # The table ID identifies the page object; retained for CLI clarity.
    requests = [
        {
            "updateTableColumnProperties": {
                "objectId": table_id,
                "columnIndices": [B4_COLUMN_INDEX],
                "tableColumnProperties": {
                    "columnWidth": {
                        "magnitude": EXPANDED_B4_WIDTH_EMU,
                        "unit": "EMU",
                    }
                },
                "fields": "columnWidth",
            }
        },
    ]
    for column_index, width_emu in EXPANDED_VALUE_COLUMNS_EMU.items():
        requests.append(
            {
                "updateTableColumnProperties": {
                    "objectId": table_id,
                    "columnIndices": [column_index],
                    "tableColumnProperties": {
                        "columnWidth": {"magnitude": width_emu, "unit": "EMU"}
                    },
                    "fields": "columnWidth",
                }
            }
        )
    requests.append(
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
        }
    )
    return requests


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
