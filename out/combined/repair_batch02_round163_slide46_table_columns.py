#!/usr/bin/env python3
"""Emit the Round 163 final table-width repair for output 320.

Pixel comparison found the native table's second and third dividers 14 px
right of the exact source. A trial that narrowed column 2 and transferred the
same width to column 4 aligned those dividers but wrapped the editable
"# Blocks" header. Google rejected table-cell padding fields, so that trial
was reversed. This generator restores the import widths, which keep every
header on one line; record the small internal divider offset as a remaining
visual variance. The 5×4 native table, outer bounds, row heights, values,
styles, and notes remain intact.

Read the current presentation revision before applying these requests and
compare a fresh Google PDF page 129 with exact Fall PDF page 46.
"""

from __future__ import annotations

import argparse
import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p86"
TABLE_ID = "p86_i1562"
COLUMN_WIDTHS_EMU = {
    1: 1_524_000,  # Restore imported 120 pt width; keeps "# Blocks" on one line.
    3: 5_300_825,  # Restore original width; total table width stays unchanged.
}


def build_requests() -> list[dict]:
    return [
        {
            "updateTableColumnProperties": {
                "objectId": TABLE_ID,
                "columnIndices": [column_index],
                "tableColumnProperties": {
                    "columnWidth": {"magnitude": width_emu, "unit": "EMU"}
                },
                "fields": "columnWidth",
            }
        }
        for column_index, width_emu in COLUMN_WIDTHS_EMU.items()
    ]


if __name__ == "__main__":
    print(json.dumps(build_requests(), ensure_ascii=False, separators=(",", ":")))
