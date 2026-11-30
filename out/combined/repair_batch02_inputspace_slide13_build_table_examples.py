#!/usr/bin/env python3
"""Emit native Google Slides fixes for Input Space slide 13, outputs 203–208.

Google's PPTX import wraps the 28 pt table header and carries 30 pt Source Code
Pro text into compressed example boxes. Widen table column 0 by 30 pt, taking
7.5 pt from each of the four value columns; reduce the editable examples to
22 pt and widen the `null` box. The overall table width and reveal order stay
unchanged. Supply six live ordered slide IDs from a fresh native readback.
"""

from __future__ import annotations

import argparse
import json


TABLE_WIDTHS_EMU = (2_830_700, 949_450, 958_475, 1_009_400, 1_009_275)
EXAMPLE_SHAPES = (550, 551, 552, 553, 554, 555, 556, 557, 558, 560, 561)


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


def set_font(shape_id: str, size_pt: int = 22) -> dict:
    return {
        "updateTextStyle": {
            "objectId": shape_id,
            "textRange": {"type": "ALL"},
            "style": {"fontSize": {"magnitude": size_pt, "unit": "PT"}},
            "fields": "fontSize",
        }
    }


def widen_null(shape_id: str) -> dict:
    return {
        "updatePageElementTransform": {
            "objectId": shape_id,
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


def build_requests(slide_ids: list[str]) -> list[dict]:
    if len(slide_ids) != 6:
        raise ValueError("Expected six ordered slide IDs for outputs 203–208")

    requests: list[dict] = []
    for state_index, slide_id in enumerate(slide_ids, start=1):
        table_id = f"{slide_id}_i537"
        requests.extend(
            set_column(table_id, i, width)
            for i, width in enumerate(TABLE_WIDTHS_EMU[:state_index])
        )
        requests.extend(set_font(f"{slide_id}_i{shape_id}") for shape_id in EXAMPLE_SHAPES)
        requests.append(widen_null(f"{slide_id}_i550"))
        # The final b4 membership label appears only with the final build.
        if state_index == 6:
            requests.append(set_font(f"{slide_id}_i559"))
    return requests


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("slide_ids", nargs=6, help="Six ordered native slide object IDs")
    args = parser.parse_args()
    print(json.dumps({"requests": build_requests(args.slide_ids)}, separators=(",", ":")))


if __name__ == "__main__":
    main()
