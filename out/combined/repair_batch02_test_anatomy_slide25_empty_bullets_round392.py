#!/usr/bin/env python3
"""Round 392: remove imported blank bullet markers from outputs 69–74.

Each duplicated static build state ends in an empty bullet paragraph that is
not part of the visible source state. Delete only those paragraph bullets;
preserve the editable text, all meaningful list items, object geometry, and
the final paragraph terminators. Apply against the recorded revision guard.
"""

from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "z5DgTNEYUwyz1Q"
EMPTY_BULLET_RANGES = {
    69: (36, 37),
    70: (56, 57),
    71: (91, 92),
    72: (134, 135),
    73: (178, 179),
    74: (220, 221),
}


def requests() -> list[dict]:
    return [
        {
            "deleteParagraphBullets": {
                "objectId": f"r255o{slide}_i508",
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": start,
                    "endIndex": end,
                },
            }
        }
        for slide, (start, end) in EMPTY_BULLET_RANGES.items()
    ]


if __name__ == "__main__":
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "expectedRevision": EXPECTED_REVISION,
        "requests": requests(),
    }, indent=2))
