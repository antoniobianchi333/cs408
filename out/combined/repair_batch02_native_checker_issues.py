#!/usr/bin/env python3
"""Emit a focused native cleanup from the Slides issue-checker JSON.

The checker report is ignored build evidence. This script generates requests
only: it does not call Drive. It removes bullet formatting from empty
paragraphs, repairs the two source list markers on output 89 as native bullets,
and removes the confirmed visible presenter-notes spill on output 78.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("issue_report", type=Path)
    args = parser.parse_args()
    report = json.loads(args.issue_report.read_text(encoding="utf-8"))
    requests: list[dict] = []

    for issue in report.get("issues", []):
        if issue.get("code") != "EMPTY_BULLET_PARAGRAPH":
            continue
        r = issue["range"]
        requests.append({
            "deleteParagraphBullets": {
                "objectId": issue["objectId"],
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": r["startIndex"],
                    "endIndex": r["endIndex"],
                },
            }
        })

    # The scale-down text shape on output 78 is imported presenter notes, not
    # slide content. The Fall PDF confirms it is absent from the source slide.
    requests.append({"deleteObject": {"objectId": "p78_i1438"}})

    # Output 89's source list has two visible bullet markers followed by tuple
    # text. The PPTX import represented them as text while applying an empty
    # native marker. Convert to real native bullets and keep the measured inset.
    requests.append({
        "deleteParagraphBullets": {
            "objectId": "p89_i1571",
            "textRange": {"type": "FIXED_RANGE", "startIndex": 90, "endIndex": 162},
        }
    })
    # Remove the higher-index typed marker first so the lower range stays valid.
    requests.extend([
        {"deleteText": {
            "objectId": "p89_i1571",
            "textRange": {"type": "FIXED_RANGE", "startIndex": 126, "endIndex": 128},
        }},
        {"deleteText": {
            "objectId": "p89_i1571",
            "textRange": {"type": "FIXED_RANGE", "startIndex": 90, "endIndex": 92},
        }},
        {"createParagraphBullets": {
            "objectId": "p89_i1571",
            "textRange": {"type": "FIXED_RANGE", "startIndex": 90, "endIndex": 158},
            "bulletPreset": "BULLET_DISC_CIRCLE_SQUARE",
        }},
        {"updateParagraphStyle": {
            "objectId": "p89_i1571",
            "textRange": {"type": "FIXED_RANGE", "startIndex": 90, "endIndex": 158},
            "style": {
                "indentStart": {"magnitude": 52, "unit": "PT"},
                "indentFirstLine": {"magnitude": 23, "unit": "PT"},
            },
            "fields": "indentStart,indentFirstLine",
        }},
    ])
    print(json.dumps(requests, ensure_ascii=False, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
