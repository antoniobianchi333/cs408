#!/usr/bin/env python3
"""Emit native Slides requests for Test Anatomy slide 4, outputs 10–18.

The current full diagram is native slide p5 and is the final state (10/10).
The existing p4 is build state 1/10 and remains output 9. Duplicate p5 eight times, insert the clones before p5, and delete only mapped
objects hidden by each source build state. All clone element IDs are mapped
from the exact live p5 inventory recorded for Round 232. This generator makes
no Drive calls; refresh the WIP revision and read the slide before each write.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p5"
SOURCE_ELEMENTS = tuple(i for i in range(246, 317) if i != 247)
OUTPUTS = tuple(range(10, 18))
CLONES = tuple(f"r233o{output}" for output in OUTPUTS)
INSERTION_INDEX = 8  # before p5, currently WIP page 9


def states() -> list[dict]:
    path = Path(__file__).parent / "final-batches" / "batch-02-build-expansion.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    row = next(item for item in data["expansions"] if item.get("output_slide") == 5)
    return row["states"]


def object_map(source: str, target: str) -> dict[str, str]:
    return {source: target, **{f"{source}_i{i}": f"{target}_i{i}" for i in SOURCE_ELEMENTS}}


def duplicate_requests() -> list[dict]:
    requests = []
    previous = SOURCE_SLIDE
    for clone in CLONES:
        requests.append({"duplicateObject": {"objectId": previous,
            "objectIds": object_map(previous, clone)}})
        previous = clone
    requests.append({"updateSlidesPosition": {"slideObjectIds": list(CLONES),
        "insertionIndex": INSERTION_INDEX}})
    return requests


def content_requests() -> list[dict]:
    build_states = states()
    if len(build_states) != 10:
        raise ValueError(f"Expected 10 build states, found {len(build_states)}")
    requests = []
    for clone, state in zip(CLONES, build_states[1:9]):
        for element_id in state["operations"].get("hidden_drawing_object_ids", []):
            requests.append({"deleteObject": {"objectId": f"{clone}_i{int(element_id)}"}})
    # r233o9 duplicated the already-present 1/10 state. Remove that extra
    # slide after trimming outputs 10–17 from source states 2/10–9/10.
    requests.append({"deleteObject": {"objectId": "r233o9"}})
    return requests


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("duplicate", "content"))
    phase = parser.parse_args().phase
    requests = duplicate_requests() if phase == "duplicate" else content_requests()
    print(json.dumps({"presentationId": PRESENTATION_ID, "phase": phase,
        "requests": requests}, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
