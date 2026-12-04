#!/usr/bin/env python3
"""Follow up R325 on Batch 2 outputs 19–20 after PDF inspection.

R325's 14 pt source-font legend labels still wrapped in Google's PDF despite
the native transform readback. Widen their editable text frames further. The
numbered list still suppressed the marker on its intentional blank paragraph;
insert a zero-width character there so Slides treats it as a numbered item
while it remains visually blank. Review the fresh Google PDF before accepting.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "YAlYk2xoVZ0eJA"
LABELS = {
    "r235o19": ("r235o19_i382", "r235o19_i383", "r235o19_i384", "r235o19_i387", "r235o19_i392"),
    "p6": ("p6_i382", "p6_i383", "p6_i384", "p6_i387", "p6_i390", "p6_i392"),
}
Y = {
    "_i382": 5786640,
    "_i383": 6227280,
    "_i384": 6667560,
    "_i387": 7420320,
    "_i390": 7812000,
    "_i392": 7032240,
}


def requests() -> list[dict]:
    out: list[dict] = []
    # Expand transparent frames beyond the legend boundary so Source Sans Pro
    # labels stay on one line; the text itself remains inside the panel.
    for label_ids in LABELS.values():
        for object_id in label_ids:
            out.append({"updatePageElementTransform": {
                "objectId": object_id,
                "applyMode": "ABSOLUTE",
                "transform": {
                    "scaleX": 0.8,
                    "scaleY": 0.16932,
                    "translateX": 749880 if object_id.endswith("_i392") else 753840,
                    "translateY": Y[object_id[-5:]],
                    "unit": "EMU",
                },
            }})
    # R325's merged code text puts the blank paragraph's visible space at 154
    # and its paragraph terminator at 155. The prior follow-up inserted the
    # zero-width character at 151, inside "inventory"; remove it first, then
    # insert it before the blank paragraph terminator at the adjusted index
    # 154. This keeps the source word intact and the blank line visually blank.
    for object_id in ("r235o19_i321", "p6_i321"):
        out.append({"deleteText": {
            "objectId": object_id,
            "textRange": {"type": "FIXED_RANGE", "startIndex": 151, "endIndex": 152},
        }})
        out.append({"insertText": {
            "objectId": object_id,
            "insertionIndex": 154,
            "text": "\u200b",
        }})
    return out


if __name__ == "__main__":
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "expectedRevision": EXPECTED_REVISION,
        "outputs": [19, 20],
        "requests": requests(),
    }, ensure_ascii=False, indent=2))
