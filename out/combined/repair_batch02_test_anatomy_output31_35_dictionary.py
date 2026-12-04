#!/usr/bin/env python3
"""Match the first five states of Test Anatomy source slide 10 to repaired output 36.

Round 338 corrected output 36's dictionary typography and paragraph layout.
Outputs 31-35 are cumulative editable builds from the same source slide and
still carried the original 27.9 pt styling. This revision-guarded generator
applies the verified 31.5 pt size, 90% leading, source-fit paragraph indents,
and first-definition spacing to their editable dictionary text. Output 35 is
the first state showing the second numbered entry, so its visible ``(2)``
marker is restored at the verified paragraph boundary. Code, image, title,
slide order, and all other native objects are untouched.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "7XQGXtbllGQAfA"
OUTPUTS = [
    {"output_slide": 31, "slide_id": "r243o31", "text_id": "r243o31_i411", "end": 17},
    {"output_slide": 32, "slide_id": "r243o32", "text_id": "r243o32_i411", "end": 85},
    {"output_slide": 33, "slide_id": "r243o33", "text_id": "r243o33_i411", "end": 246},
    {"output_slide": 34, "slide_id": "r243o34", "text_id": "r243o34_i411", "end": 281},
    {"output_slide": 35, "slide_id": "r243o35", "text_id": "r243o35_i411", "end": 316},
]


def build_requests() -> list[dict]:
    requests: list[dict] = []
    for row in OUTPUTS:
        text_id = row["text_id"]
        end = row["end"]
        requests.extend(
            [
                {
                    "updateTextStyle": {
                        "objectId": text_id,
                        "textRange": {"type": "ALL"},
                        "style": {"fontSize": {"magnitude": 31.5, "unit": "PT"}},
                        "fields": "fontSize",
                    }
                },
                {
                    "updateParagraphStyle": {
                        "objectId": text_id,
                        "textRange": {"type": "ALL"},
                        "style": {"lineSpacing": 90},
                        "fields": "lineSpacing",
                    }
                },
            ]
        )
        if end >= 85:
            requests.append(
                {
                    "updateParagraphStyle": {
                        "objectId": text_id,
                        "textRange": {"type": "FIXED_RANGE", "startIndex": 17, "endIndex": 85},
                        "style": {"spaceAbove": {"magnitude": 7, "unit": "PT"}},
                        "fields": "spaceAbove",
                    }
                }
            )
        for start, stop, indent_start, first_line in [
            (85, 246, 50.0, 26.29),
            (246, 281, 69.49, 45.78),
        ]:
            if end >= stop:
                requests.append(
                    {
                        "updateParagraphStyle": {
                            "objectId": text_id,
                            "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": stop},
                            "style": {
                                "indentStart": {"magnitude": indent_start, "unit": "PT"},
                                "indentFirstLine": {"magnitude": first_line, "unit": "PT"},
                            },
                            "fields": "indentStart,indentFirstLine",
                        }
                    }
                )
        if row["output_slide"] == 35:
            requests.append(
                {
                    "insertText": {
                        "objectId": text_id,
                        "insertionIndex": 281,
                        "text": "(2) ",
                    }
                }
            )
            requests.append(
                {
                    "updateParagraphStyle": {
                        "objectId": text_id,
                        "textRange": {"type": "FIXED_RANGE", "startIndex": 281, "endIndex": 320},
                        "style": {
                            "indentStart": {"magnitude": 44, "unit": "PT"},
                            "indentFirstLine": {"magnitude": 12, "unit": "PT"},
                        },
                        "fields": "indentStart,indentFirstLine",
                    }
                }
            )
    return requests


if __name__ == "__main__":
    print(
        json.dumps(
            {
                "presentationId": PRESENTATION_ID,
                "expectedRevision": EXPECTED_REVISION,
                "outputs": OUTPUTS,
                "requests": build_requests(),
            },
            indent=2,
        )
    )
