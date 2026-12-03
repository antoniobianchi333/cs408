#!/usr/bin/env python3
"""Emit revision-guarded Slides API request bodies for Input Space slide 3.

Outputs 111–160 are cumulative states 1/51–50/51 cloned from the complete
native source slide p43. Preserve p43 as output 161. The duplicate phase maps
all 49 top-level page elements and 51 descendants of group p43_i178, based on
a fresh full native read at revision BaMq4HFJ2e5JVw. Read the live deck before
each write and pass that read's revision as requiredRevisionId. Structural
duplication, reorder, label-font repair, and build-content deletion are
separate phases; read back after each structural phase.

This script makes no Drive calls. It prints a JSON request list for one phase:

  python3 out/combined/repair_batch02_inputspace_slide03_native.py duplicate
  python3 out/combined/repair_batch02_inputspace_slide03_native.py reorder
  python3 out/combined/repair_batch02_inputspace_slide03_native.py fonts
  python3 out/combined/repair_batch02_inputspace_slide03_native.py content
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p43"
FIRST_OUTPUT = 111
LAST_CLONE_OUTPUT = 160
FINAL_OUTPUT = 161
CLONES = tuple(f"r271o{n}" for n in range(FIRST_OUTPUT, LAST_CLONE_OUTPUT + 1))
INSERTION_INDEX = 161  # Slides API shifts a later move back by one after removal
BODY = 166
TEXT_END = 70  # p43_i166 length 71; preserve its terminal newline
PARAGRAPH_ENDS = (12, 29, 56, 64, 71)
LEGEND_LABELS = (168, 240, 241, 242, 245, 248, 250)

# Enumerated recursively from the live native p43 read at Round 270. This list
# includes the elementGroup descendants; omitting group children causes Slides
# duplicateObject requests to fail or leave copied IDs unmapped.
ELEMENT_SUFFIXES = (
    "_i165", "_i166", "_i167", "_i168", "_i169", "_i170", "_i171",
    "_i172", "_i173", "_i174", "_i175", "_i176", "_i177", "_i178",
    "_i179", "_i180", "_i181", "_i182", "_i183", "_i184", "_i185",
    "_i186", "_i187", "_i188", "_i189", "_i190", "_i191", "_i192",
    "_i193", "_i194", "_i195", "_i196", "_i197", "_i198", "_i199",
    "_i200", "_i201", "_i202", "_i203", "_i204", "_i205", "_i206",
    "_i207", "_i208", "_i209", "_i210", "_i287", "_i233", "_i235",
    "_i236", "_i237", "_i238", "_i239", "_i240", "_i241", "_i242",
    "_i243", "_i244", "_i245", "_i246", "_i247", "_i248", "_i249",
    "_i250", "_i251", "_i252", "_i253", "_i254", "_i255", "_i256",
    "_i257", "_i258", "_i259", "_i260", "_i261", "_i262", "_i263",
    "_i264", "_i265", "_i266", "_i267", "_i268", "_i269", "_i270",
    "_i271", "_i272", "_i273", "_i274", "_i275", "_i276", "_i277",
    "_i278", "_i279", "_i280", "_i281", "_i282", "_i283", "_i284",
    "_i285", "_i286",
)


def source_build() -> dict:
    path = Path(__file__).parent / "final-batches" / "batch-02-build-expansion.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    return next(item for item in data["expansions"]
                if item.get("output_slide") == 43)


def object_map(source: str, target: str) -> dict[str, str]:
    return {source: target,
            **{f"{source}{suffix}": f"{target}{suffix}"
               for suffix in ELEMENT_SUFFIXES}}


def duplicate_requests() -> list[dict]:
    requests = []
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


def font_requests() -> list[dict]:
    slides = (*CLONES, SOURCE_SLIDE)
    return [{"updateTextStyle": {
        "objectId": f"{slide}_i{label}",
        "textRange": {"type": "ALL"},
        "style": {"fontFamily": "Source Sans Pro",
                  "fontSize": {"magnitude": 14, "unit": "PT"}},
        "fields": "fontFamily,fontSize",
    }} for slide in slides for label in LEGEND_LABELS]


def content_requests() -> list[dict]:
    states = source_build()["states"]
    if len(states) != 51:
        raise ValueError(f"Expected 51 source states, found {len(states)}")
    requests: list[dict] = []
    for output, state in zip(range(FIRST_OUTPUT, LAST_CLONE_OUTPUT + 1), states):
        slide = f"r271o{output}"
        ops = state["operations"]
        visible = int(ops["visible_paragraphs"][str(BODY)])
        for element in ops.get("hidden_shape_ids", []):
            requests.append({"deleteObject": {"objectId": f"{slide}_i{element}"}})
        if visible < len(PARAGRAPH_ENDS):
            trim_start = PARAGRAPH_ENDS[visible - 1]
            requests.append({"deleteText": {
                "objectId": f"{slide}_i{BODY}",
                "textRange": {"type": "FIXED_RANGE", "startIndex": trim_start,
                              "endIndex": TEXT_END},
            }})
            requests.append({"deleteParagraphBullets": {
                "objectId": f"{slide}_i{BODY}",
                "textRange": {"type": "FIXED_RANGE", "startIndex": trim_start,
                              "endIndex": trim_start + 1},
            }})
    return requests


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("duplicate", "reorder", "fonts", "content"))
    phase = parser.parse_args().phase
    request_fn = {"duplicate": duplicate_requests, "reorder": reorder_requests,
                  "fonts": font_requests, "content": content_requests}[phase]
    requests = request_fn()
    print(json.dumps({"presentationId": PRESENTATION_ID, "phase": phase,
                      "requests": requests}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
