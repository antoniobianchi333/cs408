#!/usr/bin/env python3
"""Correct recap-slide spacing on outputs 102–107 in the live WIP.

The final current Google render showed an extra blank paragraph after Today
and before the final question. Those spaces push the recap list and question
down relative to Fall PDF page 37. This request removes only those blank
paragraphs, shifts title/body text boxes to measured source baselines, and
adds 12 pt above Next Time to restore the observed source gap.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
REVISION_ID = "TfvUFQ2da0vxYQ"
EMU_PER_PT = 12700
SLIDES = ("r268o102", "r268o103", "r268o104", "r268o105", "r268o106", "p39")


def requests() -> list[dict]:
    output: list[dict] = []
    for slide in SLIDES:
        body = f"{slide}_i593"
        title = f"{slide}_i592"
        if slide == "p39":
            # Remove the final empty paragraph first so earlier indexes stay stable.
            output.append({"deleteText": {
                "objectId": body,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 74, "endIndex": 76},
            }})
        output.append({"deleteText": {
            "objectId": body,
            "textRange": {"type": "FIXED_RANGE", "startIndex": 8, "endIndex": 10},
        }})
        if slide in {"r268o106", "p39"}:
            output.append({"updateParagraphStyle": {
                "objectId": body,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 60, "endIndex": 72},
                "style": {"spaceAbove": {"magnitude": 27, "unit": "PT"}},
                "fields": "spaceAbove",
            }})
        sx = 3.69996 if slide == "p39" else 3.7
        title_sy = 0.7196400000000001 if slide == "p39" else 0.7196
        body_sy = 2.0955600000000003 if slide == "p39" else 2.0956
        for object_id, x, y, scale_x, scale_y, shift in (
            (title, 952560, 254160, sx, title_sy, 6),
            (body, 952560, 2590920, sx, body_sy, 11),
        ):
            output.append({"updatePageElementTransform": {
                "objectId": object_id,
                "applyMode": "ABSOLUTE",
                "transform": {
                    "scaleX": scale_x,
                    "scaleY": scale_y,
                    "translateX": x,
                    "translateY": y + shift * EMU_PER_PT,
                    "unit": "EMU",
                },
            }})
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compact", action="store_true")
    args = parser.parse_args()
    result = {
        "presentationId": PRESENTATION_ID,
        "requiredRevisionId": REVISION_ID,
        "outputs": list(range(102, 108)),
        "requests": requests(),
    }
    print(json.dumps(result, ensure_ascii=False,
                     separators=(",", ":") if args.compact else None,
                     indent=None if args.compact else 2))


if __name__ == "__main__":
    main()
