#!/usr/bin/env python3
"""Emit native Google Slides repair requests for Batch 2 outputs 162–163.

The requests remove imported whitespace-only agenda paragraphs from the two
editable body shapes, widen the existing editable legend labels on output
163, and reduce those labels from 14 pt to 11 pt so each source label fits on
one line. They preserve the native diagram objects and speaker notes.
Before applying, re-read the WIP and confirm slide IDs, object IDs, text
indices, and the revision precondition still match.

Default output contains only the still-pending font-size repair, so it is safe
to rerun after the initial geometry/text cleanup has landed. Add
--full-from-pristine-wip only when rebuilding a deck before any Round 170
requests have been applied.

Usage:
  python3 out/combined/repair_batch02_round170_agenda_legend_native.py \
    > out/.build/batch-02/round170-native-repair-requests.json
"""

from __future__ import annotations

import argparse
import json


def delete_text(object_id: str, start: int, end: int) -> dict:
    return {"deleteText": {"objectId": object_id, "textRange": {
        "type": "FIXED_RANGE", "startIndex": start, "endIndex": end,
    }}}


def set_width(object_id: str, x: int, y: int, sx: float, sy: float) -> dict:
    return {"updatePageElementTransform": {
        "objectId": object_id,
        "applyMode": "ABSOLUTE",
        "transform": {
            "scaleX": sx, "scaleY": sy,
            "translateX": x, "translateY": y,
            "unit": "EMU",
        },
    }}


def set_font_size(object_id: str, size: float = 11) -> dict:
    return {"updateTextStyle": {
        "objectId": object_id,
        "textRange": {"type": "ALL"},
        "style": {"fontSize": {"magnitude": size, "unit": "PT"}},
        "fields": "fontSize",
    }}


layout_requests = [
    # Delete from the end first so the earlier text indices remain valid.
    delete_text("p44_i288", 75, 79),
    delete_text("p44_i288", 12, 16),
    # The source's page-5 body has two whitespace-only paragraphs.
    delete_text("p45_i291", 12, 16),
    # Restore widths for the existing editable labels.
    set_width("p45_i365", 11128320, 2601000, 0.44, 0.1554),
    set_width("p45_i366", 11128320, 3041640, 0.52, 0.21804),
    set_width("p45_i367", 11128320, 3481920, 0.44, 0.1554),
    set_width("p45_i375", 11124000, 3846600, 0.52, 0.21804),
    set_width("p45_i370", 11137680, 4234680, 0.47, 0.1554),
    set_width("p45_i373", 11158200, 4626360, 0.46, 0.1554),
    set_width("p45_i293", 11201760, 5719320, 0.58, 0.1554),
]

font_requests = [set_font_size(object_id) for object_id in (
    "p45_i365", "p45_i366", "p45_i367", "p45_i375",
    "p45_i370", "p45_i373", "p45_i293",
)]

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument(
    "--full-from-pristine-wip", action="store_true",
    help="include the initial whitespace and label-width edits; do not use on a WIP where those requests already landed",
)
args = parser.parse_args()
requests = (layout_requests + font_requests) if args.full_from_pristine_wip else font_requests
print(json.dumps(requests, indent=2))
