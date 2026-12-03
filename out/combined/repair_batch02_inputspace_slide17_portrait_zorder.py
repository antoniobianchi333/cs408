#!/usr/bin/env python3
"""Emit a revision-guarded native z-order repair for Input Space output 217.

The source build map expects the clipped portrait on state 1/8. Current native
readback contains the editable picture, but the fresh Google PDF does not paint
it on output 217. Bring that existing picture to the front; do not replace or
flatten it. Apply the request only after confirming the expected WIP revision
and slide/object IDs, then export and visually inspect all eight states.
"""
from __future__ import annotations

import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "000Uwi0PTRs3rw"
SLIDE_ID = "r182o217"
PORTRAIT_ID = "r182o217_source_portrait"


def build_requests() -> list[dict[str, object]]:
    return [
        {
            "updatePageElementsZOrder": {
                "pageElementObjectIds": [PORTRAIT_ID],
                "operation": "BRING_TO_FRONT",
            }
        }
    ]


if __name__ == "__main__":
    print(
        json.dumps(
            {
                "presentationId": PRESENTATION_ID,
                "expectedRevisionId": EXPECTED_REVISION,
                "slideId": SLIDE_ID,
                "requests": build_requests(),
            },
            indent=2,
        )
    )
