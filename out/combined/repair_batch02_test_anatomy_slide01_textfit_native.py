#!/usr/bin/env python3
"""Fit the editable Test Anatomy source slide 1 headline inside its panel.

After Round 310 corrected the imported panel geometry, the exact-source PDF
comparison showed the 50 pt editable headline's Google line spacing extended
the final line below the panel. This revision-guarded native repair compresses
the paragraph line spacing to 104% and vertically centers the editable text
inside the source-matched panel. Export a fresh Google PDF and compare output 2
with slides/f26-pdfs/03-408st-Test-Anatomy.pdf, page 1.
"""

import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "7eKfE9jOVXg2WQ"
SLIDE_ID = "p2"
TEXT_BOX_ID = "p2_i238"
TEXT_END_INDEX = 66


def build_requests() -> list[dict[str, object]]:
    return [
        {
            "updateParagraphStyle": {
                "objectId": TEXT_BOX_ID,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": TEXT_END_INDEX},
                "style": {"lineSpacing": 104},
                "fields": "lineSpacing",
            }
        },
        {
            "updateShapeProperties": {
                "objectId": TEXT_BOX_ID,
                "shapeProperties": {"contentAlignment": "MIDDLE"},
                "fields": "contentAlignment",
            }
        },
    ]


if __name__ == "__main__":
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "expectedRevisionId": EXPECTED_REVISION,
        "slideId": SLIDE_ID,
        "sourcePanelHeightPt": 182.0,
        "textBoxId": TEXT_BOX_ID,
        "lineSpacingPercent": 104,
        "contentAlignment": "MIDDLE",
        "requests": build_requests(),
    }, indent=2))
