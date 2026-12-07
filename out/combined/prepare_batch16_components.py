#!/usr/bin/env python3
"""Prepare source and merge maps for the Batch 16 Final Review WIP."""

from __future__ import annotations

import csv
import json
from pathlib import Path


BUILD = Path("out/.build/wip-batch-16")
FINAL = Path("out/combined/final-batches")
SOURCE_NAME = "23-408st-final-review"
SOURCE_FILENAME = "23-408st-final-review.key"
TOPIC = "Final Exam Review"
EXPECTED_ACTIVE = 82
FIELDS = [
    "reference_pdf_page",
    "source_pdf_page",
    "converted_pptx_slide",
    "source_keynote_slide_order",
    "source_slide_id",
    "slide_node_id",
    "alignment_basis",
    "review_status",
]


def write_map(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    inventory = json.loads(Path("out/combined/sources.json").read_text(encoding="utf-8"))
    record = next(item for item in inventory if item["name"] == SOURCE_NAME)
    visible = record["visible_indices"]
    if len(visible) != EXPECTED_ACTIVE:
        raise ValueError(f"expected {EXPECTED_ACTIVE} active source slides, found {len(visible)}")
    source_rows = [
        {
            "reference_pdf_page": "",
            "source_pdf_page": "",
            "converted_pptx_slide": str(index + 1),
            "source_keynote_slide_order": str(index + 1),
            "source_slide_id": "",
            "slide_node_id": "",
            "alignment_basis": "Visible Keynote source indices from the selected latest Fall inventory, mapped to direct Keynote-to-PPTX positions; no paired Fall PDF is recorded",
            "review_status": "Static WIP baseline; source/build comparison and stale exam/homework repair pending",
        }
        for index in visible
    ]
    source_map = FINAL / "batch-16-final-review-source-map.csv"
    assembly_map = FINAL / "batch-16-final-review-assembly-map.csv"
    write_map(source_map, source_rows)
    write_map(
        assembly_map,
        [{**row, "converted_pptx_slide": str(position)} for position, row in enumerate(source_rows, 1)],
    )

    candidate = BUILD / "local/source-pptx/23-408st-final-review.pptx"
    component = BUILD / "components/final-review-source-component.pptx"
    component_map = BUILD / "components/final-review-source-component-map.csv"
    item = {
        "source_filename": SOURCE_FILENAME,
        "topic": TOPIC,
        "candidate_pptx": str(candidate),
        "page_map": str(source_map),
        "include_divider": False,
    }
    (FINAL / "batch-16-final-review-component.json").write_text(
        json.dumps({"batch": 16, "status": "Source-only WIP component; merge into the official batch after component checks", "decks": [item]}, indent=2)
        + "\n",
        encoding="utf-8",
    )
    (FINAL / "batch-16-assembly.json").write_text(
        json.dumps(
            {
                "batch": 16,
                "status": "Add the source-deck divider to the single Final Review component",
                "decks": [{"source_filename": SOURCE_FILENAME, "topic": TOPIC, "candidate_pptx": str(component), "page_map": str(assembly_map)}],
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    components = [{"manifest": str(FINAL / "batch-16-final-review-component.json"), "output": str(component), "map_output": str(component_map)}]
    (BUILD / "components/build-components.json").write_text(json.dumps(components, indent=2) + "\n", encoding="utf-8")
    print(f"Batch 16 map: {len(source_rows)} active source slides + 1 divider = {len(source_rows) + 1} WIP positions")
    print(f"Excluded {record['keynote_skipped']} hidden source position(s) from the static output map.")


if __name__ == "__main__":
    main()
