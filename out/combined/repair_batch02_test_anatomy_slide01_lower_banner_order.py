#!/usr/bin/env python3
"""Raise the editable lower title banner above the oversized imported image."""

import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "TuxYCxyEkBMpvw"
SLIDE_ID = "p2"
LOWER_BANNER_ID = "p2_i235"


if __name__ == "__main__":
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "expectedRevisionId": EXPECTED_REVISION,
        "slideId": SLIDE_ID,
        "objectId": LOWER_BANNER_ID,
        "operation": "BRING_TO_FRONT",
        "requests": [{
            "updatePageElementsZOrder": {
                "pageElementObjectIds": [LOWER_BANNER_ID],
                "operation": "BRING_TO_FRONT",
            }
        }],
    }, indent=2))
