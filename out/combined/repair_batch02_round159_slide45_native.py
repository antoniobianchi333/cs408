#!/usr/bin/env python3
"""Emit guarded Google Slides requests for Batch 2 outputs 314–319.

The source slide is WIP page 123 (`p85`), Keynote slide 50 / exact Fall PDF
page 45. Its six `By Paragraph` chunks reveal six cumulative static states.
Duplicate the existing editable source slide five times, trim each duplicate at
the verified paragraph boundary, and retain the original as state 6/6. The
four existing page elements (title, body, source graphic/line, and citation)
are duplicated together; speaker notes are copied with the slide.

The imported WIP used Arial and a slightly different body size. The source PDF
uses Source Sans Pro, so the native repair restores that family and the source
body/citation sizes while preserving existing bold, color, and paragraph runs.
Title size is reduced just enough to keep the long title on one line in the
WIP text box. This script only emits request objects; it never calls APIs.

Apply the duplicate phase first. Read back all slide IDs and order, then apply
the content phase under the fresh revision. Inspect the paragraph markers and
remove a terminal inherited bullet only if native readback confirms one. Move
the original `p85` after the five duplicates in a separate guarded request.
"""

from __future__ import annotations

import argparse
import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_IDS = {
    "slide": "p85",
    "title": "p85_i1554",
    "body": "p85_i1555",
    "graphic": "p85_i1556",
    "footnote": "p85_i1557",
}

OUTPUTS = {
    314: {"slide": "r159o314", "title": "r159o314title", "body": "r159o314body", "graphic": "r159o314graphic", "footnote": "r159o314footnote"},
    315: {"slide": "r159o315", "title": "r159o315title", "body": "r159o315body", "graphic": "r159o315graphic", "footnote": "r159o315footnote"},
    316: {"slide": "r159o316", "title": "r159o316title", "body": "r159o316body", "graphic": "r159o316graphic", "footnote": "r159o316footnote"},
    317: {"slide": "r159o317", "title": "r159o317title", "body": "r159o317body", "graphic": "r159o317graphic", "footnote": "r159o317footnote"},
    318: {"slide": "r159o318", "title": "r159o318title", "body": "r159o318body", "graphic": "r159o318graphic", "footnote": "r159o318footnote"},
}

# The imported body had a spacer paragraph at 155–157. It creates an extra
# line in Google, so remove it on states 2–6. Index 462 is the final newline
# before that removal; afterwards it shifts to 460. State 1 is trimmed at 155.
SPACER_RANGE = (155, 157)
TRIM_RANGE_BY_OUTPUT = {314: (155, 462), 315: (222, 460), 316: (334, 460), 317: (369, 460), 318: (421, 460)}
EMPTY_TERMINAL_BULLET_BY_OUTPUT = {314: 155, 315: 222, 316: 334, 317: 369, 318: 421}
BODY_LENGTH_BY_OUTPUT = {314: 156, 315: 223, 316: 335, 317: 370, 318: 422, 319: 461}
BOLD_RANGES = ((0, 25), (222, 232), (233, 243), (351, 368))
BLUE_RANGES = ((20, 23), (157, 158), (168, 169), (179, 180), (190, 191), (201, 202), (212, 213), (351, 368))
GREEN_RANGES = ((160, 161), (171, 172), (182, 183), (193, 194), (204, 205), (215, 216))
PURPLE_RANGES = ((163, 164), (174, 175), (185, 186), (196, 197), (207, 208), (218, 219))
BODY_TRANSFORM = {
    "scaleX": 3.69996,
    "scaleY": 2.0955600000000003,
    "translateX": 1_104_960,
    "translateY": 2_590_920,
    "unit": "EMU",
}
MAIN_PARAGRAPHS = {
    314: ((0, 155),),
    315: ((0, 155),),
    316: ((0, 155), (222, 334)),
    317: ((0, 155), (222, 334), (334, 369)),
    318: ((0, 155), (222, 334), (334, 369), (369, 421)),
    319: ((0, 155), (222, 334), (334, 369), (369, 421), (421, 461)),
}
NESTED_PARAGRAPHS = {314: (), 315: ((155, 222),), 316: ((155, 222),), 317: ((155, 222),), 318: ((155, 222),), 319: ((155, 222),)}
SLIDES_BY_OUTPUT = {**OUTPUTS, 319: SOURCE_IDS}
RGB = {
    "blue": {"red": 0.1882353, "green": 0.56078434, "blue": 0.8156863},
    "green": {"red": 0.21176471, "green": 0.6313726, "blue": 0.105882354},
    "purple": {"red": 0.4392157, "green": 0.19607843, "blue": 0.45882353},
}


def build_duplicate_requests() -> list[dict]:
    requests: list[dict] = []
    source = SOURCE_IDS
    for output in OUTPUTS:
        dest = OUTPUTS[output]
        requests.append({"duplicateObject": {
            "objectId": source["slide"],
            "objectIds": {source[key]: dest[key] for key in SOURCE_IDS if key != "slide"} | {source["slide"]: dest["slide"]},
        }})
        source = dest
    return requests


def _text_style_request(object_id: str, *, size: float) -> dict:
    return {"updateTextStyle": {
        "objectId": object_id,
        "textRange": {"type": "ALL"},
        "style": {
            "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400},
            "fontSize": {"magnitude": size, "unit": "PT"},
        },
        "fields": "weightedFontFamily,fontSize",
    }}


def _range_request(object_id: str, start: int, end: int, *, bold: bool | None = None, color: str | None = None) -> dict:
    style: dict = {}
    fields: list[str] = []
    if bold is not None:
        style["bold"] = bold
        fields.append("bold")
    if color is not None:
        style["foregroundColor"] = {"opaqueColor": {"rgbColor": RGB[color]}}
        fields.append("foregroundColor")
    return {"updateTextStyle": {
        "objectId": object_id,
        "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
        "style": style,
        "fields": ",".join(fields),
    }}


def _paragraph_indent_request(object_id: str, start: int, end: int, indent: float) -> dict:
    return {"updateParagraphStyle": {
        "objectId": object_id,
        "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
        "style": {"indentStart": {"magnitude": indent, "unit": "PT"}},
        "fields": "indentStart",
    }}


def _body_geometry_requests(*, delete_spacer: bool) -> list[dict]:
    requests: list[dict] = []
    if delete_spacer:
        for output in (315, 316, 317, 318, 319):
            requests.append({"deleteText": {
                "objectId": SLIDES_BY_OUTPUT[output]["body"],
                "textRange": {"type": "FIXED_RANGE", "startIndex": SPACER_RANGE[0], "endIndex": SPACER_RANGE[1]},
            }})
    for ids in SLIDES_BY_OUTPUT.values():
        requests.append({"updatePageElementTransform": {
            "objectId": ids["body"],
            "transform": BODY_TRANSFORM,
            "applyMode": "ABSOLUTE",
        }})
    for output, ids in SLIDES_BY_OUTPUT.items():
        for start, end in MAIN_PARAGRAPHS[output]:
            if end <= BODY_LENGTH_BY_OUTPUT[output]:
                requests.append(_paragraph_indent_request(ids["body"], start, end, 9.38))
        for start, end in NESTED_PARAGRAPHS[output]:
            if end <= BODY_LENGTH_BY_OUTPUT[output]:
                requests.append(_paragraph_indent_request(ids["body"], start, end, 57.37))
    return requests


def build_content_requests() -> list[dict]:
    requests: list[dict] = []
    all_slides = [SOURCE_IDS, *OUTPUTS.values()]
    for ids in all_slides:
        requests.append(_text_style_request(ids["title"], size=63.5))
        requests.append(_text_style_request(ids["body"], size=36))
        requests.append(_text_style_request(ids["footnote"], size=22.6))
    for output in (315, 316, 317, 318, 319):
        requests.append({"deleteText": {
            "objectId": SLIDES_BY_OUTPUT[output]["body"],
            "textRange": {
                "type": "FIXED_RANGE",
                "startIndex": SPACER_RANGE[0],
                "endIndex": SPACER_RANGE[1],
            },
        }})
    for output, (start, end) in TRIM_RANGE_BY_OUTPUT.items():
        requests.append({"deleteText": {
            "objectId": OUTPUTS[output]["body"],
            "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
        }})
    requests.extend(_body_geometry_requests(delete_spacer=False))
    color_ranges = (
        *((start, end, "blue") for start, end in BLUE_RANGES),
        *((start, end, "green") for start, end in GREEN_RANGES),
        *((start, end, "purple") for start, end in PURPLE_RANGES),
    )
    for output, ids in SLIDES_BY_OUTPUT.items():
        limit = BODY_LENGTH_BY_OUTPUT[output]
        for start, end in BOLD_RANGES:
            if end <= limit:
                requests.append(_range_request(ids["body"], start, end, bold=True))
        for start, end, color in color_ranges:
            if end <= limit:
                requests.append(_range_request(ids["body"], start, end, color=color))
    return requests


def build_geometry_requests() -> list[dict]:
    """Correct the spacer paragraph and measured source text alignment."""
    return _body_geometry_requests(delete_spacer=True)


def build_reorder_request(insertion_index: int) -> list[dict]:
    if insertion_index < 0:
        raise ValueError("insertion index must be nonnegative")
    return [{"updateSlidesPosition": {
        "slideObjectIds": [SOURCE_IDS["slide"]],
        "insertionIndex": insertion_index,
    }}]


def build_cleanup_bullet_requests() -> list[dict]:
    """Remove the verified inherited bullet from each empty terminal paragraph."""
    return [{"deleteParagraphBullets": {
        "objectId": OUTPUTS[output]["body"],
        "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": start + 1},
    }} for output, start in EMPTY_TERMINAL_BULLET_BY_OUTPUT.items()]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("duplicate", "content", "geometry", "cleanup-bullets", "reorder"), default="duplicate")
    parser.add_argument("--insertion-index", type=int)
    args = parser.parse_args()
    if args.phase == "duplicate":
        payload = build_duplicate_requests()
    elif args.phase == "content":
        payload = build_content_requests()
    elif args.phase == "geometry":
        payload = build_geometry_requests()
    elif args.phase == "cleanup-bullets":
        payload = build_cleanup_bullet_requests()
    else:
        if args.insertion_index is None:
            parser.error("--insertion-index is required for --phase reorder")
        payload = build_reorder_request(args.insertion_index)
    print(json.dumps(payload, ensure_ascii=False, separators=(",", ":")))
