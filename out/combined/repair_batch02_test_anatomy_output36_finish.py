#!/usr/bin/env python3
"""Finish source-fit typography and list numbering on Batch 2 output 36.

R334 raised the editable dictionary text from 27.9 pt to 31.5 pt. Its fresh
Google PDF then matched the source line endings, but line leading accumulated
about 4 pt per wrapped line, nested paragraphs started too far right, and the
editable second definition lacked its visible ``(2)`` marker. This follow-up
sets 90% line spacing, adjusts only the affected paragraph indents, and inserts
``(2)`` as editable text. It leaves text content, emphasis, imagery, code, and
all other slides unchanged. The requests are guarded to the R334 revision and
must not be replayed after they have been applied.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "a56GP_lokRLXmw"
SLIDE_ID = "p11"  # Output 36; Test Anatomy source slide 10, build state 6/6.
TEXT_ID = "p11_i411"


def build_requests() -> list[dict]:
    req = [
        {
            "updateParagraphStyle": {
                "objectId": TEXT_ID,
                "textRange": {"type": "ALL"},
                "style": {"lineSpacing": 90},
                "fields": "lineSpacing",
            }
        }
    ]
    for start, end, indent_start, first_line in [
        (85, 246, 50.0, 26.29),
        (246, 281, 69.49, 45.78),
        (281, 316, 44.0, 12.0),
    ]:
        req.append(
            {
                "updateParagraphStyle": {
                    "objectId": TEXT_ID,
                    "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                    "style": {
                        "indentStart": {"magnitude": indent_start, "unit": "PT"},
                        "indentFirstLine": {"magnitude": first_line, "unit": "PT"},
                    },
                    "fields": "indentStart,indentFirstLine",
                }
            }
        )
    req.append(
        {
            "insertText": {
                "objectId": TEXT_ID,
                "insertionIndex": 281,
                "text": "(2) ",
            }
        }
    )
    return req


if __name__ == "__main__":
    print(
        json.dumps(
            {
                "presentationId": PRESENTATION_ID,
                "expectedRevision": EXPECTED_REVISION,
                "slideObjectId": SLIDE_ID,
                "outputSlide": 36,
                "sourceDeck": "03-408st-Test-Anatomy.key",
                "sourceSlide": 10,
                "buildState": "6/6",
                "requests": build_requests(),
            },
            indent=2,
        )
    )
