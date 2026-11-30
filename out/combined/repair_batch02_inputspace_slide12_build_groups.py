#!/usr/bin/env python3
"""Emit native repairs for Batch 2 Input Space slide 12 build states.

The Google import leaves the table and example objects editable but renders
the first table header too narrow and imports the grouped example labels at
30 pt, causing wraps and overlap. Widen table column 0 by 30 pt (taking 10 pt
from each numeric column), size grouped Test Set text at 20 pt, and size the
two OR labels at 22 pt. Slide IDs are supplied from a fresh native readback.
"""

from __future__ import annotations

import argparse
import json


TABLE_WIDTHS_EMU = (2_873_121, 1_164_844, 1_014_095, 1_069_086)
GROUP_CHILDREN = {
    503: range(504, 511),
    511: range(512, 519),
    519: range(520, 527),
}
OR_LABELS = (529, 532)
GROUPED_TEXT_PT = 22
OR_TEXT_PT = 22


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


def set_font(shape_id: str, size_pt: int) -> dict:
    return {
        "updateTextStyle": {
            "objectId": shape_id,
            "textRange": {"type": "ALL"},
            "style": {"fontSize": {"magnitude": size_pt, "unit": "PT"}},
            "fields": "fontSize",
        }
    }


def build_requests(slide_ids: list[str]) -> list[dict]:
    if len(slide_ids) != 5:
        raise ValueError("Expected exactly five ordered slide IDs for outputs 198–202")

    requests: list[dict] = []
    for state_index, slide_id in enumerate(slide_ids, start=1):
        requests.extend(
            set_column(f"{slide_id}_i491", i, width)
            for i, width in enumerate(TABLE_WIDTHS_EMU)
        )
        visible_groups = [503]
        if state_index >= 3:
            visible_groups.append(511)
        if state_index >= 5:
            visible_groups.append(519)

        for group_id in visible_groups:
            requests.extend(
                set_font(f"{slide_id}_i{child_id}", GROUPED_TEXT_PT)
                for child_id in GROUP_CHILDREN[group_id]
            )

        # OR 1 appears starting in state 2; OR 2 appears starting in state 4.
        if state_index >= 2:
            requests.append(set_font(f"{slide_id}_i{OR_LABELS[0]}", OR_TEXT_PT))
            requests.append({"updatePageElementTransform": {
                "objectId": f"{slide_id}_i{OR_LABELS[0]}",
                "applyMode": "ABSOLUTE",
                "transform": {"scaleX": 0.2357, "scaleY": 0.29604,
                              "translateX": 2_537_280, "translateY": 7_377_480,
                              "unit": "EMU"},
            }})
        if state_index >= 4:
            requests.append(set_font(f"{slide_id}_i{OR_LABELS[1]}", OR_TEXT_PT))
            requests.append({"updatePageElementTransform": {
                "objectId": f"{slide_id}_i{OR_LABELS[1]}",
                "applyMode": "ABSOLUTE",
                "transform": {"scaleX": 0.2357, "scaleY": 0.29604,
                              "translateX": 5_371_560, "translateY": 7_377_480,
                              "unit": "EMU"},
            }})
        if state_index >= 5:
            requests.append({"updatePageElementTransform": {
                "objectId": f"{slide_id}_i521",
                "applyMode": "ABSOLUTE",
                "transform": {"scaleX": 0.53, "scaleY": 0.429,
                              "translateX": 6_104_520, "translateY": 8_876_880,
                              "unit": "EMU"},
            }})
    return requests


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("slide_ids", nargs=5, help="Five ordered native slide object IDs")
    args = parser.parse_args()
    print(json.dumps({"requests": build_requests(args.slide_ids)}, separators=(",", ":")))


if __name__ == "__main__":
    main()
