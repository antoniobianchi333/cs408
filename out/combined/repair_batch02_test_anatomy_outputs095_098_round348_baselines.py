#!/usr/bin/env python3
"""Align Batch 2 outputs 95–98 text baselines with the available source renders.

Output 95 uses six editable narrative boxes and an editable title. Outputs
96–98 are the three cumulative states of source slide 36 and share the same
body-box position. This generator shifts output 95's title by 6 pt and all
affected narrative text boxes by 10 pt without changing text, style, or order.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
REVISION_ID = "09UwfdenwLTZug"
EMU_PER_PT = 12700

# Existing native transforms read from the live deck at REVISION_ID.
ELEMENTS = {
    "r265_p36_title": (2.9633, 0.2625, 182880, 198120, 6),
    "r265_p36_primary_1_text": (3.81, 0.2455, 679450, 1652270, 10),
    "r265_p36_primary_2_text": (3.81, 0.2455, 679450, 2432050, 10),
    "r265_p36_secondary_1_text": (3.302, 0.2117, 1365250, 3194050, 10),
    "r265_p36_secondary_2_text": (3.302, 0.2117, 1365250, 3863975, 10),
    "r265_p36_secondary_3_text": (3.302, 0.2117, 1365250, 4518025, 10),
    "r265_p36_primary_3_text": (3.81, 0.2455, 679450, 5214620, 10),
    "r266o96_i582": (3.884, 2.5324, 622300, 1706880, 10),
    "r266o97_i582": (3.884, 2.5324, 622300, 1706880, 10),
    "p37_i582": (3.884, 2.5324, 622300, 1706880, 10),
}


def requests() -> list[dict]:
    output = []
    for object_id, (scale_x, scale_y, x, y, shift_pt) in ELEMENTS.items():
        output.append({"updatePageElementTransform": {
            "objectId": object_id,
            "applyMode": "ABSOLUTE",
            "transform": {
                "scaleX": scale_x,
                "scaleY": scale_y,
                "translateX": x,
                "translateY": y + shift_pt * EMU_PER_PT,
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
        "outputs": [95, 96, 97, 98],
        "sourceOrder": [35, 36, 36, 36],
        "requests": requests(),
    }
    print(json.dumps(result, ensure_ascii=False,
                     separators=(",", ":") if args.compact else None,
                     indent=None if args.compact else 2))


if __name__ == "__main__":
    main()
