#!/usr/bin/env python3
"""Repair imported code typography and legend captions on Batch 2 outputs 19–20.

Both states map to Test Anatomy source slide 5 and exact Fall PDF page 5. Google
import substituted Arial for the source monospaced code and Source Sans Pro
labels, omitted the marker on the intentional blank code paragraph, and made
the left legend text boxes too narrow. The native repair restores editable
styles, numbered markers 1–12, one extra source-aligned code indent per
indented line, and one-line legend labels. `--phase visual` inserts spaces and
is not idempotent; only apply the `all` request once to the expected revision.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "_KHhXxmOJbquQQ"
SOURCE_PDF_SHA256 = "1d41fb6a6f4971dce40a0c90be1c77b4b036900461546c2dd47c6809014697e8"

# Output 19 is state 1/2 and omits grouped future legend row 388 (including
# Error States); output 20 is the retained complete final state.
STATES = (
    ("r235o19", 19, "r235o19_i317", "r235o19_i321", (
        "r235o19_i382", "r235o19_i383", "r235o19_i384",
        "r235o19_i387", "r235o19_i392", "r235o19_i393",
    )),
    ("p6", 20, "p6_i317", "p6_i321", (
        "p6_i382", "p6_i383", "p6_i384", "p6_i387",
        "p6_i390", "p6_i392", "p6_i393",
    )),
)

PARAGRAPH_ENDS = (16, 86, 116, 150, 152, 198, 242, 291, 355, 376, 422, 463)
BLANK_LINE_RANGE = (150, 152)
INDENTED_LINE_STARTS = (16, 86, 116, 152, 198, 242, 291, 355, 376, 422)
BLANK_LINE_INDENT_START = 19.38897705078125
BLANK_LINE_INDENT_FIRST = 4.05
LEFT_LABEL_SCALE_X = 0.52
LEFT_LABEL_SCALE_Y = 0.16932


def font_requests() -> list[dict]:
    requests: list[dict] = []
    for slide_id, _output, title_id, code_id, label_ids in STATES:
        requests.append({"updateTextStyle": {
            "objectId": title_id,
            "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro"},
            "fields": "fontFamily",
        }})
        requests.append({"createParagraphBullets": {
            "objectId": code_id,
            "textRange": {"type": "ALL"},
            "bulletPreset": "NUMBERED_DIGIT_ALPHA_ROMAN",
        }})
        start = 0
        for end in PARAGRAPH_ENDS:
            requests.append({"updateTextStyle": {
                "objectId": code_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                "style": {
                    "fontFamily": "Source Code Pro",
                    "weightedFontFamily": {"fontFamily": "Source Code Pro", "weight": 400},
                    "fontSize": {"magnitude": 13.3, "unit": "PT"},
                },
                "fields": "fontFamily,weightedFontFamily,fontSize",
            }})
            if (start, end) != BLANK_LINE_RANGE:
                if end - start > 2:
                    requests.append({"updateTextStyle": {
                        "objectId": code_id,
                        "textRange": {"type": "FIXED_RANGE", "startIndex": start + 1, "endIndex": end - 1},
                        "style": {
                            "fontFamily": "Source Code Pro",
                            "weightedFontFamily": {"fontFamily": "Source Code Pro", "weight": 400},
                            "fontSize": {"magnitude": 18, "unit": "PT"},
                        },
                        "fields": "fontFamily,weightedFontFamily,fontSize",
                    }})
                requests.append({"updateTextStyle": {
                    "objectId": code_id,
                    "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": start + 1},
                    "style": {
                        "fontFamily": "Source Code Pro",
                        "weightedFontFamily": {"fontFamily": "Source Code Pro", "weight": 400},
                        "fontSize": {"magnitude": 18, "unit": "PT"},
                    },
                    "fields": "fontFamily,weightedFontFamily,fontSize",
                }})
            start = end
        for label_id in label_ids:
            requests.append({"updateTextStyle": {
                "objectId": label_id,
                "textRange": {"type": "ALL"},
                "style": {"fontFamily": "Source Sans Pro"},
                "fields": "fontFamily",
            }})
    return requests


def visual_requests() -> list[dict]:
    requests: list[dict] = []
    for slide_id, _output, _title_id, code_id, label_ids in STATES:
        for insertion in reversed(INDENTED_LINE_STARTS):
            requests.append({"insertText": {
                "objectId": code_id,
                "insertionIndex": insertion,
                "text": " ",
            }})
        for label_id in label_ids:
            if label_id.endswith(("_i382", "_i383", "_i384", "_i387", "_i390", "_i392")):
                requests.append({"updatePageElementTransform": {
                    "objectId": label_id,
                    "applyMode": "ABSOLUTE",
                    "transform": {
                        "scaleX": LEFT_LABEL_SCALE_X,
                        "scaleY": LEFT_LABEL_SCALE_Y,
                        "translateX": 753840 if label_id.endswith(("_i382", "_i383", "_i384", "_i387", "_i390")) else 749880,
                        "translateY": {
                            "_i382": 5786640,
                            "_i383": 6227280,
                            "_i384": 6667560,
                            "_i387": 7420320,
                            "_i390": 7812000,
                            "_i392": 7032240,
                        }[label_id[-5:]],
                        "unit": "EMU",
                    },
                }})
    return requests


def blank_line_requests() -> list[dict]:
    return [{"updateParagraphStyle": {
        "objectId": code_id,
        # Three preceding indentation insertions move source range 150–152 to
        # 153–155 when the complete `all` phase runs.
        "textRange": {"type": "FIXED_RANGE", "startIndex": 153, "endIndex": 155},
        "style": {
            "indentStart": {"magnitude": BLANK_LINE_INDENT_START, "unit": "PT"},
            "indentFirstLine": {"magnitude": BLANK_LINE_INDENT_FIRST, "unit": "PT"},
        },
        "fields": "indentStart,indentFirstLine",
    }} for _slide, _output, _title, code_id, _labels in STATES]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", choices=("font", "visual", "blank-line", "all"), default="all")
    args = parser.parse_args()
    requests: list[dict] = []
    if args.phase in ("font", "all"):
        requests.extend(font_requests())
    if args.phase in ("visual", "all"):
        requests.extend(visual_requests())
    if args.phase in ("blank-line", "all"):
        requests.extend(blank_line_requests())
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "expectedRevision": EXPECTED_REVISION,
        "sourceFilename": "03-408st-Test-Anatomy.key",
        "sourcePdf": "slides/f26-pdfs/03-408st-Test-Anatomy.pdf",
        "sourcePdfPage": 5,
        "sourcePdfSha256": SOURCE_PDF_SHA256,
        "phase": args.phase,
        "outputs": [19, 20],
        "stateIds": [row[0] for row in STATES],
        "requests": requests,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
