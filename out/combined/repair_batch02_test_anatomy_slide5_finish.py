#!/usr/bin/env python3
"""Final geometry pass for Batch 2 outputs 19–20 after R326 PDF review."""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "aJPpwWCn_0gdeg"
CODE_OBJECTS = ("r235o19_i321", "p6_i321")
EXPECTED_FINAL_LABELS = ("r235o19_i393", "p6_i393")


def requests() -> list[dict]:
    out = [{"updateParagraphStyle": {
        "objectId": object_id,
        "textRange": {"type": "ALL"},
        "style": {"indentFirstLine": {"magnitude": 12.5, "unit": "PT"}},
        "fields": "indentFirstLine",
    }} for object_id in CODE_OBJECTS]
    out.extend({"updatePageElementTransform": {
        "objectId": object_id,
        "applyMode": "ABSOLUTE",
        "transform": {
            "scaleX": 0.8,
            "scaleY": 0.16932,
            "translateX": 11201760,
            "translateY": 5719320,
            "unit": "EMU",
        },
    }} for object_id in EXPECTED_FINAL_LABELS)
    return out


if __name__ == "__main__":
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "expectedRevision": EXPECTED_REVISION,
        "outputs": [19, 20],
        "requests": requests(),
    }, ensure_ascii=False, indent=2))
