#!/usr/bin/env python3
"""Emit native requests to restore the missing Input Space output-217 portrait.

Current WIP output 217 already has the expected editable portrait object, but
the fresh Google export does not paint it although output 218 uses the same
image and transform visibly. To reset the renderer's page-element resource,
create a new editable picture from the just-read Google Slides image content
URL at the existing exact frame, then delete the old picture. Pass a fresh
contentUrl from get_slide; do not shell-download that reference. Guard the
resulting requests with a fresh presentation revision before applying them.
"""
from __future__ import annotations

import argparse
import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "r182o217"
OLD_PORTRAIT_ID = "r182o217_source_portrait"
NEW_PORTRAIT_ID = "r182o217_portrait_repaired"
FRAME_SIZE = {
    "width": {"magnitude": 5500, "unit": "EMU"},
    "height": {"magnitude": 8550, "unit": "EMU"},
}
FRAME_TRANSFORM = {
    "scaleX": 304.8,
    "scaleY": 304.8,
    "translateX": 0,
    "translateY": 7147560,
    "unit": "EMU",
}


def build_requests(image_url: str) -> list[dict[str, object]]:
    if not image_url.startswith("https://"):
        raise ValueError("Pass a fresh HTTPS image contentUrl from native readback")
    return [
        {
            "createImage": {
                "objectId": NEW_PORTRAIT_ID,
                "url": image_url,
                "elementProperties": {
                    "pageObjectId": SLIDE_ID,
                    "size": FRAME_SIZE,
                    "transform": FRAME_TRANSFORM,
                },
            }
        },
        {"deleteObject": {"objectId": OLD_PORTRAIT_ID}},
    ]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image_url", help="Fresh Slides get_slide image.contentUrl")
    args = parser.parse_args()
    print(
        json.dumps(
            {
                "presentationId": PRESENTATION_ID,
                "requests": build_requests(args.image_url),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
