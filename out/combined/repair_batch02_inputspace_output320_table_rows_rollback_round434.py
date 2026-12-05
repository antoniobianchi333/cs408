#!/usr/bin/env python3
"""Restore original output 320 row minima after the R433 render trial."""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "6c2uw-0XbDLgkA"
TABLE_ID = "p86_i1562"
ORIGINAL_ROW_HEIGHTS_EMU = (609_600, 577_850, 571_500, 571_500, 603_250)


def build_requests() -> list[dict]:
    return [
        {
            "updateTableRowProperties": {
                "objectId": TABLE_ID,
                "rowIndices": [index],
                "tableRowProperties": {
                    "minRowHeight": {"magnitude": height, "unit": "EMU"}
                },
                "fields": "minRowHeight",
            }
        }
        for index, height in enumerate(ORIGINAL_ROW_HEIGHTS_EMU)
    ]


if __name__ == "__main__":
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "expectedRevision": EXPECTED_REVISION,
        "outputSlide": 320,
        "slideObjectId": "p86",
        "tableObjectId": TABLE_ID,
        "originalRowHeightsEMU": ORIGINAL_ROW_HEIGHTS_EMU,
        "requests": build_requests(),
    }, indent=2))
