#!/usr/bin/env python3
"""Rebuild page24 states from the exact source image with incremental white masks."""
from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
PRESENTATION_ID = "1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo"
SOURCE = "p91"
REVISION = "1ro2arI-LLzwrw"
SOURCE_ELEMENTS = tuple(f"p91_i{i}" for i in range(5242, 5292)) + ("SLIDES_API757687234_0",)
OLD_CLONES = tuple(f"b5p91s{i}" for i in range(1, 8))
NEW_CLONES = tuple(f"b5p91m{i}" for i in range(1, 8))
MASK_STARTS_PT = (244, 338, 390, 440, 535, 630, None)
MAP = ROOT / "out/combined/final-batches/batch-05-wip-source-map.csv"
OUT = ROOT / "out/.build/wip-batch-05/round68-page24-mask-states/slide-update-requests.json"


def main() -> None:
    with MAP.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert [row["native_slide_id"] for row in rows if 138 <= int(row["wip_output_slide"]) <= 145] == [
        *OLD_CLONES, SOURCE,
    ]
    assert len(SOURCE_ELEMENTS) == 51

    requests: list[dict[str, object]] = []
    for clone in OLD_CLONES:
        requests.append({"deleteObject": {"objectId": clone}})
    for clone in NEW_CLONES:
        object_ids = {SOURCE: clone}
        object_ids.update({
            element: f"{clone}_{element.removeprefix('p91_')}"
            if element.startswith("p91_") else f"{clone}_image"
            for element in SOURCE_ELEMENTS
        })
        requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})

    # A white rectangle hides later build rows while retaining the exact source
    # raster and its overlaid editable objects. Each later state reveals one more
    # ordered paragraph/equation chunk. Clones are inserted before the final p91.
    for step, (clone, y) in enumerate(zip(NEW_CLONES, MASK_STARTS_PT), 1):
        if y is not None:
            height = 768 - y
            mask = f"{clone}_mask"
            requests.append({"createShape": {
                "objectId": mask,
                "shapeType": "RECTANGLE",
                "elementProperties": {
                    "pageObjectId": clone,
                    "size": {
                        "width": {"magnitude": 1024, "unit": "PT"},
                        "height": {"magnitude": height, "unit": "PT"},
                    },
                    "transform": {
                        "scaleX": 1, "scaleY": 1,
                        "translateX": 0, "translateY": y,
                        "unit": "PT",
                    },
                },
            }})
            requests.append({"updateShapeProperties": {
                "objectId": mask,
                "shapeProperties": {
                    "shapeBackgroundFill": {
                        "solidFill": {"color": {"rgbColor": {"red": 1, "green": 1, "blue": 1}}, "alpha": 1},
                    },
                    "outline": {"propertyState": "NOT_RENDERED"},
                },
                "fields": "shapeBackgroundFill.solidFill.color,shapeBackgroundFill.solidFill.alpha,outline.propertyState",
            }})

    for offset, clone in enumerate(NEW_CLONES):
        requests.append({"updateSlidesPosition": {
            "slideObjectIds": [clone], "insertionIndex": 137 + offset,
        }})

    payload = {
        "presentation_id": PRESENTATION_ID,
        "required_revision_id": REVISION,
        "source_slide": SOURCE,
        "old_state_ids": list(OLD_CLONES),
        "new_state_ids": list(NEW_CLONES),
        "mask_start_y_pt": list(MASK_STARTS_PT),
        "source_page_size_pt": {"width": 1024, "height": 768},
        "source_element_ids": list(SOURCE_ELEMENTS),
        "requests": requests,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, separators=(",", ":")), encoding="utf-8")
    print(json.dumps({
        "required_revision_id": REVISION,
        "old_state_ids": list(OLD_CLONES),
        "new_state_ids": list(NEW_CLONES),
        "mask_start_y_pt": list(MASK_STARTS_PT),
        "request_count": len(requests),
        "request_file": str(OUT),
    }, separators=(",", ":")))


if __name__ == "__main__":
    main()
