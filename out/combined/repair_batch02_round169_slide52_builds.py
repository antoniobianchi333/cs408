#!/usr/bin/env python3
"""Emit native Google Slides requests for Batch 2 outputs 351–356.

Input Space Keynote slide 57 / exact Fall PDF page 52 has six ordered
``By Paragraph`` states in one editable recap text box. Outputs 351–355 are
the first five cumulative states; output 356 is the final source slide. This
script only emits requests. Re-read the live presentation and p92 immediately
before each Drive write, then use each phase with a revision guard.
"""

from __future__ import annotations

import argparse
import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p92"
SOURCE_ELEMENTS = ("p92_i1699", "p92_i1700", "p92_i1701")
OUTPUTS = (351, 352, 353, 354, 355)
INSERTION_INDEX = 159  # immediately before source slide p92 at position 160
TITLE = "i1699"
BODY = "i1700"


def slide_id(output: int) -> str:
    return f"r169o{output}"


def element_id(slide: str, element: str) -> str:
    return f"{slide}_{element}" if slide == SOURCE_SLIDE else f"{slide}{element}"


def object_map(output: int) -> dict[str, str]:
    return {
        SOURCE_SLIDE: slide_id(output),
        **{
            element: f"{slide_id(output)}i{element.rsplit('i', 1)[1]}"
            for element in SOURCE_ELEMENTS
        },
    }


def duplicate_requests() -> list[dict]:
    return [
        {"duplicateObject": {"objectId": SOURCE_SLIDE, "objectIds": object_map(output)}}
        for output in OUTPUTS
    ]


def trim_requests() -> list[dict]:
    requests: list[dict] = []
    # Source p92 body ranges are measured from native readback. The blank
    # spacer paragraphs at 8–12 separate Today from the recap content. Remove
    # them after trimming each duplicate, from high to low offsets.
    cut_ends = {351: 8, 352: 120, 353: 265, 354: 363, 355: 375}
    state_ends = {351: 8, 352: 116, 353: 261, 354: 359, 355: 371}
    for output in OUTPUTS:
        body_id = element_id(slide_id(output), BODY)
        requests.append({
            "deleteText": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": cut_ends[output], "endIndex": 417},
            }
        })
        if output != 351:
            requests.append({
                "deleteText": {
                    "objectId": body_id,
                    "textRange": {"type": "FIXED_RANGE", "startIndex": 8, "endIndex": 12},
                }
            })
        # Clear the terminal empty paragraph's inherited bullet after trimming;
        # the visible source bullets stay attached to their content paragraphs.
        requests.append({
            "deleteParagraphBullets": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": state_ends[output], "endIndex": state_ends[output] + 1},
            }
        })

    # The original is output 356, the complete six-state slide. Remove only
    # the two empty spacer paragraphs before Input; retain the intentional
    # space between Next Time and its nested bullet.
    requests.append({
        "deleteText": {
            "objectId": element_id(SOURCE_SLIDE, BODY),
            "textRange": {"type": "FIXED_RANGE", "startIndex": 8, "endIndex": 12},
        }
    })
    return requests


def text_style(object_id: str, start: int, end: int, **style) -> dict:
    return {
        "updateTextStyle": {
            "objectId": object_id,
            "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
            "style": style,
            "fields": ",".join(style),
        }
    }


def paragraph_style(object_id: str, start: int, end: int, **style) -> dict:
    return {
        "updateParagraphStyle": {
            "objectId": object_id,
            "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
            "style": style,
            "fields": ",".join(style),
        }
    }


def style_requests() -> list[dict]:
    # Body ends after spacer removal; all offsets below are post-trim.
    body_ends = {
        "r169o351": 8,
        "r169o352": 116,
        "r169o353": 261,
        "r169o354": 359,
        "r169o355": 371,
        SOURCE_SLIDE: 414,
    }
    slides = [slide_id(o) for o in OUTPUTS] + [SOURCE_SLIDE]
    requests: list[dict] = []
    for slide in slides:
        title_id = element_id(slide, TITLE)
        body_id = element_id(slide, BODY)
        requests.extend([
            {"updateTextStyle": {
                "objectId": title_id,
                "textRange": {"type": "ALL"},
                "style": {"weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400}},
                "fields": "weightedFontFamily",
            }},
            {"updateTextStyle": {
                "objectId": body_id,
                "textRange": {"type": "ALL"},
                "style": {"weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400}},
                "fields": "weightedFontFamily",
            }},
            paragraph_style(body_id, 0, 8, indentStart={"magnitude": 19.5, "unit": "PT"}, indentFirstLine={"magnitude": 22.047, "unit": "PT"}),
            text_style(body_id, 0, 7, bold=True, underline=True, fontSize={"magnitude": 40.6667, "unit": "PT"}),
        ])
        end = body_ends[slide]
        if end > 8:
            # Restore the source 36.67 pt body size and paragraph rhythm. The
            # imported Arial 29.6 pt text was too small, causing shorter lines
            # and compressed vertical spacing throughout the recap.
            requests.append(paragraph_style(
                body_id, 8, min(end, 359),
                indentStart={"magnitude": 57.5, "unit": "PT"},
                indentFirstLine={"magnitude": 59.99, "unit": "PT"},
                indentEnd={"magnitude": 0, "unit": "PT"},
                lineSpacing=104.1667,
            ))
            requests.append(text_style(body_id, 8, min(end, 359), fontSize={"magnitude": 36.6667, "unit": "PT"}))
            requests.extend([
                text_style(body_id, 35, 38, strikethrough=True),
                text_style(body_id, 40, 49, strikethrough=True),
                text_style(body_id, 79, 82, bold=True),
                text_style(body_id, 104, 114, bold=True, foregroundColor={"opaqueColor": {"rgbColor": {"red": 0.1882353, "green": 0.56078434, "blue": 0.8156863}}}),
            ])
        if end > 116:
            requests.extend([
                text_style(body_id, 116, 124, bold=True, underline=True),
                text_style(body_id, 128, 137, bold=True, foregroundColor={"opaqueColor": {"rgbColor": {"red": 0.1882353, "green": 0.56078434, "blue": 0.8156863}}}),
                text_style(body_id, 143, 153, bold=True),
                text_style(body_id, 251, 260, bold=True, foregroundColor={"opaqueColor": {"rgbColor": {"red": 0.21176471, "green": 0.6313726, "blue": 0.105882354}}}),
            ])
        if end > 261:
            requests.append(paragraph_style(body_id, 261, min(end, 359), indentStart={"magnitude": 57.5, "unit": "PT"}, indentFirstLine={"magnitude": 59.99, "unit": "PT"}, indentEnd={"magnitude": 0, "unit": "PT"}, lineSpacing=104.1667))
        if end > 359:
            requests.extend([
                paragraph_style(body_id, 359, 371, indentStart={"magnitude": 19.5, "unit": "PT"}, indentFirstLine={"magnitude": 22.047, "unit": "PT"}),
                text_style(body_id, 359, 370, bold=True, underline=True, fontSize={"magnitude": 40.6667, "unit": "PT"}),
            ])
        if slide == SOURCE_SLIDE:
            # The nested Next Time item follows the retained source spacer.
            requests.extend([
                paragraph_style(body_id, 373, 414, indentStart={"magnitude": 72, "unit": "PT"}, indentFirstLine={"magnitude": 67.9839, "unit": "PT"}),
                text_style(body_id, 373, 413, fontSize={"magnitude": 36.6667, "unit": "PT"}),
            ])
    return requests


def reorder_requests() -> list[dict]:
    # Move one duplicate at a time in observed current order, before p92.
    return [
        {"updateSlidesPosition": {"slideObjectIds": [slide_id(output)], "insertionIndex": INSERTION_INDEX + offset}}
        for offset, output in enumerate(OUTPUTS)
    ]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("duplicate", "trim", "style", "reorder"))
    args = parser.parse_args()
    requests = {
        "duplicate": duplicate_requests,
        "trim": trim_requests,
        "style": style_requests,
        "reorder": reorder_requests,
    }[args.phase]()
    print(json.dumps({"presentationId": PRESENTATION_ID, "phase": args.phase, "requests": requests}, indent=2))


if __name__ == "__main__":
    main()
