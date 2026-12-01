#!/usr/bin/env python3
"""Emit native Google Slides requests for Batch 2 outputs 348–350.

Input Space Keynote slide 56 / exact Fall PDF page 51 has three ordered
``By Paragraph`` states in the editable recap text box. Output 348 keeps the
Today heading, output 349 adds the Input Domain Modeling paragraph, and output
350 retains the final Key Idea paragraph. This emits requests only; it makes no
Drive calls. Read the live presentation revision and source slide before use.
"""

from __future__ import annotations

import argparse
import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p91"
OUTPUTS = (348, 349)
SOURCE_ELEMENTS = tuple(
    [f"p91_i{i}" for i in range(1588, 1599)]
    + [f"p91_i{i}" for i in range(1691, 1699)]
)
INSERTION_INDEX = 156  # zero-based location immediately before source slide p91
BODY = "i1589"
TITLE = "i1588"
LABELS = ("i1695", "i1696", "i1697", "i1698")


def object_map(output: int) -> dict[str, str]:
    return {
        SOURCE_SLIDE: f"r168o{output}",
        **{element: f"r168o{output}i{element.rsplit('i', 1)[1]}" for element in SOURCE_ELEMENTS},
    }


def element_id(slide: str, element: str) -> str:
    return f"{slide}_{element}" if slide == SOURCE_SLIDE else f"{slide}{element}"


def duplicate_requests() -> list[dict]:
    return [
        {"duplicateObject": {"objectId": SOURCE_SLIDE, "objectIds": object_map(output)}}
        for output in OUTPUTS
    ]


def trim_requests() -> list[dict]:
    requests: list[dict] = []
    # State 1: Today only. Remove the two empty spacer paragraphs and both
    # unrevealed paragraphs; retain the first (editable) bullet paragraph.
    requests.extend([
        {"deleteText": {"objectId": f"r168o348{BODY}", "textRange": {"type": "FIXED_RANGE", "startIndex": 8, "endIndex": 264}}},
        {"deleteParagraphBullets": {"objectId": f"r168o348{BODY}", "textRange": {"type": "FIXED_RANGE", "startIndex": 8, "endIndex": 9}}},
    ])
    # State 2: delete the final Key Idea paragraph, then the two source spacer
    # paragraphs. Descending ranges keep these offsets valid.
    requests.append({"deleteText": {"objectId": f"r168o349{BODY}", "textRange": {"type": "FIXED_RANGE", "startIndex": 120, "endIndex": 264}}})
    requests.append({"deleteText": {"objectId": f"r168o349{BODY}", "textRange": {"type": "FIXED_RANGE", "startIndex": 8, "endIndex": 12}}})
    requests.append({"deleteParagraphBullets": {"objectId": f"r168o349{BODY}", "textRange": {"type": "FIXED_RANGE", "startIndex": 116, "endIndex": 117}}})
    # Final original state: remove only non-bulleted empty spacers. This brings
    # the visible paragraphs back to the source PDF's native vertical rhythm.
    requests.append({"deleteText": {"objectId": element_id(SOURCE_SLIDE, BODY), "textRange": {"type": "FIXED_RANGE", "startIndex": 8, "endIndex": 12}}})
    return requests


def text_style(object_id: str, start: int, end: int, **style) -> dict:
    fields = ",".join(style.keys())
    return {
        "updateTextStyle": {
            "objectId": object_id,
            "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
            "style": style,
            "fields": fields,
        }
    }


def paragraph_style(object_id: str, start: int, end: int, **style) -> dict:
    fields = ",".join(style.keys())
    return {
        "updateParagraphStyle": {
            "objectId": object_id,
            "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
            "style": style,
            "fields": fields,
        }
    }


def style_requests() -> list[dict]:
    requests: list[dict] = []
    slides = [f"r168o{o}" for o in OUTPUTS] + [SOURCE_SLIDE]
    for slide in slides:
        title_id = element_id(slide, TITLE)
        body_id = element_id(slide, BODY)
        requests.append({"updateTextStyle": {"objectId": title_id, "textRange": {"type": "ALL"}, "style": {"weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400}}, "fields": "weightedFontFamily"}})
        body_end = {"r168o348": 8, "r168o349": 116, "p91": 261}[slide]
        requests.append({"updateTextStyle": {"objectId": body_id, "textRange": {"type": "ALL"}, "style": {"weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400}}, "fields": "weightedFontFamily"}})
        # Restore the source paragraph geometry and line rhythm after the
        # imported Arial metrics are replaced. The Today paragraph retains its
        # own heading size/weight and indentation.
        requests.append(paragraph_style(body_id, 0, 8, indentStart={"magnitude": 19.5, "unit": "PT"}))
        if body_end > 8:
            requests.append(paragraph_style(
                body_id, 8, body_end,
                indentStart={"magnitude": 57.5, "unit": "PT"},
                # The original text line ends at “for”. Google’s default
                # right edge wrapped it to an extra line, shifting Key Idea
                # into the diagram. A modest negative right indent restores
                # the source's two-line paragraph without changing type size.
                indentEnd={"magnitude": -28, "unit": "PT"},
                lineSpacing=104.1667,
            ))
        # Reapply mixed styles that can be flattened by Google font-family
        # updates. All ranges are in the post-spacer-removal text.
        requests.append(text_style(body_id, 0, 7, bold=True, underline=True))
        if body_end > 8:
            requests.extend([
                text_style(body_id, 35, 38, strikethrough=True),   # art
                text_style(body_id, 40, 49, strikethrough=True),   # algorithm
                text_style(body_id, 79, 82, bold=True),           # set
                text_style(body_id, 104, 114, bold=True, foregroundColor={"opaqueColor": {"rgbColor": {"red": 0.1882353, "green": 0.56078434, "blue": 0.8156863}}}),
            ])
        if body_end > 116:
            requests.extend([
                text_style(body_id, 116, 124, bold=True, underline=True),  # Key Idea
                text_style(body_id, 128, 137, bold=True, foregroundColor={"opaqueColor": {"rgbColor": {"red": 0.1882353, "green": 0.56078434, "blue": 0.8156863}}}),
                text_style(body_id, 143, 153, bold=True),                   # hypothesis
                text_style(body_id, 251, 260, bold=True, foregroundColor={"opaqueColor": {"rgbColor": {"red": 0.21176471, "green": 0.6313726, "blue": 0.105882354}}}),
            ])
        for label in LABELS:
            label_id = element_id(slide, label)
            requests.append({"updateTextStyle": {"objectId": label_id, "textRange": {"type": "ALL"}, "style": {"weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 700}}, "fields": "weightedFontFamily"}})
            requests.append(text_style(label_id, 0, 2, bold=True))
    return requests


def reorder_requests() -> list[dict]:
    # Once the two copies are structurally read back at the end of the deck,
    # move each in current order, one at a time, directly before p91.
    return [
        {"updateSlidesPosition": {"slideObjectIds": [f"r168o{o}"], "insertionIndex": INSERTION_INDEX + offset}}
        for offset, o in enumerate(OUTPUTS)
    ]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("duplicate", "repair", "reorder"))
    args = parser.parse_args()
    reqs = {
        "duplicate": duplicate_requests,
        "repair": lambda: trim_requests() + style_requests(),
        "reorder": reorder_requests,
    }[args.phase]()
    print(json.dumps({"presentationId": PRESENTATION_ID, "phase": args.phase, "requests": reqs}, indent=2))


if __name__ == "__main__":
    main()
