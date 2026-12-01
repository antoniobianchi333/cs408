#!/usr/bin/env python3
"""Emit a native Slides request to match the Input Space slide 10 line break.

Output 179 already uses the pilot-verified Source Sans Pro 32 pt styling.
The full WIP and pilot placed the words you can at the end of line two, while
the Fall reference starts line three with those words. Replace the preceding
space with a paragraph break in the editable Key Idea shape. Read the live
slide first and pass its current text-shape object ID; IDs vary by deck.
"""

from __future__ import annotations

import argparse
import json


TEXT = (
    "Key Idea: a partition is a hypothesis about how the SUT’s behavior "
    "changes when the inputs change based on what you can infer from its "
    "interface\n"
)
BREAK_BEFORE = "you can"
SPACE_INDEX = TEXT.index(" " + BREAK_BEFORE)


def requests(object_id: str) -> list[dict[str, object]]:
    return [
        {
            "deleteText": {
                "objectId": object_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": SPACE_INDEX,
                    "endIndex": SPACE_INDEX + 1,
                },
            }
        },
        {
            "insertText": {
                "objectId": object_id,
                "insertionIndex": SPACE_INDEX,
                "text": "\n",
            }
        },
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--object-id", required=True)
    args = parser.parse_args()
    print(json.dumps(requests(args.object_id), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
