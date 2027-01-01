#!/usr/bin/env python3
"""Prepare native Slides API requests for Batch 6 Fall Mutation Order 2.

Output 3 is the selected Fall PDF page 2 endpoint. Fall Keynote Order 2 has
eight manual By Paragraph chunks targeting the announcements text drawable.
This generator duplicates the retained endpoint eight times, removes later
announcement objects from each duplicate so each page is cumulative, and
places those states before the intact endpoint. It never removes a slide or
Drive/local file; all object removals are confined to newly duplicated slides.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1qSruKTfKCtJw63vk9K5AHqnebrgeGjGvgO8C3Vvroxo"
REQUIRED_REVISION_ID = "vp0vE-AXEPlWcQ"
SOURCE_SLIDE = "p3"
STATES = tuple(f"b6o2s{i}" for i in range(1, 9))

ELEMENT_IDS = tuple(f"p3_i{i}" for i in range(62, 83))
PERSISTENT = {"p3_i62", "p3_i63", "p3_i81"}  # background, title, blue title rule
EVENT_OBJECTS = (
    {"p3_i64", "p3_i65", "p3_i80"},  # Announcements heading, bullet, underline
    {"p3_i66", "p3_i67"},              # HW2
    {"p3_i68", "p3_i69"},              # HW3
    {"p3_i70", "p3_i71"},              # Midterm
    {"p3_i72", "p3_i73", "p3_i74"},  # Accommodated testing (two text lines)
    {"p3_i75", "p3_i76"},              # Practice exam
    {"p3_i77", "p3_i78"},              # Project 1 announcement
    {"p3_i79", "p3_i82"},              # Due date
)


def main() -> None:
    all_elements = set(ELEMENT_IDS)
    assert len(ELEMENT_IDS) == 21
    assert PERSISTENT.isdisjoint(set().union(*EVENT_OBJECTS))
    assert PERSISTENT | set().union(*EVENT_OBJECTS) == all_elements
    requests: list[dict] = []

    for state_id in STATES:
        mapping = {SOURCE_SLIDE: state_id}
        mapping.update({old: f"{state_id}_i{old.rsplit('i', 1)[1]}" for old in ELEMENT_IDS})
        requests.append({"duplicateObject": {
            "objectId": SOURCE_SLIDE,
            "objectIds": mapping,
        }})

    for state_number, state_id in enumerate(STATES, start=1):
        hidden = set().union(*EVENT_OBJECTS[state_number:]) if state_number < 8 else set()
        requests.extend({"deleteObject": {
            "objectId": f"{state_id}_i{element.rsplit('i', 1)[1]}"
        }} for element in sorted(hidden))

    # Existing p3 is at zero-based index 2. Insert the eight copies in order
    # immediately before it, leaving p3 as the selected full static endpoint.
    requests.extend({"updateSlidesPosition": {
        "slideObjectIds": [state_id],
        "insertionIndex": 2 + offset,
    }} for offset, state_id in enumerate(STATES))

    print(json.dumps({
        "presentation_id": PRESENTATION_ID,
        "required_revision_id": REQUIRED_REVISION_ID,
        "source_slide": SOURCE_SLIDE,
        "states": [
            {"object_id": state_id, "visible_chunks": list(range(1, number + 1))}
            for number, state_id in enumerate(STATES, start=1)
        ] + [{"object_id": SOURCE_SLIDE, "visible_chunks": list(range(1, 9)),
              "kind": "retained selected static endpoint"}],
        "expected_slide_count": 245,
        "requests": requests,
    }, ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    main()
