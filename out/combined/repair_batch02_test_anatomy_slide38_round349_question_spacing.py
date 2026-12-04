#!/usr/bin/env python3
"""Reduce the final recap question's residual paragraph gap on output 107."""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
REVISION_ID = "DBS6zO4pvvdy3A"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compact", action="store_true")
    args = parser.parse_args()
    result = {
        "presentationId": PRESENTATION_ID,
        "requiredRevisionId": REVISION_ID,
        "output": 107,
        "sourceSlideOrder": 38,
        "requests": [{"updateParagraphStyle": {
            "objectId": "p39_i593",
            "textRange": {"type": "FIXED_RANGE", "startIndex": 72, "endIndex": 122},
            "style": {"spaceAbove": {"magnitude": 0, "unit": "PT"}},
            "fields": "spaceAbove",
        }}],
    }
    print(json.dumps(result, ensure_ascii=False,
                     separators=(",", ":") if args.compact else None,
                     indent=None if args.compact else 2))


if __name__ == "__main__":
    main()
