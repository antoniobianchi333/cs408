#!/usr/bin/env python3
"""Emit native Slides geometry updates for Input Space sample-set text.

The exact Fall PDF keeps these sample strings on one line. The static PPTX
import made narrow text boxes wrap in Google Slides. This widens only the
editable text frames and preserves their original text, styles, and positions.
"""

from __future__ import annotations

import json


BASE_SHAPE_PT = 3_000_000 / 12_700


def request(object_id: str, x: int, y: int, width: float,
            height: float = 46.0) -> dict[str, object]:
    return {"updatePageElementTransform": {
        "objectId": object_id,
        "applyMode": "ABSOLUTE",
        "transform": {
            "scaleX": round(width / BASE_SHAPE_PT, 6),
            "scaleY": round(height / BASE_SHAPE_PT, 6),
            "translateX": x,
            "translateY": y,
            "unit": "EMU",
        },
    }}


def main() -> None:
    requests: list[dict[str, object]] = []

    # Source PDF pages 11, 13, and 14 use a repeated layout. Each tuple is
    # (object ID, source-matched frame translation x/y, repaired width, height).
    repeated = {
        "p51": [
            (473, 3226680, 7763760, 86, 46),
            (474, 3002040, 8864280, 72, 46),
            (475, 4769640, 8671320, 72, 46),
            (476, 7856280, 8076960, 125, 46),
            (477, 6628320, 8864280, 200, 46),
            (478, 5582520, 7978320, 72, 46),
            (479, 4231080, 7745760, 105, 70),
            (480, 3709800, 8960760, 105, 70),
            (481, 5505840, 8671320, 105, 70),
            (482, 9095760, 8864280, 105, 70),
            (483, 9353520, 8076960, 105, 70),
            (484, 6368040, 7978320, 105, 70),
        ],
        "p53": [
            (550, 3226680, 7763760, 86, 46),
            (551, 3002040, 8864280, 72, 46),
            (552, 4769640, 8671320, 72, 46),
            (553, 7856280, 8076960, 125, 46),
            (554, 8007840, 8864280, 200, 46),
            (555, 5582520, 7978320, 72, 46),
            (556, 4231080, 7745760, 105, 70),
            (557, 3709800, 8960760, 105, 70),
            (558, 5505840, 8671320, 105, 70),
            (559, 10475280, 8864280, 105, 70),
            (560, 9353520, 8076960, 105, 70),
            (561, 6368040, 7978320, 105, 70),
        ],
        "p54": [
            (581, 3226680, 7763760, 86, 46),
            (582, 3002040, 8864280, 72, 46),
            (583, 4769640, 8671320, 72, 46),
            (584, 7856280, 8076960, 125, 46),
            (585, 8007840, 8864280, 200, 46),
            (586, 5582520, 7978320, 72, 46),
            (587, 4231080, 7745760, 105, 70),
            (588, 3709800, 8960760, 105, 70),
            (589, 5505840, 8671320, 105, 70),
            (590, 10475280, 8864280, 105, 70),
            (591, 9353520, 8076960, 105, 70),
            (592, 6368040, 7978320, 105, 70),
        ],
    }
    for slide_id, items in repeated.items():
        for suffix, x, y, width, height in items:
            requests.append(request(f"{slide_id}_i{suffix}", x, y, width, height))

    # Source page 12 has three test-set columns; its text boxes are children of
    # native groups, but Slides accepts their child object IDs for transforms.
    grouped = [
        ("p52_i504", 509400, 7908120, 100, 46),
        ("p52_i505", 511560, 8894160, 74, 46),
        ("p52_i506", 513000, 8383680, 74, 46),
        ("p52_i507", 1513800, 7908120, 105, 70),
        ("p52_i508", 1247760, 8894160, 105, 70),
        ("p52_i509", 1298520, 8383680, 105, 70),
        ("p52_i510", 736920, 7377480, 180, 70),
        ("p52_i512", 3191400, 7890480, 100, 46),
        ("p52_i513", 3193560, 8876880, 74, 46),
        ("p52_i514", 3195360, 8366400, 74, 46),
        ("p52_i515", 4196160, 7890480, 105, 70),
        ("p52_i516", 3929760, 8876880, 105, 70),
        ("p52_i517", 3980520, 8366400, 105, 70),
        ("p52_i518", 3200400, 7377480, 180, 70),
        ("p52_i520", 6102360, 7890480, 100, 46),
        ("p52_i521", 6104520, 8876880, 160, 46),
        ("p52_i522", 6105960, 8366400, 74, 46),
        ("p52_i523", 7106760, 7890480, 105, 70),
        ("p52_i524", 8129160, 8894160, 105, 70),
        ("p52_i525", 6891480, 8366400, 105, 70),
        ("p52_i526", 6459120, 7377480, 180, 70),
        # Align the two OR labels to the source PDF's 203.79 pt and 426.95 pt
        # starts; Arial import otherwise abuts the first label and narrows the
        # second gap compared with the exact Fall page.
        ("p52_i529", 2588080, 7377480, 80, 70),
        ("p52_i532", 5422360, 7377480, 80, 70),
    ]
    for object_id, x, y, width, height in grouped:
        requests.append(request(object_id, x, y, width, height))

    print(json.dumps(requests, separators=(",", ":")))


if __name__ == "__main__":
    main()
