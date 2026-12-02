#!/usr/bin/env python3
"""Emit revision-guarded Google Slides requests for Input Space slide 22.

Outputs 240–249 are the ten cumulative states described in the tracked
batch-02-build-expansion.json. The source WIP slide p62 is retained as state
10; nine ordered copies are inserted immediately before the next source slide.
This generator emits request JSON only and makes no Drive calls.

Examples:
  python3 out/combined/repair_batch02_inputspace_slide22_native.py duplicate
  python3 out/combined/repair_batch02_inputspace_slide22_native.py reorder
  python3 out/combined/repair_batch02_inputspace_slide22_native.py content
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p62"
FIRST_OUTPUT = 240
OUTPUTS = tuple(range(240, 249))
CLONES = tuple(f"r188o{output}" for output in OUTPUTS)
BODY_ELEMENT = 695
TITLE_ELEMENT = 694
ELEMENTS = (*range(694, 703), *range(805, 813))
INSERTION_INDEX = 131  # retained p62 becomes WIP page 131 after the 9 clones

# Native text indices in p62_i695; each end includes its paragraph newline.
PARAGRAPH_RANGES = ((0, 84), (84, 191), (191, 263))
TEXT_END = 262  # preserve the final newline at index 262
BODY_SIZES = (36, 34, 34)
BOLD_RANGES = ((22, 39), (107, 117), (130, 140), (256, 261))
BLUE_RANGE = (22, 39)
PURPLE_RANGE = (256, 261)
WHITE_ONE_RANGE = (241, 244)


def load_states() -> list[dict]:
    path = Path(__file__).parent / "final-batches" / "batch-02-build-expansion.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    row = next(item for item in data["expansions"]
               if item.get("output_slide") == 62)
    return row["states"]


def object_map(source: str, target: str) -> dict[str, str]:
    return {
        source: target,
        **{f"{source}_i{element}": f"{target}_i{element}" for element in ELEMENTS},
    }


def duplicate_requests() -> list[dict]:
    requests: list[dict] = []
    previous = SOURCE_SLIDE
    for clone in CLONES:
        requests.append({"duplicateObject": {
            "objectId": previous,
            "objectIds": object_map(previous, clone),
        }})
        previous = clone
    return requests


def reorder_requests() -> list[dict]:
    return [{"updateSlidesPosition": {
        "slideObjectIds": [SOURCE_SLIDE],
        "insertionIndex": INSERTION_INDEX,
    }}]


def update_text(slide: str, start: int, end: int, *, size: float) -> dict:
    return {"updateTextStyle": {
        "objectId": f"{slide}_i{BODY_ELEMENT}",
        "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                      "endIndex": end},
        "style": {"fontFamily": "Source Sans Pro",
                  "fontSize": {"magnitude": size, "unit": "PT"}},
        "fields": "fontFamily,fontSize",
    }}


def style_range(slide: str, start: int, end: int, style: dict,
                fields: str) -> dict:
    return {"updateTextStyle": {
        "objectId": f"{slide}_i{BODY_ELEMENT}",
        "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                      "endIndex": end},
        "style": style,
        "fields": fields,
    }}


def content_requests() -> list[dict]:
    states = load_states()
    state_slides = [*CLONES, SOURCE_SLIDE]
    if len(states) != len(state_slides):
        raise ValueError(f"Expected 10 build states, found {len(states)}")

    requests: list[dict] = []
    for slide, state in zip(state_slides, states):
        operations = state["operations"]
        visible = int(operations["visible_paragraphs"][str(BODY_ELEMENT)])
        title_id = f"{slide}_i{TITLE_ELEMENT}"
        body_id = f"{slide}_i{BODY_ELEMENT}"
        requests.append({"updateTextStyle": {
            "objectId": title_id,
            "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "fontSize": {"magnitude": 59, "unit": "PT"}},
            "fields": "fontFamily,fontSize",
        }})

        for index, (start, end) in enumerate(PARAGRAPH_RANGES[:visible]):
            requests.append(update_text(slide, start, end,
                                        size=BODY_SIZES[index]))

        # Changing a family across mixed runs can clear emphasis; restore the
        # source bold/color ranges after the family/size pass.
        for start, end in BOLD_RANGES:
            if end <= PARAGRAPH_RANGES[visible - 1][1]:
                requests.append(style_range(slide, start, end,
                                            {"bold": True}, "bold"))
        if visible >= 1:
            requests.append(style_range(slide, *BLUE_RANGE,
                {"foregroundColor": {"opaqueColor": {"rgbColor": {
                    "red": 0.1882353, "green": 0.56078434, "blue": 0.8156863}}}},
                "foregroundColor"))
        if visible >= 3:
            requests.append(style_range(slide, *PURPLE_RANGE,
                {"foregroundColor": {"opaqueColor": {"rgbColor": {
                    "red": 0.48235294, "green": 0.21568628, "blue": 0.5019608}}}},
                "foregroundColor"))
            requests.append(style_range(slide, *WHITE_ONE_RANGE,
                {"foregroundColor": {"opaqueColor": {"rgbColor": {
                    "red": 0, "green": 0, "blue": 0}}}}, "foregroundColor"))

        # Remove future body paragraphs from each partial clone but retain the
        # final text newline. Remove bullet formatting from the now-empty tail.
        if visible < len(PARAGRAPH_RANGES):
            trim_start = PARAGRAPH_RANGES[visible][0]
            requests.append({"deleteText": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": trim_start,
                              "endIndex": TEXT_END},
            }})
            requests.append({"deleteParagraphBullets": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": trim_start,
                              "endIndex": trim_start + 1},
            }})

        # Each state in the tracked expansion manifest lists future shapes
        # that are not yet visible. Delete only those shapes on that clone.
        for source_id in operations.get("hidden_shape_ids", []):
            requests.append({"deleteObject": {
                "objectId": f"{slide}_i{int(source_id)}",
            }})
    return requests


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("duplicate", "reorder", "content"))
    phase = parser.parse_args().phase
    requests = (duplicate_requests() if phase == "duplicate" else
                reorder_requests() if phase == "reorder" else
                content_requests())
    print(json.dumps({"presentationId": PRESENTATION_ID, "phase": phase,
                      "requests": requests}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
