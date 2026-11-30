#!/usr/bin/env python3
"""Emit native Google Slides fixes for Batch 2 output 209 / Input Space 14.

The PPTX import wraps the editable table heading and splits the example labels
across lines. Widen the first table column by 30 pt, taking 7.5 pt from each
value column; reduce the example text from 30 pt to 22 pt and widen the null
text box. The table and every example remain editable. Supply the current live
slide object ID after reading the pilot or full WIP.
"""

from __future__ import annotations

import argparse
import json


TABLE_WIDTHS_EMU = (2_830_703, 949_452, 958_469, 1_009_396, 1_009_269)
EXAMPLE_SHAPES = tuple(range(581, 593))


def build_requests(slide_id: str) -> list[dict]:
    table_id = f"{slide_id}_i568"
    requests = [
        {
            "updateTableColumnProperties": {
                "objectId": table_id,
                "columnIndices": [index],
                "tableColumnProperties": {
                    "columnWidth": {"magnitude": width, "unit": "EMU"}
                },
                "fields": "columnWidth",
            }
        }
        for index, width in enumerate(TABLE_WIDTHS_EMU)
    ]
    requests.extend(
        {
            "updateTextStyle": {
                "objectId": f"{slide_id}_i{shape_id}",
                "textRange": {"type": "ALL"},
                "style": {"fontSize": {"magnitude": 22, "unit": "PT"}},
                "fields": "fontSize",
            }
        }
        for shape_id in EXAMPLE_SHAPES
    )
    requests.append(
        {
            "updatePageElementTransform": {
                "objectId": f"{slide_id}_i581",
                "applyMode": "ABSOLUTE",
                "transform": {
                    "scaleX": 0.32,
                    "scaleY": 0.429,
                    "translateX": 3_226_680,
                    "translateY": 7_763_760,
                    "unit": "EMU",
                },
            }
        }
    )
    return requests


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("slide_id", help="Live native slide object ID")
    args = parser.parse_args()
    print(json.dumps({"requests": build_requests(args.slide_id)}, separators=(",", ":")))


if __name__ == "__main__":
    main()
