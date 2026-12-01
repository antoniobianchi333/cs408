#!/usr/bin/env python3
"""Emit guarded native Google Slides requests for Batch 2 outputs 165–166.

Output 165 is the first editable state of Input Space Keynote slide 7 and
contains only the sentence ending in “Saturday”. Output 166 is the completed
thought-cloud state. The importer split the continuation into an overlapping
text box; this repair merges the continuation into the first box while keeping
the prose and code in their source fonts. The two states remain separate,
editable slides, in order. Re-read the live WIP and verify the object IDs and
revision before applying the requests.
"""

from __future__ import annotations

import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
FIRST_STATE_SLIDE = "p47"
FIRST_STATE_CONTINUATION = "p47_i424"
FINAL_STATE_SLIDE = "r172o166"
FINAL_STATE_TEXT = "r172o166_i423"
FINAL_STATE_CONTINUATION = "r172o166_i424"
CURRENT_TEXT = "I’m going to need you to come in on Saturday\n"
PROSE_SUFFIX = " and write some tests\nfor this function:\n"
CODE_SUFFIX = "public boolean\nfoo(int[] a, int n)"


def utf16_length(value: str) -> int:
    """Google Slides text indices count UTF-16 code units."""
    return len(value.encode("utf-16-le")) // 2


def _delete(object_id: str) -> dict:
    return {"deleteObject": {"objectId": object_id}}


def build_requests() -> list[dict]:
    insert_at = utf16_length(CURRENT_TEXT) - 1  # before the protected newline
    prose_end = insert_at + utf16_length(PROSE_SUFFIX)
    code_end = prose_end + utf16_length(CODE_SUFFIX)
    return [
        # State 1/2: omit the overlapping continuation so this slide shows
        # only the source's initial phrase ending in the orange “Saturday”.
        _delete(FIRST_STATE_CONTINUATION),
        # State 2/2: merge the continuation into its editable sentence box.
        {
            "insertText": {
                "objectId": FINAL_STATE_TEXT,
                "insertionIndex": insert_at,
                "text": PROSE_SUFFIX + CODE_SUFFIX,
            }
        },
        {
            "updateTextStyle": {
                "objectId": FINAL_STATE_TEXT,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": insert_at,
                    "endIndex": prose_end,
                },
                "style": {
                    "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400},
                    "fontSize": {"magnitude": 36, "unit": "PT"},
                    "foregroundColor": {"opaqueColor": {"rgbColor": {"red": 0, "green": 0, "blue": 0}}},
                },
                "fields": "weightedFontFamily,fontSize,foregroundColor",
            }
        },
        {
            "updateTextStyle": {
                "objectId": FINAL_STATE_TEXT,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": prose_end,
                    "endIndex": code_end,
                },
                "style": {
                    "weightedFontFamily": {"fontFamily": "Source Code Pro", "weight": 400},
                    "fontSize": {"magnitude": 29, "unit": "PT"},
                    "foregroundColor": {"opaqueColor": {"rgbColor": {"red": 0, "green": 0, "blue": 0}}},
                },
                "fields": "weightedFontFamily,fontSize,foregroundColor",
            }
        },
        _delete(FINAL_STATE_CONTINUATION),
    ]


if __name__ == "__main__":
    print(json.dumps(build_requests(), indent=2, ensure_ascii=False))
