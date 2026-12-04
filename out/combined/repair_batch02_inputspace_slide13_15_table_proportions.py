#!/usr/bin/env python3
"""Restore source-measured 3x5 table column proportions on outputs 208-211.

The initial Google import made column 1 about 30 pt too wide. A first native
width correction brought the dividers close to the source; a second measured
pass set the final widths to 191.97, 82.05, 83.02, 87.35, and 87.35 pt.
Tables and cell text remain native and editable; this generator changes column
widths only. Apply the emitted requests with a fresh requiredRevisionId, then
export and compare outputs 208-211 with the exact source pages.
"""

from __future__ import annotations

import argparse
import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_REVISION = "OzU2qvBfCzj2DA"
OUTPUT_TABLES = {
    208: "p53_i537",
    209: "p54_i568",
    210: "r179o210_i623",
    211: "p55_i623",
}
# Refined against the first native-width update: outputs 208-211 were still
# about 3 pt right of the source at internal rulings and 6 pt too wide overall.
COLUMN_WIDTHS_PT = (191.97, 82.05, 83.02, 87.35, 87.35)
EMU_PER_PT = 12_700


def build_requests() -> list[dict[str, object]]:
    requests: list[dict[str, object]] = []
    for output, table_id in OUTPUT_TABLES.items():
        for column_index, width_pt in enumerate(COLUMN_WIDTHS_PT):
            requests.append({
                "updateTableColumnProperties": {
                    "objectId": table_id,
                    "columnIndices": [column_index],
                    "tableColumnProperties": {
                        "columnWidth": {
                            "magnitude": round(width_pt * EMU_PER_PT),
                            "unit": "EMU",
                        }
                    },
                    "fields": "columnWidth",
                }
            })
    return requests


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--requests", action="store_true", help="print Slides API requests")
    parser.parse_args()
    print(json.dumps(build_requests(), indent=2))
