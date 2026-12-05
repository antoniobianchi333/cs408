#!/usr/bin/env python3
"""Match output 320's editable table column boundaries to Fall PDF page 46."""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "3il36Z_PIypwVQ"
SLIDE_ID = "p86"
TABLE_ID = "p86_i1562"
# Fall page 46 measured at 120 dpi: approximately 203.4, 113.1, 168.6,
# and 427.2 pt. The table and its cell content stay native and editable.
COLUMN_WIDTHS_PT = (203.4, 113.1, 168.6, 427.2)
EMU_PER_PT = 12_700

requests = [
    {
        "updateTableColumnProperties": {
            "objectId": TABLE_ID,
            "columnIndices": [i],
            "tableColumnProperties": {
                "columnWidth": {
                    "magnitude": round(width_pt * EMU_PER_PT),
                    "unit": "EMU",
                }
            },
            "fields": "columnWidth",
        }
    }
    for i, width_pt in enumerate(COLUMN_WIDTHS_PT)
]
print(json.dumps({
    "presentationId": PRESENTATION_ID,
    "expectedRevision": EXPECTED_REVISION,
    "outputSlide": 320,
    "sourcePdf": "slides/f26-pdfs/04-408st-input-space-partitioning.pdf",
    "sourcePdfPage": 46,
    "slideObjectId": SLIDE_ID,
    "tableObjectId": TABLE_ID,
    "columnWidthsPt": COLUMN_WIDTHS_PT,
    "requests": requests,
}, indent=2))
