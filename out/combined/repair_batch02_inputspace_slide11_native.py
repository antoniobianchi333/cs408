#!/usr/bin/env python3
"""Build native Slides requests for Input Space source slide 11.

The exact Fall PDF and source PPTX use Source Sans Pro 59 pt for the title and
36 pt for the mixed-style body. Google import substituted Arial and placed the
body text about 15 pt too far right. This generator restores only the font
family/size and body paragraph indent, preserving each run's bold, underline,
color, wording, and the bullet glyph indentation. Pass the 18 live slide IDs
from current native readback, then apply with that presentation revision.
"""

from __future__ import annotations

import argparse
import json


def build(slide_ids: list[str]) -> list[dict[str, object]]:
    requests: list[dict[str, object]] = []
    for slide_id in slide_ids:
        for suffix, size in (("i456", 59), ("i457", 36)):
            requests.append({
                "updateTextStyle": {
                    "objectId": f"{slide_id}_{suffix}",
                    "textRange": {"type": "ALL"},
                    "style": {"fontFamily": "Source Sans Pro", "fontSize": {"magnitude": size, "unit": "PT"}},
                    "fields": "fontFamily,fontSize",
                }
            })
        requests.append({
            "updateParagraphStyle": {
                "objectId": f"{slide_id}_i457",
                "textRange": {"type": "ALL"},
                "style": {
                    "indentStart": {"magnitude": 21, "unit": "PT"},
                    "indentFirstLine": {"magnitude": 11.4, "unit": "PT"},
                },
                "fields": "indentStart,indentFirstLine",
            }
        })
    return requests


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--slide-object-id", action="append", required=True)
    args = parser.parse_args()
    print(json.dumps(build(args.slide_object_id), ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    main()
