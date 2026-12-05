#!/usr/bin/env python3
"""Emit guarded table-row height requests for Batch 2 output 320.

The current Google render's row dividers after rows 2–4 fall 4, 9, and 14 px
below the exact Fall reference. Reduce those three row minima by 4/5/5 px at
the measured 7,144 EMU-per-pixel scale, and add the same combined height to the
last row. The table's total height, column widths, cell contents, and outer
bounds stay fixed.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "fRDwbEntctS4jw"
TABLE_ID = "p86_i1562"
PIXEL_EMU = 7_144
CURRENT_ROW_HEIGHTS_EMU = (609_600, 577_850, 571_500, 571_500, 603_250)
ROW_DELTA_PIXELS = (0, -4, -5, -5, 14)


def set_min_row_height(row_index: int, height_emu: int) -> dict:
    return {
        "updateTableRowProperties": {
            "objectId": TABLE_ID,
            "rowIndices": [row_index],
            "tableRowProperties": {
                "minRowHeight": {"magnitude": height_emu, "unit": "EMU"}
            },
            "fields": "minRowHeight",
        }
    }


def build_requests() -> list[dict]:
    return [
        set_min_row_height(index, height + PIXEL_EMU * ROW_DELTA_PIXELS[index])
        for index, height in enumerate(CURRENT_ROW_HEIGHTS_EMU)
        if ROW_DELTA_PIXELS[index]
    ]


if __name__ == "__main__":
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "expectedRevision": EXPECTED_REVISION,
        "outputSlide": 320,
        "slideObjectId": "p86",
        "tableObjectId": TABLE_ID,
        "currentRowHeightsEMU": CURRENT_ROW_HEIGHTS_EMU,
        "rowDeltaPixels": ROW_DELTA_PIXELS,
        "requestedRowHeightsEMU": [
            CURRENT_ROW_HEIGHTS_EMU[i] + PIXEL_EMU * ROW_DELTA_PIXELS[i]
            for i in range(5)
        ],
        "requests": build_requests(),
    }, indent=2))
