#!/usr/bin/env python3
"""Emit native Slides batchUpdate requests for Input Space slide 10's Key Idea.

Google import substitutes Arial, auto-shrinks this rotated mixed-style text,
and changes its line breaks. The verified pilot repair restores Source Sans
Pro 32 pt, disables import autofit as a side effect of the font update, and
reapplies bold to the four emphasized ranges while preserving color and
underline. Read the live presentation first and pass its Key Idea object ID;
the object ID varies by presentation.

Example:
  python3 out/combined/repair_batch02_inputspace_slide10_keyidea.py \
    --object-id p1_i455

The JSON is request data for the connected Slides batchUpdate tool, not a
network call. Supply the live presentation revision as requiredRevisionId.
"""

from __future__ import annotations

import argparse
import json

TEXT = (
    "Key Idea: a partition is a hypothesis about how the SUT’s behavior "
    "changes when the inputs change based on what you can infer from its "
    "interface\n"
)
EMPHASIZED = ("Key Idea", "partition", "hypothesis", "interface")


def requests(object_id: str) -> list[dict[str, object]]:
    result: list[dict[str, object]] = [
        {
            "updateTextStyle": {
                "objectId": object_id,
                "textRange": {"type": "ALL"},
                "style": {"fontFamily": "Source Sans Pro"},
                "fields": "fontFamily",
            }
        },
        {
            "updateTextStyle": {
                "objectId": object_id,
                "textRange": {"type": "ALL"},
                "style": {"fontSize": {"magnitude": 32, "unit": "PT"}, "bold": False},
                "fields": "fontSize,bold",
            }
        },
    ]
    cursor = 0
    for term in EMPHASIZED:
        start = TEXT.index(term, cursor)
        end = start + len(term)
        result.append(
            {
                "updateTextStyle": {
                    "objectId": object_id,
                    "textRange": {
                        "type": "FIXED_RANGE",
                        "startIndex": start,
                        "endIndex": end,
                    },
                    "style": {"bold": True},
                    "fields": "bold",
                }
            }
        )
        cursor = end
    # Slides applies the last emphasized run's style to the paragraph mark
    # unless the final text element is reset explicitly.
    result.append(
        {
            "updateTextStyle": {
                "objectId": object_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": len(TEXT) - 1,
                    "endIndex": len(TEXT),
                },
                "style": {"bold": False},
                "fields": "bold",
            }
        }
    )
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--object-id", required=True)
    args = parser.parse_args()
    print(json.dumps(requests(args.object_id), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
