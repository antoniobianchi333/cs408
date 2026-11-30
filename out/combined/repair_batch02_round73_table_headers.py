#!/usr/bin/env python3
"""Emit native table-column repairs for long headers on Batch 2 outputs 84/86.

The exact Fall PDF keeps “# Parameters” and “# Blocks” on one line at the
source font size. Google Slides wraps those cells at the original table-column
widths. Widen only the long-header columns and take the same width from the
adjacent wide numeric/result columns, preserving each table's total width and
the 28 pt editable Source Sans Pro text.
"""

from __future__ import annotations

import json

EXPECTED_REVISION = "MMdHUtNxe-uXjg"


def set_column(table_id: str, column_index: int, width_emu: int) -> dict:
    return {
        "updateTableColumnProperties": {
            "objectId": table_id,
            "columnIndices": [column_index],
            "tableColumnProperties": {
                "columnWidth": {"magnitude": width_emu, "unit": "EMU"}
            },
            "fields": "columnWidth",
        }
    }


def build_requests() -> list[dict]:
    # Output 84/source PDF page 44: original widths 175, 112, 316.94 pt.
    # Keep the overall width constant while allowing both labels to fit.
    output_84_total = 7_670_025
    output_84_first = 2_298_700  # 181 pt
    output_84_second = 1_524_000  # 120 pt
    output_84_third = output_84_total - output_84_first - output_84_second

    # Output 86/source PDF page 46: widen only “# Blocks”; reclaim width from
    # the much wider PWC column and preserve the exact overall table width.
    output_86_total = 11_517_825
    output_86_second = 1_524_000  # 120 pt
    output_86_last = output_86_total - 2_551_800 - output_86_second - 2_141_200

    return [
        set_column("p84_i1553", 0, output_84_first),
        set_column("p84_i1553", 1, output_84_second),
        set_column("p84_i1553", 2, output_84_third),
        set_column("p86_i1562", 1, output_86_second),
        set_column("p86_i1562", 3, output_86_last),
    ]


if __name__ == "__main__":
    print(json.dumps({
        "expected_revision": EXPECTED_REVISION,
        "requests": build_requests(),
    }, ensure_ascii=False, separators=(",", ":")))
