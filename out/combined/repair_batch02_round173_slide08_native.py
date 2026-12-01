#!/usr/bin/env python3
"""Emit revision-guarded Slides API requests for Batch 2 outputs 167–169.

Input Space Keynote slide 8 / Fall PDF page 8 has three cumulative states:
portrait only, the opening sentence, and the completed sentence/code. The
existing root WIP has the completed slide at ``p48``. Duplicate that native
slide twice, move the original to the end of the three-state group, and trim
each version to its source build state. Keep the source photograph, callout,
and all prose/code editable as separate native elements.

Run ``duplicate`` first and verify slide order/IDs. Then run ``content`` using
a freshly read revision. This script emits request JSON and never calls Drive.
"""

from __future__ import annotations

import argparse
import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p48"
STATE_1 = "r173o167"
STATE_2 = "r173o168"
SOURCE_ELEMENT_IDS = tuple(f"p48_i{i}" for i in range(425, 434))
CURRENT_OPENING = "I’m going to need you to come in\n"
PROSE_SUFFIX = " on Monday and write some tests\nfor this function:\n"
CODE_PUBLIC = "public boolean\n"
CODE_METHOD = "inSortedList(int[] a, int n)"


def utf16_length(value: str) -> int:
    """Slides API text ranges count UTF-16 code units."""
    return len(value.encode("utf-16-le")) // 2


def clone_map(source_slide: str, target_slide: str) -> dict[str, str]:
    result = {source_slide: target_slide}
    for index in range(425, 434):
        source = f"{source_slide}_i{index}"
        result[source] = f"{target_slide}_i{index}"
    return result


def duplicate_requests() -> list[dict]:
    return [
        {
            "duplicateObject": {
                "objectId": SOURCE_SLIDE,
                "objectIds": clone_map(SOURCE_SLIDE, STATE_1),
            }
        },
        {
            "duplicateObject": {
                "objectId": STATE_1,
                "objectIds": clone_map(STATE_1, STATE_2),
            }
        },
        # The clones are inserted after p48. Move the completed source slide
        # behind them so the output order is state 1, state 2, completed state.
        {"updateSlidesPosition": {"slideObjectIds": [SOURCE_SLIDE], "insertionIndex": 50}},
    ]


def _delete(object_id: str) -> dict:
    return {"deleteObject": {"objectId": object_id}}


def _style(object_id: str, start: int, end: int, values: dict) -> dict:
    return {
        "updateTextStyle": {
            "objectId": object_id,
            "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
            "style": values,
            "fields": ",".join(values),
        }
    }


def content_requests() -> list[dict]:
    state1_text = f"{STATE_1}_i431"
    state1_continuation = f"{STATE_1}_i432"
    state2_text = f"{STATE_2}_i431"
    state2_continuation = f"{STATE_2}_i432"
    final_text = "p48_i431"
    final_continuation = "p48_i432"

    insert_at = utf16_length(CURRENT_OPENING) - 1  # preserve final paragraph newline
    prose_end = insert_at + utf16_length(PROSE_SUFFIX)
    public_end = prose_end + utf16_length(CODE_PUBLIC)
    final_end = public_end + utf16_length(CODE_METHOD)
    monday_start = insert_at + utf16_length(" on ")
    monday_end = monday_start + utf16_length("Monday")
    method_start = public_end
    method_name_end = method_start + utf16_length("inSortedList")

    black = {"red": 0, "green": 0, "blue": 0}
    return [
        # Output 167: the portrait and surrounding source layout appear first.
        _delete(state1_text),
        _delete(state1_continuation),
        # Output 168: show only the first sentence reveal.
        _delete(state2_continuation),
        {
            "updateTextStyle": {
                "objectId": state2_text,
                "textRange": {"type": "ALL"},
                "style": {
                    "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400},
                    "fontSize": {"magnitude": 36, "unit": "PT"},
                    "foregroundColor": {"opaqueColor": {"rgbColor": black}},
                },
                "fields": "weightedFontFamily,fontSize,foregroundColor",
            }
        },
        # Output 169: merge both source text boxes into one editable text box.
        {
            "insertText": {
                "objectId": final_text,
                "insertionIndex": insert_at,
                "text": PROSE_SUFFIX + CODE_PUBLIC + CODE_METHOD,
            }
        },
        {
            "updateTextStyle": {
                "objectId": final_text,
                "textRange": {"type": "ALL"},
                "style": {
                    "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400},
                    "fontSize": {"magnitude": 36, "unit": "PT"},
                    "foregroundColor": {"opaqueColor": {"rgbColor": black}},
                },
                "fields": "weightedFontFamily,fontSize,foregroundColor",
            }
        },
        _style(final_text, prose_end, public_end, {
            "weightedFontFamily": {"fontFamily": "Source Code Pro", "weight": 400},
            "fontSize": {"magnitude": 27, "unit": "PT"},
        }),
        _style(final_text, public_end, final_end, {
            "weightedFontFamily": {"fontFamily": "Source Code Pro", "weight": 400},
            "fontSize": {"magnitude": 30, "unit": "PT"},
        }),
        _style(final_text, monday_start, monday_end, {
            "foregroundColor": {"opaqueColor": {"rgbColor": {"red": 0, "green": 0.27450982, "blue": 0.15294118}}},
        }),
        _style(final_text, method_start, method_name_end, {
            "bold": True,
            "foregroundColor": {"opaqueColor": {"rgbColor": {"red": 0.1882353, "green": 0.56078434, "blue": 0.8156863}}},
        }),
        _delete(final_continuation),
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("duplicate", "content"))
    args = parser.parse_args()
    requests = duplicate_requests() if args.phase == "duplicate" else content_requests()
    print(json.dumps({"presentationId": PRESENTATION_ID, "phase": args.phase, "requests": requests}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
