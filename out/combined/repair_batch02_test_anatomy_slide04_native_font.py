#!/usr/bin/env python3
"""Historical phased native repair for Batch 2 outputs 9–18.

These ten states expand Test Anatomy source slide 4. The Google PPTX import
substituted Arial for the Source Sans Pro title/labels and Menlo code, which
caused visible width and line-wrap drift. It also omitted the numbered marker
on the intentional blank code paragraph, shifting later line numbers. The
generator produced the numbered list and source typography, followed by a
visual phase for marker color, code indentation, and caption geometry, then a
blank-line paragraph alignment phase. It makes no Drive calls. These requests
were applied to the live WIP and reviewed at revision _KHhXxmOJbquQQ; this
script is retained as provenance, not as a command to rerun against the
already repaired deck. In particular, the visual phase inserts code spaces
and is not idempotent. Rebuild a clean candidate before replaying a phase, and
use the matching pre-repair revision guard for that phase.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
EXPECTED_REVISION = "642DFrH8u3gzpw"

# This is the precondition for the original font/list phase only. Later visual
# and blank-line phases were applied at subsequent revisions; the final WIP
# was read back and exported at `_KHhXxmOJbquQQ` after all three phases.

# Output 9 is the first state; outputs 10–18 are its nine later cumulative
# Keynote states. This is historical request data. Do not apply it to the
# repaired WIP: paragraph-list styling and visual insertions are not a safe
# replay operation.
STATES = (
    ("p4", 9, "p4_i242", "p4_i244", ()),
    ("r233o10", 10, "r233o10_i246", "r233o10_i249", ("r233o10_i310",)),
    ("r233o11", 11, "r233o11_i246", "r233o11_i249", ("r233o11_i310",)),
    ("r233o12", 12, "r233o12_i246", "r233o12_i249", ("r233o12_i310", "r233o12_i311")),
    ("r233o13", 13, "r233o13_i246", "r233o13_i249", ("r233o13_i310", "r233o13_i311")),
    ("r233o14", 14, "r233o14_i246", "r233o14_i249", ("r233o14_i310", "r233o14_i311", "r233o14_i312")),
    ("r233o15", 15, "r233o15_i246", "r233o15_i249", ("r233o15_i310", "r233o15_i311", "r233o15_i312")),
    ("r233o16", 16, "r233o16_i246", "r233o16_i249", ("r233o16_i310", "r233o16_i311", "r233o16_i312", "r233o16_i314")),
    ("r233o17", 17, "r233o17_i246", "r233o17_i249", ("r233o17_i310", "r233o17_i311", "r233o17_i312", "r233o17_i314")),
    ("p5", 18, "p5_i246", "p5_i249", ("p5_i310", "p5_i311", "p5_i312", "p5_i314", "p5_i316")),
)

PARAGRAPH_ENDS = (16, 86, 116, 150, 152, 198, 242, 291, 355, 376, 422, 463)
BLANK_LINE_RANGE = (150, 152)
INDENTED_LINE_STARTS = (16, 86, 116, 152, 198, 242, 291, 355, 376, 422)
SOURCE_LINE_NUMBER_COLOR = {"opaqueColor": {"rgbColor": {
    "red": 0.572549, "green": 0.572549, "blue": 0.572549,
}}}
LABEL_TRANSFORMS = {
    "i310": (0.80, 0.16932, 753840, 5786640),
    "i311": (0.80, 0.23892, 753840, 6227280),
    "i312": (0.80, 0.16932, 753840, 6667560),
    "i314": (0.80, 0.23892, 749880, 7032240),
    "i316": (0.82, 0.16932, 11201760, 5719320),
}
ALIGNED_BLANK_LINE_RANGE = (153, 155)


def build_requests(states=STATES) -> list[dict]:
    requests: list[dict] = []
    for slide_id, _output, title_id, code_id, label_ids in states:
        if slide_id != "p5":
            requests.append({"createParagraphBullets": {
                "objectId": code_id,
                "textRange": {"type": "ALL"},
                "bulletPreset": "NUMBERED_DIGIT_ALPHA_ROMAN",
            }})
        requests.append({"updateTextStyle": {
            "objectId": title_id,
            "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro"},
            "fields": "fontFamily",
        }})
        # Update complete paragraphs first so the generated line-number glyph
        # inherits source Menlo-like 13.3 pt styling, then restore the code
        # characters to 18 pt without selecting each paragraph marker.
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
            # Styling start+1..end-1 as a single range still counts as a
            # complete paragraph in the Slides API and also resets its list
            # marker to 18 pt. Keep the first code character out of that range
            # and restyle it separately so the marker stays at 13.3 pt.
            if (start, end) != BLANK_LINE_RANGE and end - start > 2:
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
            if (start, end) != BLANK_LINE_RANGE and end - start > 1:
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


def build_visual_requests(code_colors: list[dict], states=STATES) -> list[dict]:
    """Repair source line-number color, indentation, and caption fit.

    `code_colors` is a compact snapshot of the pre-repair native text-run
    colors, read from p5_i249. All ten states share that exact source code and
    syntax-color segmentation. Restore those text colors after coloring each
    complete paragraph (which also colors its generated number), then shift
    every indented code line one monospaced character to the right.
    """
    requests: list[dict] = []
    for slide_id, _output, _title_id, code_id, label_ids in states:
        start = 0
        for end in PARAGRAPH_ENDS:
            requests.append({"updateTextStyle": {
                "objectId": code_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                "style": {"foregroundColor": SOURCE_LINE_NUMBER_COLOR},
                "fields": "foregroundColor",
            }})
            start = end
        for run in code_colors:
            if (run["start"], run["end"]) == (150, 151):
                # Styling this sole whitespace character also recolors its
                # generated bullet, undoing the light-gray number style.
                continue
            requests.append({"updateTextStyle": {
                "objectId": code_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": run["start"], "endIndex": run["end"]},
                "style": {"foregroundColor": run["color"]},
                "fields": "foregroundColor",
            }})
        for insertion in reversed(INDENTED_LINE_STARTS):
            requests.append({"insertText": {
                "objectId": code_id,
                "insertionIndex": insertion,
                "text": " ",
            }})
        for label_id in label_ids:
            suffix = label_id.rsplit("_", 1)[-1]
            scale_x, scale_y, translate_x, translate_y = LABEL_TRANSFORMS[suffix]
            requests.append({"updatePageElementTransform": {
                "objectId": label_id,
                "applyMode": "ABSOLUTE",
                "transform": {
                    "scaleX": scale_x,
                    "scaleY": scale_y,
                    "translateX": translate_x,
                    "translateY": translate_y,
                    "unit": "EMU",
                },
            }})
    return requests


def build_blank_line_requests(states=STATES) -> list[dict]:
    """Align restored line 5 with the surrounding numbered code paragraphs."""
    return [{"updateParagraphStyle": {
        "objectId": code_id,
        "textRange": {"type": "FIXED_RANGE", "startIndex": ALIGNED_BLANK_LINE_RANGE[0], "endIndex": ALIGNED_BLANK_LINE_RANGE[1]},
        "style": {
            "indentStart": {"magnitude": 19.38897705078125, "unit": "PT"},
            "indentFirstLine": {"magnitude": 4.05, "unit": "PT"},
        },
        "fields": "indentStart,indentFirstLine",
    }} for _slide, _output, _title, code_id, _labels in states]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", choices=("font", "visual", "blank-line"), default="font")
    parser.add_argument("--outputs", nargs="+", type=int)
    parser.add_argument("--code-color-map")
    args = parser.parse_args()
    states = tuple(row for row in STATES if args.outputs is None or row[1] in args.outputs)
    if args.phase == "visual":
        if not args.code_color_map:
            parser.error("--phase visual requires --code-color-map from the native code text readback")
        with open(args.code_color_map, encoding="utf-8") as source:
            code_colors = json.load(source)
        requests = build_visual_requests(code_colors, states)
    elif args.phase == "blank-line":
        requests = build_blank_line_requests(states)
    else:
        requests = build_requests(states)
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "expectedRevision": EXPECTED_REVISION,
        "sourceFilename": "03-408st-Test-Anatomy.key",
        "sourcePdf": "slides/f26-pdfs/03-408st-Test-Anatomy.pdf",
        "sourcePdfPage": 4,
        "phase": args.phase,
        "outputs": [row[1] for row in states],
        "stateIds": [row[0] for row in states],
        "requests": requests,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
