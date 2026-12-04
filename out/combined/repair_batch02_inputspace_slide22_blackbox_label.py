#!/usr/bin/env python3
"""Emit the native color update for the editable Black Box / SUT label.

Google Slides cannot reproduce the source's white-outline text effect. The
documented editable approximation uses dark gray lettering, so this generator
changes only the foreground color on native text object p62_i697 (output 249).
"""

import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p62"
TEXT_OBJECT_ID = "p62_i697"
COLOR = {"red": 0.35, "green": 0.35, "blue": 0.35}


def build_request() -> dict[str, object]:
    return {
        "updateTextStyle": {
            "objectId": TEXT_OBJECT_ID,
            "textRange": {"type": "ALL"},
            "style": {"foregroundColor": {"opaqueColor": {"rgbColor": COLOR}}},
            "fields": "foregroundColor",
        }
    }


if __name__ == "__main__":
    print(json.dumps(build_request(), indent=2))
