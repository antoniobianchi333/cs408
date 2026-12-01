#!/usr/bin/env python3
"""Emit the guarded native Google Slides repair for Batch 2 output 164.

This removes the two whitespace-only bullet paragraphs imported into the
agenda on Input Space Partitioning source slide 6. It preserves all meaningful
paragraphs, editable text, source hierarchy, the divider rule, and speaker
notes. Re-read the live WIP and confirm p46_i415 plus both ranges before use.
"""

import json


def delete_text(start: int, end: int) -> dict:
    return {
        "deleteText": {
            "objectId": "p46_i415",
            "textRange": {
                "type": "FIXED_RANGE",
                "startIndex": start,
                "endIndex": end,
            },
        }
    }


# Delete later indices first so the earlier range remains valid.
requests = [delete_text(75, 79), delete_text(12, 16)]
print(json.dumps(requests, indent=2))
