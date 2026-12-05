#!/usr/bin/env python3
"""Restore output 320's readable original table widths after a source-width trial."""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "7W6R58AD_y7-dQ"
TABLE_ID = "p86_i1562"
ORIGINAL_COLUMN_WIDTHS_EMU = (2551800, 1524000, 2141200, 5300825)
requests = [
    {
        "updateTableColumnProperties": {
            "objectId": TABLE_ID,
            "columnIndices": [i],
            "tableColumnProperties": {"columnWidth": {"magnitude": width, "unit": "EMU"}},
            "fields": "columnWidth",
        }
    }
    for i, width in enumerate(ORIGINAL_COLUMN_WIDTHS_EMU)
]
print(json.dumps({"presentationId": PRESENTATION_ID, "expectedRevision": EXPECTED_REVISION, "outputSlide": 320, "tableObjectId": TABLE_ID, "restoredColumnWidthsEmu": ORIGINAL_COLUMN_WIDTHS_EMU, "requests": requests}, indent=2))
