#!/usr/bin/env python3
"""Round 395 repair: restore output 91's exact-source editable callout text."""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p32"
EXPECTED_REVISION = "JfSLZ5UrYRWuPA"
OLD_TEXT = "of faults are were\nintegration-related³"
NEW_TEXT = "of faults are\nintegration-related!"

REQUEST = {
    "replaceAllText": {
        "containsText": {"text": OLD_TEXT, "matchCase": True},
        "replaceText": NEW_TEXT,
        "pageObjectIds": [SLIDE_ID],
    }
}

if __name__ == "__main__":
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "expectedRevision": EXPECTED_REVISION,
        "doNotReplay": True,
        "requests": [REQUEST],
    }, indent=2))
