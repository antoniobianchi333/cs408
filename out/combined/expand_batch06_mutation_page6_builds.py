#!/usr/bin/env python3
"""Generate API requests for Batch 6 Mutation page 6 build-state expansion.

Keynote order 11 has three All-at-Once events: M1 (event 1), M2 (event 2),
then M3 (event 3). Each state is cumulative. The three mutant panels are
editable native objects, so retain only the baseline on the first state, add
M1 on state 2, and add M2 on state 3; keep full M1+M2+M3 on the original final
slide. The full mapped Fall source page is a separate later source page; this
expansion records the older Keynote animation sequence without changing the
source-page order or claiming the two versions are identical.

Keynote order 12 uses four By-Paragraph events over the same layout: prompt and
three inputs; M1 results; M2 results; M3 results. For slide economy, represent
three visual stages (prompt-only, +M1/M2 results, +M3 results) and keep the
complete selected Fall final page. This second mode is also editable and
revision-guarded.

The script reads a fresh complete Google Slides API readback and outputs JSON;
it performs no network calls and does not write or delete files.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


PRESENTATION_ID = "1h2BhM9_G87rUAfkOZkqWbKtp5qITSzrTVnsfcYiaGpg"
SOURCE_SLIDE = "p7"
OUTPUT_IDS = ("b6p7state1", "b6p7state2", "b6p7state3")
EVENT_ELEMENTS = {
    "M1": tuple(f"p7_i{i}" for i in range(238, 274)),
    "M2": tuple(f"p7_i{i}" for i in range(203, 238)),
    "M3": tuple(f"p7_i{i}" for i in range(168, 203)),
}
PROMPT_SLIDE = "p8"
PROMPT_OUTPUT_IDS = ("b6p8state1", "b6p8state2", "b6p8state3")
RESULT_GROUPS = {
    "M1": ("p8_i423", "p8_i425", "p8_i427"),
    "M2": ("p8_i429", "p8_i431", "p8_i433"),
    "M3": ("p8_i435", "p8_i437", "p8_i439"),
}


def object_ids(source_slide: str, actual: set[str], clone_id: str) -> dict[str, str]:
    result = {source_slide: clone_id}
    result.update({oid: clone_id + oid[len(source_slide):] for oid in sorted(actual)})
    return result


def make_prompt_requests(slides: list[dict]) -> tuple[int, list[dict]]:
    source = next(slide for slide in slides if slide["objectId"] == PROMPT_SLIDE)
    actual = {element["objectId"] for element in source["pageElements"]}
    assert set().union(*map(set, RESULT_GROUPS.values())).issubset(actual)
    assert {"p8_restoredT1", "p8_restoredT2", "p8_restoredT3"}.issubset(actual)
    assert not set(PROMPT_OUTPUT_IDS).intersection({slide["objectId"] for slide in slides})
    requests: list[dict] = []
    for clone_id in PROMPT_OUTPUT_IDS:
        requests.append({"duplicateObject": {
            "objectId": PROMPT_SLIDE,
            "objectIds": object_ids(PROMPT_SLIDE, actual, clone_id),
        }})

    # The first text event reveals the prompt/test inputs. Its cloned prompt
    # slide keeps these editable. Result groups then appear M1/M2 together,
    # followed by M3. Collapse individual paragraph ticks into these three
    # distinct instructional states, without discarding any final results.
    hidden_by_state = (
        tuple(oid for group in RESULT_GROUPS.values() for oid in group),
        RESULT_GROUPS["M3"],
        (),
    )
    for clone_id, hidden in zip(PROMPT_OUTPUT_IDS, hidden_by_state):
        for oid in hidden:
            requests.append({"deleteObject": {
                "objectId": clone_id + oid[len(PROMPT_SLIDE):]
            }})
    source_position = next(i for i, slide in enumerate(slides)
                           if slide["objectId"] == PROMPT_SLIDE)
    for offset, clone_id in enumerate(PROMPT_OUTPUT_IDS):
        requests.append({"updateSlidesPosition": {
            "slideObjectIds": [clone_id], "insertionIndex": source_position + offset,
        }})
    return source_position, requests


def make_requests(slides: list[dict]) -> tuple[str, list[dict]]:
    source = next(slide for slide in slides if slide["objectId"] == SOURCE_SLIDE)
    actual = {element["objectId"] for element in source["pageElements"]}
    assert set().union(*map(set, EVENT_ELEMENTS.values())).issubset(actual)
    assert "p7_repairedQuestion" in actual
    clone_ids = set(OUTPUT_IDS)
    assert not clone_ids.intersection({slide["objectId"] for slide in slides})

    requests: list[dict] = []
    for clone_id in OUTPUT_IDS:
        object_ids = {SOURCE_SLIDE: clone_id}
        object_ids.update({
            oid: f"{clone_id}_{oid.removeprefix(SOURCE_SLIDE + '_')}"
            for oid in sorted(actual)
        })
        requests.append({"duplicateObject": {
            "objectId": SOURCE_SLIDE,
            "objectIds": object_ids,
        }})

    # First cumulative frame has no mutant panels; second adds only M1;
    # third adds M1 and M2. The retained source remains the complete M1/M2/M3.
    hidden_by_state = (
        (*EVENT_ELEMENTS["M1"], *EVENT_ELEMENTS["M2"], *EVENT_ELEMENTS["M3"]),
        (*EVENT_ELEMENTS["M2"], *EVENT_ELEMENTS["M3"]),
        EVENT_ELEMENTS["M3"],
    )
    for clone_id, hidden in zip(OUTPUT_IDS, hidden_by_state):
        for oid in hidden:
            requests.append({"deleteObject": {
                "objectId": f"{clone_id}_{oid.removeprefix(SOURCE_SLIDE + '_')}"
            }})

    source_position = next(i for i, slide in enumerate(slides)
                           if slide["objectId"] == SOURCE_SLIDE)
    for offset, clone_id in enumerate(OUTPUT_IDS):
        requests.append({"updateSlidesPosition": {
            "slideObjectIds": [clone_id],
            "insertionIndex": source_position + offset,
        }})
    return source_position, requests


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw_api_readback", type=Path,
                        help="JSON complete presentation resource saved from Slides API")
    parser.add_argument("--source-slide", choices=(SOURCE_SLIDE, PROMPT_SLIDE),
                        default=SOURCE_SLIDE)
    args = parser.parse_args()
    raw = json.loads(args.raw_api_readback.read_text(encoding="utf-8"))
    presentation = raw.get("structuredContent", raw)
    assert presentation["presentationId"] == PRESENTATION_ID
    if args.source_slide == SOURCE_SLIDE:
        source_position, requests = make_requests(presentation["slides"])
        output_ids = OUTPUT_IDS
        events = ["M1", "M2", "M3"]
    else:
        source_position, requests = make_prompt_requests(presentation["slides"])
        output_ids = PROMPT_OUTPUT_IDS
        events = ["prompt/T1-T3", "M1/M2 results", "M3 results"]
    print(json.dumps({
        "presentation_id": PRESENTATION_ID,
        "required_revision_id": presentation["revisionId"],
        "source_slide": args.source_slide,
        "source_position_zero_based": source_position,
        "generated_state_ids": list(output_ids),
        "full_final_state_id": args.source_slide,
        "event_order": events,
        "request_count": len(requests),
        "requests": requests,
    }, ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    main()
